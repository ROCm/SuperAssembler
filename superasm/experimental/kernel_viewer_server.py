# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Standalone viewer for KernelTracker state.

Reads a complete KernelState from shared memory and rebuilds the UI from it --
the last message is always authoritative, no diff/patch handling.

Data movement lives in a single KernelState.accesses list; every component
filters it for endpoints in its own resource. An endpoint that is the *source*
of a movement renders as a read, the *destination* as a write -- so one
`buffer_load ... lds=1` lights up the buffer figure blue and the LDS figure red
from the same record.

Every figure is two stacked heatmaps: allocations underneath at partial opacity,
accesses on top with NaN in untouched cells. NaN renders transparent, so an
access reads as a full-cell block covering the allocation it touched, and the
allocation stays visible through it.

Cell size is a property of the *resource*, never of an access: LDS cells are
dwords, buffer cells are the declared element size, register cells are single
registers. An access element_size varies per instruction, so an access simply
covers as many cells as it needs.

The UI is a vertical stack of collapsible Components (see viewer_framework);
adding a visualization means writing one class and adding it in
create_components(). Components are independent -- each derives its own colors
from its own data.
"""

import argparse
import colorsys
import os
import re
import shutil
import subprocess
import time
from typing import Callable, Sequence
from functools import lru_cache
from pathlib import Path
from typing import Final

import numpy as np
import plotly.graph_objects as go
from nicegui import ui
from nicegui.element import Element

from .shm_interface import (
    KernelState,
    AccessEndpoint,
    AccessRecord,
    Resource,
    LdsState,
    RegState,
    ShmReader,
    BufferState,
)
from .viewer_framework import Component, FigureComponent

_DWORD: Final[int] = 4
_FREE_COLOR: Final[str] = "#FFFFFF"
_FREE_NAME: Final[str] = "free"
_READ_RGB: Final[tuple[int, int, int]] = (20, 90, 220)
_WRITE_RGB: Final[tuple[int, int, int]] = (220, 40, 20)
_READ_COLOR: Final[str] = f"rgb{_READ_RGB}"
_WRITE_COLOR: Final[str] = f"rgb{_WRITE_RGB}"

_NAME_SUFFIX_RE: Final[re.Pattern[str]] = re.compile(r"^(.*?)[_\s]*(\d+)$")
_GOLDEN_RATIO_CONJUGATE: Final[float] = 0.6180339887498949
_HUE_OFFSET: Final[float] = 0.08  # keep the first allocation clear of write red

_POLL_INTERVAL: Final[float] = 0.2
_DEFAULT_HIGHLIGHT_THRESHOLD: Final[int] = 64 * 1024
_DEFAULT_TRAIL: Final[int] = 16

# allocations sit under the access layer, faded so the access blocks read clearly
_ALLOC_OPACITY: Final[float] = 0.45

# tight margins so the heatmaps get as much horizontal room as possible
_LDS_MARGIN: Final[dict[str, int]] = dict(l=52, r=8, t=44, b=34)
_REG_MARGIN: Final[dict[str, int]] = dict(l=52, r=8, t=44, b=34)

_LDS_ROW_HEIGHT: Final[int] = 22
_REG_PER_ROW: Final[int] = 64  # registers wrap so access blocks have vertical room
_REG_ROW_HEIGHT: Final[int] = 26
_BUF_ROW_HEIGHT: Final[int] = 18

# module-level: one reader feeds every browser tab
_state: KernelState = KernelState()


# ------------------------------------------------------- colors (pure helpers)
def _split_name(name: str) -> tuple[str, int]:
    match: re.Match[str] | None = _NAME_SUFFIX_RE.match(name)
    return (match.group(1), int(match.group(2))) if match else (name, 0)


@lru_cache(maxsize=64)
def _build_palette(names: tuple[str, ...]) -> dict[str, str]:
    """One distinct color per name. Names sharing a prefix (tile_0, tile_1, ...)
    form a hue family with a lightness gradient across members.

    Pure and cached; each component calls it with its own names.
    """
    groups: dict[str, list[str]] = {}
    for name in sorted(set(names)):
        groups.setdefault(_split_name(name)[0], []).append(name)

    palette: dict[str, str] = {}
    for group_i, prefix in enumerate(sorted(groups)):
        hue: float = (_HUE_OFFSET + group_i * _GOLDEN_RATIO_CONJUGATE) % 1.0
        members: list[str] = sorted(groups[prefix], key=lambda n: _split_name(n)[1])
        for member_i, name in enumerate(members):
            t: float = member_i / max(len(members) - 1, 1)
            r, g, b = colorsys.hls_to_rgb(hue, 0.35 + 0.40 * t, 0.65)
            palette[name] = f"rgb({int(r * 255)}, {int(g * 255)}, {int(b * 255)})"
    return palette


def _faded(rgb: tuple[int, int, int], alpha: float) -> str:
    """Blend toward white; alpha 1.0 is the full color, 0.0 is white."""
    r, g, b = (int(255 - (255 - c) * alpha) for c in rgb)
    return f"rgb({r}, {g}, {b})"


def _discrete_colorscale(names: Sequence[str], palette: dict[str, str]) -> list[list]:
    """Step colorscale: index 0 = free, index i = names[i - 1]."""
    domain: int = len(names) + 1
    scale: list[list] = [[0.0, _FREE_COLOR], [1.0 / domain, _FREE_COLOR]]
    for i, name in enumerate(names, start=1):
        color: str = palette.get(name, _FREE_COLOR)
        scale.append([i / domain, color])
        scale.append([min((i + 1) / domain, 1.0), color])
    return scale


def _legend_swatches(
    fig: go.Figure, names: Sequence[str], palette: dict[str, str]
) -> None:
    """Invisible scatter traces that render as a legend entry per category."""
    for name in names:
        fig.add_scatter(
            x=[None],
            y=[None],
            mode="markers",
            marker=dict(size=10, symbol="square", color=palette.get(name, _FREE_COLOR)),
            name=name,
        )


# ---------------------------------------------------------------- access hits
# is_write is True when the endpoint is the destination of the movement, which
# is what the read/write coloring means.
type Hit = tuple[AccessRecord, AccessEndpoint, bool]


def _hits(
    accesses: Sequence[AccessRecord],
    resource: Resource,
    identifier: str,
    trail: int,
) -> list[Hit]:
    """Endpoints touching `resource` (and `identifier`, when given), newest first.

    `identifier` is the buffer name for Buffer and the register type for Reg;
    LDS endpoints carry the allocation name, so LDS passes "" to match all.
    """
    if trail <= 0:
        return []
    out: list[Hit] = []
    for rec in reversed(accesses):
        for ep, is_write in ((rec.src, False), (rec.dst, True)):
            if ep.resource is not resource or not ep.ranges:
                continue
            if identifier and ep.identifier != identifier:
                continue
            out.append((rec, ep, is_write))
            if len(out) >= trail:
                return out
    return out


def _label(rec: AccessRecord, ep: AccessEndpoint, is_write: bool) -> str:
    """Operation and endpoint; the operation name already implies the width."""
    where: str = f" {ep.identifier}" if ep.identifier else ""
    return f"{rec.operation}{where} [{'W' if is_write else 'R'}]"


def _alpha(age: int, total: int) -> float:
    """Newest hit is fully opaque; older ones fade toward white."""
    return max(1.0 - 0.8 * age / max(total - 1, 1), 0.2)


def _integer_ticks(n: int) -> dict:
    """Axis tick config that can never produce fractional cell indices."""
    if n <= 64:
        return dict(tickmode="array", tickvals=list(range(n)))
    return dict(tickmode="linear", tick0=0, dtick=max(1, n // 32))


def _row_ticks(rows: int, per_row: int, unit: int = 1) -> dict:
    """Label each row with the address (or index) it starts at."""
    step: int = max(1, rows // 32)
    vals: list[int] = list(range(0, rows, step))
    return dict(
        tickmode="array",
        tickvals=vals,
        ticktext=[str(r * per_row * unit) for r in vals],
    )


def _access_legend() -> None:
    """Read/write key shared by every component that draws an access trail."""
    ui.label("■ read (src)").style(f"color:{_READ_COLOR}").classes("text-xs font-bold")
    ui.label("■ write (dst)").style(f"color:{_WRITE_COLOR}").classes(
        "text-xs font-bold"
    )
    ui.label("(faded = older)").classes("text-xs text-gray-500")


def _access_legend_toggle() -> ui.checkbox:
    """Opt-in for per-access legend entries; off keeps the legend to allocations."""
    return ui.checkbox("access legend", value=False).props("dense")


# ------------------------------------------------------------------ the layers
def _cell_span(start: int, size: int, cell: int, n_cells: int) -> tuple[int, int]:
    """Byte (or index) range -> half-open cell range, clamped to the grid.

    `cell` is the resource's cell size; a range spanning several cells simply
    covers all of them.
    """
    return max(start, 0) // cell, min(-(-(start + size) // cell), n_cells)


def _alloc_grid(
    spans: Sequence[tuple[int, int, str]], cell: int, n_cells: int
) -> tuple[np.ndarray, list[str], dict[str, str]]:
    """Per-cell allocation id (0 = free), plus the name list and palette.

    `spans` are (start, size, name) in the same unit as `cell`. They are sorted
    by start so the legend reads in address (or register index) order rather
    than in whatever order the tracker reported them.
    """
    ordered: list[tuple[int, int, str]] = sorted(spans, key=lambda s: s[0])
    ids: np.ndarray = np.zeros(n_cells, dtype=np.int32)
    names: list[str] = [name for _s, _z, name in ordered]

    for i, (start, size, _name) in enumerate(ordered, start=1):
        lo, hi = _cell_span(start, size, cell, n_cells)
        ids[lo:hi] = i

    return ids, names, _build_palette(tuple(names))


@lru_cache(maxsize=16)
def _alloc_name_grid(
    spans: tuple[tuple[int, int, str], ...], cell: int, n_cells: int
) -> np.ndarray:
    """Per-cell allocation name, for the hover text.

    Object dtype is unavoidable for string hover data, so this is cached on the
    span layout -- allocations change far less often than accesses, and the
    grid is rebuilt only when they do.
    """
    ids, names, _palette = _alloc_grid(list(spans), cell, n_cells)
    lookup: np.ndarray = np.array([_FREE_NAME] + names, dtype=object)
    return lookup[ids]


def _access_grid(
    hits: Sequence[Hit], cell: int, n_cells: int, origin: int = 0
) -> tuple[np.ndarray, list[str], dict[str, str]]:
    """Per-cell access id, NaN where untouched so the layer below shows through.

    Hits arrive newest first and a cell keeps the first id assigned to it, so
    the most recent access to a cell is the one that shows.
    """
    ids: np.ndarray = np.full(n_cells, np.nan, dtype=np.float32)
    names: list[str] = []
    palette: dict[str, str] = {}

    for age, (rec, ep, is_write) in enumerate(hits):
        name: str = f"{age}: {_label(rec, ep, is_write)}"  # age prefix keeps it unique
        names.append(name)
        palette[name] = _faded(
            _WRITE_RGB if is_write else _READ_RGB, _alpha(age, len(hits))
        )
        for start, size in ep.ranges:
            lo, hi = _cell_span(start - origin, size, cell, n_cells)
            if hi > lo:
                window: np.ndarray = ids[lo:hi]  # view, writes through to ids
                window[np.isnan(window)] = len(names)

    return ids, names, palette


def _add_layers(
    fig: go.Figure,
    rows: int,
    cols: int,
    alloc: tuple[np.ndarray, list[str], dict[str, str]],
    access: tuple[np.ndarray, list[str], dict[str, str]],
    hover: str,
    customdata: np.ndarray,
    access_legend: bool = False,
) -> None:
    """Allocation heatmap underneath, transparent-gap access heatmap on top.

    `customdata` is a (rows, cols) or (rows, cols, n) array; heatmaps need a
    trailing per-point axis, so a 2-D array is reshaped here. Channels are
    referenced as %{customdata[0]}, %{customdata[1]}, ... in `hover`.

    `access_legend` adds one legend entry per access on top of the allocation
    entries; off by default because a full trail crowds the legend out.
    """
    alloc_ids, alloc_names, alloc_palette = alloc
    access_ids, access_names, access_palette = access
    xgap: int = 1 if cols <= 128 else 0
    ygap: int = 1 if rows <= 128 else 0
    cd: np.ndarray = (
        customdata if customdata.ndim == 3 else customdata[..., np.newaxis]
    )

    fig.add_heatmap(
        z=alloc_ids.reshape(rows, cols),
        zmin=0,
        zmax=len(alloc_names) + 1,
        colorscale=_discrete_colorscale(alloc_names, alloc_palette),
        showscale=False,
        opacity=_ALLOC_OPACITY,
        xgap=xgap,
        ygap=ygap,
        customdata=cd,
        hovertemplate=hover,
    )
    fig.add_heatmap(
        z=access_ids.reshape(rows, cols),
        zmin=0,
        zmax=len(access_names) + 1,
        colorscale=_discrete_colorscale(access_names, access_palette),
        showscale=False,
        hoverongaps=False,  # untouched cells fall through to the layer below
        xgap=xgap,
        ygap=ygap,
        customdata=cd,
        hovertemplate=hover,
    )

    _legend_swatches(fig, alloc_names, alloc_palette)
    if access_legend:
        _legend_swatches(fig, access_names, access_palette)


def _stack_layout(
    fig: go.Figure,
    *,
    uirevision: str,
    height: int,
    margin: dict[str, int],
    title: str,
) -> None:
    """Layout shared by all three figures."""
    fig.update_layout(
        uirevision=uirevision,  # geometry in the key: a reshape resets the view
        autosize=True,  # fill the container width
        height=height,
        margin=margin,
        legend=dict(
            title=title,
            itemsizing="constant",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
        ),
    )


# ------------------------------------------------------------- info component
class KernelInfoComponent(Component):
    """Kernel tag, publish sequence and the source location that published."""

    title: str = "Kernel"

    def __init__(self, sort_key: int) -> None:
        self.sort_key = sort_key

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        super().mount(container, on_toggle)
        self._source_file: str = ""
        self._source_line: int = 0

        def _open_in_editor() -> None:
            """Open the publishing source location in VS Code on this machine."""
            exe: str | None = shutil.which("code") or shutil.which("code-insiders")
            if exe is None:
                ui.notify("VS Code CLI 'code' not found on PATH", type="warning")
                return
            target: str = f"{self._source_file}:{self._source_line}"
            # shell=True only on Windows, where 'code' resolves to code.cmd;
            # on POSIX it would drop the arguments entirely
            subprocess.Popen([exe, "--goto", target], shell=(os.name == "nt"))

        with self.expansion:
            self.source_button = (
                ui.button("", on_click=_open_in_editor)
                .props("flat dense no-caps")
                .classes("text-sm")
            )
            self.stats_label = ui.label().classes("text-sm text-gray-600")

    def update(self, state: KernelState) -> bool:
        self.set_title(f"{state.kernel_tag or 'kernel'}  #{state.sequence}")

        self._source_file = state.source_file
        self._source_line = state.source_line
        self.source_button.set_text(
            f"{state.source_func}  {state.source_file}:{state.source_line}"
            if state.source_file
            else "no source location"
        )
        self.source_button.set_enabled(Path(self._source_file).exists())

        last: str = (
            f"{state.accesses[-1].operation} ({state.accesses[-1].src.resource.value}"
            f" -> {state.accesses[-1].dst.resource.value})"
            if state.accesses
            else "none"
        )
        self.stats_label.text = f"{len(state.accesses)} accesses  |  last: {last}"
        return True


# -------------------------------------------------------------- lds component
class LdsComponent(FigureComponent):
    """LDS as a linear rows x dwords grid.

    Rows are fixed at LdsState.banks, so a row is lds_size / banks bytes wide,
    and the whole LDS is always rendered. Cells are dwords -- the LDS addressing
    unit -- and an access covers as many cells as its own element_size needs.

    Addresses grow to the right, then down.
    """

    title: str = "LDS"

    def __init__(self, sort_key: int) -> None:
        self.sort_key = sort_key

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        super().mount(container, on_toggle)  # creates the expansion + the plot
        with self.expansion:
            with ui.row().classes("items-center gap-4 w-full"):
                self.threshold_input = ui.number(
                    label="highlight threshold (addr)",
                    value=_DEFAULT_HIGHLIGHT_THRESHOLD,
                    min=0,
                    step=1,
                    format="%d",
                ).classes("w-48")
                self.trail_input = ui.number(
                    label="access trail",
                    value=_DEFAULT_TRAIL,
                    min=0,
                    step=1,
                    format="%d",
                ).classes("w-28")
                self.legend_toggle = _access_legend_toggle()
                _access_legend()

    def signature(self) -> tuple:
        return (self.threshold, self.trail, self.access_legend)

    # ------------------------------------------------------------- settings
    @property
    def threshold(self) -> int:
        return int(self.threshold_input.value or 0)

    @property
    def trail(self) -> int:
        return int(self.trail_input.value or 0)

    @property
    def access_legend(self) -> bool:
        return bool(self.legend_toggle.value)

    # -------------------------------------------------------------- figure
    def figure(self, state: KernelState) -> go.Figure | None:
        lds: LdsState = state.lds
        if lds.lds_size < _DWORD or lds.banks <= 0:
            self.set_title("LDS  (waiting for allocator)")
            return None

        # rows are always the bank count; the whole LDS is always rendered
        rows: int = lds.banks
        cols: int = max(-(-(lds.lds_size // _DWORD) // rows), 1)  # ceil
        n_cells: int = rows * cols

        spans: tuple[tuple[int, int, str], ...] = tuple(
            (rec.start, rec.size, rec.name) for rec in lds.used
        )
        alloc = _alloc_grid(list(spans), _DWORD, n_cells)

        # LDS endpoints carry the allocation name, so match every one of them
        hits: list[Hit] = _hits(state.accesses, Resource.Lds, "", self.trail)
        access = _access_grid(hits, _DWORD, n_cells)

        self.set_title(
            f"LDS  {lds.max_allocated}/{lds.lds_size} B  |  "
            f"{rows} x {cols * _DWORD} B  |  "
            f"{len(lds.used)} allocs  |  {len(hits)} accesses"
        )

        # channel 0 byte address, channel 1 allocation name (cached)
        customdata: np.ndarray = np.dstack(
            [
                (np.arange(n_cells, dtype=np.int64) * _DWORD).reshape(rows, cols),
                _alloc_name_grid(spans, _DWORD, n_cells).reshape(rows, cols),
            ]
        )

        fig: go.Figure = go.Figure()
        _add_layers(
            fig,
            rows,
            cols,
            alloc,
            access,
            hover=(
                "row %{y}, dword %{x}<br>address %{customdata[0]}"
                "<br>alloc: %{customdata[1]}<extra></extra>"
            ),
            customdata=customdata,
            access_legend=self.access_legend,
        )

        if 0 < self.threshold < lds.lds_size:
            fig.add_hline(
                y=self.threshold // (_DWORD * cols) - 0.5,
                line=dict(color="red", width=2, dash="dash"),
                annotation_text="threshold",
            )

        fig.update_yaxes(
            title_text="address",
            title_standoff=4,
            autorange="reversed",
            automargin=False,  # let the fixed margin own the left edge
            **_row_ticks(rows, cols, _DWORD),
        )
        fig.update_xaxes(
            title_text=f"dword ({cols * _DWORD} B per row)",
            title_standoff=4,
            automargin=False,
        )
        _stack_layout(
            fig,
            uirevision=f"lds:{rows}x{cols}",
            height=int(min(1000, max(320, rows * _LDS_ROW_HEIGHT + 130))),
            margin=_LDS_MARGIN,
            title="LDS",
        )
        return fig


# --------------------------------------------------------- register component
class RegisterComponent(FigureComponent):
    """One register class as a wrapped allocation grid with an access layer.

    The strip wraps at _REG_PER_ROW so the access blocks get vertical room --
    a 256-register file becomes a 4 x 64 grid instead of one thin line. Cells
    are single registers, so endpoint ranges are used as indices directly.
    """

    def __init__(self, reg_type: str, sort_key: int) -> None:
        self.reg_type: str = reg_type
        self.title = reg_type.upper()
        self.sort_key = sort_key

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        super().mount(container, on_toggle)  # creates the expansion + the plot
        with self.expansion:
            with ui.row().classes("items-center gap-4 w-full"):
                self.trail_input = ui.number(
                    label="access trail",
                    value=_DEFAULT_TRAIL,
                    min=0,
                    step=1,
                    format="%d",
                ).classes("w-28")
                self.legend_toggle = _access_legend_toggle()
                _access_legend()

    def signature(self) -> tuple:
        return (self.trail, self.access_legend)

    @property
    def trail(self) -> int:
        return int(self.trail_input.value or 0)

    @property
    def access_legend(self) -> bool:
        return bool(self.legend_toggle.value)

    def figure(self, state: KernelState) -> go.Figure | None:
        reg: RegState | None = state.regs.get(self.reg_type)
        if reg is None or reg.max_regs <= 0:
            return None  # nothing to show -> hidden

        cols: int = min(_REG_PER_ROW, reg.max_regs)
        rows: int = -(-reg.max_regs // cols)  # ceil
        n_cells: int = rows * cols

        # RegSpan.end is inclusive, and cells are registers -> cell size 1
        spans: tuple[tuple[int, int, str], ...] = tuple(
            (span.start, span.end - span.start + 1, span.name) for span in reg.used
        )
        alloc_ids, alloc_names, alloc_palette = _alloc_grid(list(spans), 1, n_cells)
        alloc_ids[reg.max_regs :] = 0  # the wrapped tail is not real registers

        hits: list[Hit] = _hits(state.accesses, Resource.Reg, self.reg_type, self.trail)
        access = _access_grid(hits, 1, n_cells)

        used: int = int(np.count_nonzero(alloc_ids))
        self.set_title(
            f"{self.title}  {used}/{reg.max_regs} used  |  {len(hits)} accesses"
        )

        # channel 0 register index, channel 1 allocation name (cached)
        customdata: np.ndarray = np.dstack(
            [
                np.arange(n_cells, dtype=np.int64).reshape(rows, cols),
                _alloc_name_grid(spans, 1, n_cells).reshape(rows, cols),
            ]
        )

        fig: go.Figure = go.Figure()
        _add_layers(
            fig,
            rows,
            cols,
            (alloc_ids, alloc_names, alloc_palette),
            access,
            hover=(
                f"{self.reg_type}%{{customdata[0]}}"
                "<br>alloc: %{customdata[1]}<extra></extra>"
            ),
            customdata=customdata,
            access_legend=self.access_legend,
        )

        fig.update_yaxes(
            title_text="index",
            title_standoff=4,
            autorange="reversed",
            automargin=False,
            **_row_ticks(rows, cols),
        )
        fig.update_xaxes(
            title_text=f"{self.reg_type} register (+ row base, {cols} per row)",
            title_standoff=4,
            automargin=False,
            **_integer_ticks(cols),
        )
        _stack_layout(
            fig,
            uirevision=f"reg:{self.reg_type}:{rows}x{cols}",
            height=int(max(190, rows * _REG_ROW_HEIGHT + 120)),
            margin=_REG_MARGIN,
            title=self.title,
        )
        return fig


# ----------------------------------------------------------- buffer component
class BufferComponent(FigureComponent):
    """One global-memory buffer as a rows x elements grid.

    Cell size is the buffer's declared element_size -- a property of the buffer,
    not of any access. Buffers have no allocations, so the lower layer is empty
    and untouched cells stay white. `stride` is the row pitch in bytes, so a
    buffer declared with stride == 0 renders as a single row.
    """

    def __init__(self, identifier: str, sort_key: int) -> None:
        self.identifier: str = identifier
        self.title = f"Buffer {identifier}"
        self.sort_key = sort_key

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        super().mount(container, on_toggle)  # creates the expansion + the plot
        with self.expansion:
            with ui.row().classes("items-center gap-4 w-full"):
                self.trail_input = ui.number(
                    label="access trail",
                    value=_DEFAULT_TRAIL,
                    min=0,
                    step=1,
                    format="%d",
                ).classes("w-28")
                self.legend_toggle = _access_legend_toggle()
                _access_legend()

    def signature(self) -> tuple:
        return (self.trail, self.access_legend)

    @property
    def trail(self) -> int:
        return int(self.trail_input.value or 0)

    @property
    def access_legend(self) -> bool:
        return bool(self.legend_toggle.value)

    def figure(self, state: KernelState) -> go.Figure | None:
        buf: BufferState | None = state.buffers.get(self.identifier)
        if buf is None or buf.size <= 0:
            return None  # nothing to show -> hidden

        cell: int = max(buf.element_size, 1)
        stride: int = buf.stride if buf.stride > 0 else max(buf.size, cell)
        cols: int = max(stride // cell, 1)
        rows: int = max(-(-buf.size // stride), 1)  # ceil
        n_cells: int = rows * cols

        # buffers have no allocations; the lower layer stays free (white)
        alloc: tuple[np.ndarray, list[str], dict[str, str]] = (
            np.zeros(n_cells, dtype=np.int32),
            [],
            {},
        )

        hits: list[Hit] = _hits(
            state.accesses, Resource.Buffer, self.identifier, self.trail
        )
        # endpoint ranges are absolute addresses, so shift them to buffer-relative
        access = _access_grid(hits, cell, n_cells, origin=buf.start)

        touched: int = int(np.count_nonzero(~np.isnan(access[0])))
        self.set_title(
            f"{self.identifier}  {buf.size} B  |  {rows} x {cols} x {cell} B  |  "
            f"{touched}/{n_cells} touched by {len(hits)} accesses"
        )

        fig: go.Figure = go.Figure()
        _add_layers(
            fig,
            rows,
            cols,
            alloc,
            access,
            hover="row %{y}, element %{x}<br>address %{customdata[0]}<extra></extra>",
            customdata=(
                buf.start + np.arange(n_cells, dtype=np.int64) * cell
            ).reshape(rows, cols),
            access_legend=self.access_legend,
        )

        fig.update_yaxes(
            title_text="row",
            title_standoff=4,
            autorange="reversed",  # row 0 at the top, like LDS and registers
            automargin=False,
            **_integer_ticks(rows),
        )
        fig.update_xaxes(
            title_text=f"element ({cols} per row, {cell} B each)",
            title_standoff=4,
            automargin=False,
            **_integer_ticks(cols),
        )
        _stack_layout(
            fig,
            uirevision=f"buf:{self.identifier}:{rows}x{cols}x{cell}",
            height=int(min(800, max(200, rows * _BUF_ROW_HEIGHT + 130))),
            margin=_LDS_MARGIN,
            title=self.identifier,
        )
        return fig


# --------------------------------------------------------------- the stack
def create_components(
    state: KernelState,
    components: dict[str, Component],
    container: Element,
    on_toggle: Callable[[], None],
) -> bool:
    """Mount every component the state calls for, drop the ones it no longer has.

    Returns True if anything changed, so the caller can restore stack order.
    """
    changed: bool = False
    priority: int = 0
    component: Component

    key: str = "info"
    if key not in components:
        component = components[key] = KernelInfoComponent(sort_key=priority)
        component.mount(container, on_toggle)
        changed = True
    priority += 1

    key = "lds"
    if state.lds.lds_size > 0:
        if key not in components:
            component = components[key] = LdsComponent(sort_key=priority)
            component.mount(container, on_toggle)
            changed = True
    elif key in components:
        components.pop(key).expansion.delete()
        changed = True
    priority += 1

    reg_types: dict[str, int] = {}
    for reg_type in ("s", "v", "acc", "ttmp"):
        reg_types[reg_type] = priority
        priority += 1

    for reg_type in state.regs:
        key = f"reg:{reg_type}"
        if key not in components:
            component = components[key] = RegisterComponent(
                reg_type=reg_type, sort_key=reg_types[reg_type]
            )
            component.mount(container, on_toggle)
            changed = True

    for key in [k for k in components if k.startswith("reg:")]:
        if key.removeprefix("reg:") not in state.regs:
            components.pop(key).expansion.delete()
            changed = True

    for i, buf_identifier in enumerate(sorted(state.buffers)):
        key = f"buf:{buf_identifier}"
        if key not in components:
            component = components[key] = BufferComponent(
                identifier=buf_identifier, sort_key=priority + i
            )
            component.mount(container, on_toggle)
            changed = True

    for key in [k for k in components if k.startswith("buf:")]:
        if key.removeprefix("buf:") not in state.buffers:
            components.pop(key).expansion.delete()
            changed = True

    return changed


# ------------------------------------------------------------------------ main
def _wait_for_shm_reader(
    interface_name: str, timeout: float = 30.0, poll_interval: float = 0.5
) -> ShmReader | None:
    deadline: float = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            return ShmReader(interface_name)
        except (FileNotFoundError, OSError):
            time.sleep(poll_interval)
    print(f"Timeout: failed to open ShmReader for '{interface_name}'")
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kernel-tag", required=True, type=str)
    parser.add_argument("--port", required=True, type=int)
    parser.add_argument("--timeout", required=False, type=float, default=30.0)
    args = parser.parse_args()

    shm_reader: ShmReader | None = _wait_for_shm_reader(
        args.kernel_tag, timeout=args.timeout
    )
    if shm_reader is None:
        return

    @ui.page("/")
    def index() -> None:
        rendered: tuple | None = None
        components: dict[str, Component] = {}

        # NiceGUI's default page wrapper is p-4 gap-4; reclaim that space
        ui.query(".nicegui-content").classes("p-2 gap-2")
        container = ui.column().classes("w-full no-wrap gap-2")

        def rerender() -> None:
            nonlocal rendered

            if create_components(_state, components, container, rerender):
                for i, c in enumerate(
                    sorted(components.values(), key=lambda c: c.sort_key)
                ):
                    c.expansion.move(container, i)

            key: tuple = (
                _state.sequence,
                tuple((c.expansion.value, c.signature()) for c in components.values()),
            )
            if key == rendered:
                return
            rendered = key

            for component in components.values():
                if not component.expansion.value:
                    continue  # collapsed -> build nothing
                component.expansion.set_visibility(component.update(_state))

        def tick() -> None:
            global _state
            received: KernelState | None = shm_reader.read_kernel_state()
            if received is not None:
                _state = received
            rerender()

        rerender()
        ui.timer(_POLL_INTERVAL, tick)

    ui.run(
        title=f"ROCm Super Assembler Kernel Viewer - {args.kernel_tag}",
        host="127.0.0.1",
        port=args.port,
        reload=False,
        show=False,
    )


if __name__ in {"__main__", "__mp_main__"}:
    main()
