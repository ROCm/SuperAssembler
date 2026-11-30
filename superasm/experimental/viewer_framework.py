# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Component base classes for the allocation viewer.

A component is a full-width, collapsible entry in a vertical stack. Each one
owns its own toggle, its own controls and its own colors -- components share
no state with each other.

Subclass Component (or FigureComponent), implement identifier(), sort_key()
and update(), and override mount() to fill in the body.
"""

from abc import ABC, abstractmethod
from typing import Any, Callable

import plotly.graph_objects as go
from nicegui import ui
from nicegui.element import Element


class Component(ABC):
    """One collapsible entry in the vertical stack.

    `title` is the initial caption; use set_title() to change it later.
    """

    title: str = ""
    sort_key: int = -1
    expansion: ui.expansion  # created by mount()

    @abstractmethod
    def update(self, state: Any) -> bool:
        """Refresh from state. Return False to hide the component entirely."""

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        """Create the collapsible wrapper. Call exactly once -- every call
        appends another expansion to `container`.

        Override, call super().mount(...), then fill `self.expansion`.
        """
        with container:
            self.expansion = ui.expansion(self.title, value=True).classes("w-full")
        self.expansion.props("dense-toggle header-class=text-sm-font-medium")
        self.expansion.on_value_change(lambda _: on_toggle())

    def signature(self) -> tuple:
        """Control values that affect rendering; joins the page's render key.

        Returning them here is what makes a new control trigger a redraw
        without touching the host page.
        """
        return ()

    def set_title(self, text: str) -> None:
        """Update the collapse header caption."""
        self.expansion.set_text(text)


class FigureComponent(Component):
    """Component whose body is a single full-width plotly figure."""

    plot: ui.plotly

    def mount(self, container: Element, on_toggle: Callable[[], None]) -> None:
        super().mount(container, on_toggle)
        with self.expansion:
            self.plot = ui.plotly(go.Figure()).classes("w-full min-w-0")

    def update(self, state: Any) -> bool:
        figure: go.Figure | None = self.figure(state)
        if figure is None:
            return False
        self.plot.figure = figure
        self.plot.update()
        return True

    @abstractmethod
    def figure(self, state: Any) -> go.Figure | None:
        """Build the figure, or None to hide the component."""
