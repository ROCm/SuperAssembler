# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable, Tuple

from ..debuginfo import DbgOptions
from ..amdhsa import SGprWorkGroupID, VGprWorkItemID

from .kernel_builder import CDNA3Kernel, CDNA4Kernel

from ..rtc.program import Function as RtcFunction, Module as RtcModule
from ..rtc.build_utils import build_kernel_file
from ..rtc.hip_utils import get_arch, hip_check, hip

def compile_cdna3_kernel(build: Callable[[CDNA3Kernel], Any], func_name: str = "cdna3_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non) -> RtcFunction:
    with CDNA3Kernel(func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options) as ctx:
        build(ctx)
        return build_kernel_file(ctx.kernel_file, kernel_name=func_name, arch=get_arch() or "gfx942").function(symbol=func_name)

def compile_cdna4_kernel(build: Callable[[CDNA4Kernel], Any], func_name: str = "cdna4_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non) -> RtcFunction:
    with CDNA4Kernel(func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options) as ctx:
        build(ctx)
        return build_kernel_file(ctx.kernel_file, kernel_name=func_name, arch=get_arch() or "gfx950").function(symbol=func_name)

class CDNA3Executer(CDNA3Kernel):
    def __init__(self, grid: Tuple[int, int, int], block: Tuple[int, int, int], enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, args: list | None = None, dbg_options: DbgOptions = DbgOptions.Non):
        super().__init__(func_name="cdna3_kernel", enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options)
        self.args: list | None = args
        self.grid: Tuple[int, int, int] = grid
        self.block: Tuple[int, int, int] = block

    def __enter__(self):
        super().__enter__()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        suppress: bool | None = super().__exit__(exc_type, exc_value, traceback)
        if exc_type is None:
            module: RtcModule = build_kernel_file(self.kernel_file, arch=get_arch() or "gfx942")
            func: RtcFunction = module.function("cdna3_kernel")
            func.call(self.args, grid=self.grid, block=self.block)
            hip_check(hip.hipDeviceSynchronize())
        return suppress

class CDNA4Executer(CDNA4Kernel):
    def __init__(self, grid: Tuple[int, int, int], block: Tuple[int, int, int], enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, args: list | None = None, dbg_options: DbgOptions = DbgOptions.Non):
        super().__init__(func_name="cdna4_kernel", enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options)
        self.args: list | None = args
        self.grid: Tuple[int, int, int] = grid
        self.block: Tuple[int, int, int] = block

    def __enter__(self):
        super().__enter__()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        suppress: bool | None = super().__exit__(exc_type, exc_value, traceback)
        if exc_type is None:
            module: RtcModule = build_kernel_file(self.kernel_file, arch=get_arch() or "gfx950")
            func: RtcFunction = module.function("cdna4_kernel")
            func.call(self.args, grid=self.grid, block=self.block)
            hip_check(hip.hipDeviceSynchronize())
        return suppress