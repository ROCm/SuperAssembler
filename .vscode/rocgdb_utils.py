# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""ROCgdb LDS / global memory inspection.

Commands:  lds  <off>       [count] [fmt] [per_line]
           gmem <addr-expr> [count] [fmt] [per_line]
Watch:     $lds(off, count[, "fmt"[, array_len]])
           $gmem(addr, count[, "fmt"[, array_len]])

fmt: hex (default, = u32 shown as hex)
     u8  u16 u32 u64   i8 i16 i32 i64
     fp32 fp64 fp16 bf16 fp8 bf8

Without array_len, `count` is the number of ELEMENTS of fmt.
With array_len, `count` is the number of ARRAYS of `array_len` elements each:

    $lds(0, 4, "u32", 64)      4 rows x 64 dwords = 1 KiB
    $lds(0, 640, "u32", 64)    all 160 KiB of gfx950 LDS

    bytes = count * array_len * sizeof(fmt)

The Watch pane previews each row's values inline, so one expand shows
count rows, each already displaying all array_len values.
Append ",x" for hex:  $lds(0, 4, "u32", 64),x

"setupCommands": [
  { "text": "source ${workspaceFolder}/.vscode/rocgdb_utils.py" }
]
"""

import re
import struct
from typing import Any, Callable, Dict, List, Optional, Tuple

import gdb  # type: ignore[import-not-found]


# ---------------------------------------------------------------- decoders

def _f16(h: int) -> float:
    return struct.unpack("<e", struct.pack("<H", h & 0xFFFF))[0]


def _bf16(h: int) -> float:
    return struct.unpack("<f", struct.pack("<I", (h & 0xFFFF) << 16))[0]


def _fp8(b: int, ebits: int) -> float:
    """Decode E4M3FN (ebits=4) or E5M2 (ebits=5)."""
    mbits: int = 7 - ebits
    bias: int = (1 << (ebits - 1)) - 1
    s, e, m = b >> 7, (b >> mbits) & ((1 << ebits) - 1), b & ((1 << mbits) - 1)
    sign: float = -1.0 if s else 1.0
    if e == (1 << ebits) - 1 and (ebits == 5 or m == 7):
        return sign * float("inf") if (ebits == 5 and m == 0) else float("nan")
    if e == 0:
        return sign * 2.0 ** (1 - bias) * (m / (1 << mbits))
    return sign * 2.0 ** (e - bias) * (1.0 + m / (1 << mbits))


# fmt -> (gdb type name, element size, struct code)
_SPEC: Dict[str, Tuple[str, int, str]] = {
    "hex":  ("unsigned int",   4, "I"),
    "u8":   ("unsigned char",  1, "B"),
    "u16":  ("unsigned short", 2, "H"),
    "u32":  ("unsigned int",   4, "I"),
    "u64":  ("unsigned long",  8, "Q"),
    "i8":   ("signed char",    1, "b"),
    "i16":  ("short",          2, "h"),
    "i32":  ("int",            4, "i"),
    "i64":  ("long",           8, "q"),
    "fp32": ("float",          4, "f"),
    "fp64": ("double",         8, "d"),
}

# fmt -> (element size, raw->float decoder); rendered as float[]
_DECODE: Dict[str, Tuple[int, Callable[[int], float]]] = {
    "fp16": (2, _f16),
    "bf16": (2, _bf16),
    "fp8":  (1, lambda b: _fp8(b, 4)),
    "bf8":  (1, lambda b: _fp8(b, 5)),
}

_FMTS: Tuple[str, ...] = tuple(_SPEC) + tuple(_DECODE)
_UNIT: Dict[int, str] = {1: "b", 2: "h", 4: "w", 8: "g"}
_SIGNED: Tuple[str, ...] = ("i8", "i16", "i32", "i64")


# ---------------------------------------------------------------- reading

def _int(expr: str) -> int:
    """Evaluate a GDB expression: '0x20', '4*64', '$s0', 'sizeof(x)'."""
    return int(gdb.parse_and_eval(expr))


def _read_bytes(addr: str, nbytes: int, echo: bool = False) -> bytes:
    """Read `nbytes` from `addr` (may be address-space qualified, e.g. local#0x0)."""
    step: int = 4 if nbytes % 4 == 0 else 1
    n: int = nbytes // step
    cmd: str = f"x/{n}x{_UNIT[step]} {addr}"
    if echo:
        gdb.write(f"({cmd})\n")

    out: str = gdb.execute(cmd, to_string=True)
    vals: List[int] = []
    for line in out.splitlines():
        if ":" in line:
            vals += [int(t, 16) for t in
                     re.findall(r"0x[0-9a-fA-F]+", line.split(":", 1)[1])]
    if len(vals) < n:
        raise gdb.GdbError(f"read {len(vals) * step}/{nbytes} bytes at {addr}")
    return b"".join(v.to_bytes(step, "little") for v in vals[:n])


def _elements(addr: str, total: int, fmt: str,
              echo: bool = False) -> Tuple[List[Any], bytes, gdb.Type, int]:
    """Return (values, buffer matching the gdb type, gdb element type, elem size)."""
    if fmt not in _FMTS:
        raise gdb.GdbError(f"unknown format {fmt!r}; use {'|'.join(_FMTS)}")

    if fmt in _DECODE:
        size, decode = _DECODE[fmt]
        raw: bytes = _read_bytes(addr, total * size, echo)
        code: str = {1: "B", 2: "H"}[size]
        vals: List[Any] = [decode(i) for i in struct.unpack(f"<{total}{code}", raw)]
        return vals, struct.pack(f"<{total}f", *vals), gdb.lookup_type("float"), size

    tname, size, code = _SPEC[fmt]
    raw = _read_bytes(addr, total * size, echo)
    vals = list(struct.unpack(f"<{total}{code}", raw))
    return vals, raw, gdb.lookup_type(tname), size


# ---------------------------------------------------------------- printing

def _render(vals: List[Any], fmt: str, size: int, base: int,
            per_line: int = 8) -> str:
    if fmt in _DECODE or fmt in ("fp32", "fp64"):
        cells: List[str] = [f"{v:.4g}" for v in vals]
    elif fmt in _SIGNED:
        cells = [f"{v}" for v in vals]
    else:
        cells = [f"{v & ((1 << (size * 8)) - 1):0{size * 2}x}" for v in vals]

    width: int = max(len(c) for c in cells)
    if per_line < 1:
        per_line = 8
    return "".join(
        f"{base + i * size:#07x}: "
        + " ".join(c.rjust(width) for c in cells[i:i + per_line]) + "\n"
        for i in range(0, len(vals), per_line)
    )


class _Dump(gdb.Command):
    """lds <off> [count] [fmt] [per_line]  /  gmem <addr-expr> [count] [fmt] [per_line]"""

    def __init__(self, name: str, local: bool) -> None:
        super().__init__(name, gdb.COMMAND_DATA)
        self.local: bool = local

    def invoke(self, arg: str, from_tty: bool) -> None:
        a: List[str] = gdb.string_to_argv(arg)
        if not a:
            raise gdb.GdbError(
                f"usage: {'lds <off>' if self.local else 'gmem <addr-expr>'} "
                f"[count] [{'|'.join(_FMTS)}] [per_line]")

        fmt: str = "hex"
        per_line: int = 8
        for i, tok in enumerate(a):
            if tok.lower() in _FMTS:
                fmt = tok.lower()
                if len(a) > i + 1:
                    per_line = _int(" ".join(a[i + 1:]))
                a = a[:i]
                break

        if not a:
            raise gdb.GdbError("missing address/offset")

        base: int = _int(a[0])
        addr: str = f"local#{base:#x}" if self.local else a[0]
        count: int = _int(" ".join(a[1:])) if len(a) > 1 else 16

        vals, _, _, size = _elements(addr, count, fmt, echo=True)
        gdb.write(_render(vals, fmt, size, base, per_line))


class _Fn(gdb.Function):
    """$lds(off, count[, fmt[, array_len]]) -- usable in the Watch pane."""

    def __init__(self, name: str, local: bool) -> None:
        super().__init__(name)
        self.local: bool = local

    @staticmethod
    def _as_str(v: gdb.Value) -> str:
        raw: str = (v.string() if v.type.code in (gdb.TYPE_CODE_ARRAY,
                                                  gdb.TYPE_CODE_PTR)
                    else chr(int(v)))
        return raw.strip().strip("'\"").lower()

    def invoke(self, addr: gdb.Value, count: gdb.Value,
               fmt: Optional[gdb.Value] = None,
               array_len: Optional[gdb.Value] = None) -> gdb.Value:
        base: int = int(addr) & 0xFFFFFFFFFFFFFFFF
        target: str = f"local#{base:#x}" if self.local else f"{base:#x}"

        kind: str = self._as_str(fmt) if fmt is not None else "hex"
        n: int = int(count)
        alen: int = int(array_len) if array_len is not None else 0
        if n < 1 or alen < 0:
            raise gdb.GdbError("count must be >= 1 and array_len >= 0")

        _, buf, elem, _ = _elements(target, n * alen if alen else n, kind)
        vtype: gdb.Type = (elem.array(alen - 1).array(n - 1) if alen
                           else elem.array(n - 1))
        return gdb.Value(buf, vtype)  # type: ignore


_Dump("lds", local=True)
_Dump("gmem", local=False)
_Fn("lds", local=True)
_Fn("gmem", local=False)
