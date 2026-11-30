# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import sys
from enum import IntFlag, auto
from types import FrameType

SUPERASM_MODULE_EXCLUSION: tuple[str, ...] = ("superasm.debuginfo", "superasm.function", "superasm.encoding", "superasm.gen.")

def first_frame_not_in_prefix(prefix: str | tuple[str, ...], start_depth: int = 0) -> FrameType:
    frame:FrameType | None = sys._getframe(start_depth)
    while frame is not None:
        mod_name: str = frame.f_globals.get('__name__', '')
        if not (mod_name.startswith(prefix)):
            return frame
        frame = frame.f_back
    raise ValueError(f"Frame[{start_depth}] did not match prefix {prefix}")

class DbgInfo:
    def __init__(self, file: str, func: str, line: int, col: int, stack: str) -> None:
        self.file: str = file
        self.func: str = func
        self.line: int = line
        self.col: int = col
        self.stack: str = stack

    @staticmethod
    def from_frame(frame: FrameType) -> 'DbgInfo':
        col: int = 0
        idx: int = frame.f_lasti // 2
        for i, (_, _, sc, _) in enumerate(frame.f_code.co_positions()):
            if i == idx and sc is not None:
                col = sc
                break
        func: str = frame.f_code.co_name
        return DbgInfo(
            file=frame.f_code.co_filename,
            func=func,
            line=frame.f_lineno,
            col=col,
            stack=f"{frame.f_globals.get('__name__', '')}.{func}",
        )

def get_dbginfo() -> DbgInfo:
    return DbgInfo.from_frame(first_frame_not_in_prefix(SUPERASM_MODULE_EXCLUSION))

class DbgOptions(IntFlag):
    Non = 0
    PrintEmittedInstToStdOut = auto()
    PrintEmittedInstToStdOutWithLineNumber = auto()
    EmitDwarfDebugLineInfo = auto()
    EmitStackComments = auto()
    RequiresDbgInfo = EmitDwarfDebugLineInfo | EmitStackComments

def requires_dbg_info(options: DbgOptions) -> bool:
    return (options & DbgOptions.RequiresDbgInfo) != 0

def emit_dbg_line(options: DbgOptions) -> bool:
    return DbgOptions.EmitDwarfDebugLineInfo in options

def emit_dbg_stack(options: DbgOptions) -> bool:
    return DbgOptions.EmitStackComments in options