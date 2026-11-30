# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable, Sequence

from ..amdhsa import SGprWorkGroupID, VGprWorkItemID, workgroup_id_sgpr_requirement, workitem_id_vgpr_requirement
from ..debuginfo import DbgOptions
from ..kernel import KernelFile
from ..function import Function
from ..regs import SReg, VReg
from ..std.cdna3.lib import StdLib
from ..std.gpr_allocator import SGprAllocator, VGprAllocator, AccGprAllocator, TtmpGprAllocator, sgpr_alloc, vgpr_alloc, accgpr_alloc, ttmpgpr_alloc
from ..std.lds_allocator import LdsAllocator
from ..gen.cdna3_isa import CDNA3
from ..gen.cdna4_isa import CDNA4

# TODO FW: implement more generic kernel register setup code based on arch features: https://llvm.org/docs/AMDGPUUsage.html#amdgpu-processor-table
# For now we only target CDNA processors and assume 'Architected flat scratch' + 'Packed work-item IDs'
class KernelBuilder:
    def __init__(self, kernel_file: KernelFile | None = None, func_name: str = "test_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, lds_size: int = 64*1024, banks: int = 32, sgprs: int = 102, vgprs: int = 256, agprs: int = 256, ttmpregs: int = 16, dbg_options: DbgOptions = DbgOptions.Non):
        self.func_name: str = func_name
        self.kernel_file: KernelFile = kernel_file or KernelFile(dbg_options=dbg_options)
        self.function: Function = self.kernel_file.function_begin(name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size)
        self.std: StdLib = StdLib(func=self.function)

        self.lds: LdsAllocator = LdsAllocator(size=lds_size, banks=banks)
        self.s: SGprAllocator = sgpr_alloc(num_regs=sgprs)
        self.v: VGprAllocator = vgpr_alloc(num_regs=vgprs)
        self.a: AccGprAllocator = accgpr_alloc(num_regs=agprs)
        self.ttmp: TtmpGprAllocator = ttmpgpr_alloc(num_regs=ttmpregs)

        # https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-initial-kernel-execution-state
        # https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-kernel-prolog-private-segment-buffer
        # https://llvm.org/docs/AMDGPUUsage.html#amdgpu-processor-table CDNA processors are 'Architected flat scratch' + 'Packed work-item IDs' So no private segment V# allocated
        co = self.function.codeobject["amdhsa_kernel"]
        self.kargptr: Sequence[SReg] = self.s.alloc(2) if co.get('amdhsa_user_sgpr_kernarg_segment_ptr', 0) == 1 else []
        workgroup_id_sgprs: int = workgroup_id_sgpr_requirement(enable_bid=enable_bid)
        self.bid: Sequence[SReg] = self.s.alloc(workgroup_id_sgprs, array=True, name="work-group-id") if workgroup_id_sgprs > 0 else []
        self.tid: Sequence[VReg] = self.v.alloc(workitem_id_vgpr_requirement(enable_tid=enable_tid, packed=True), array=True, name="work-item-id")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.function.set_lds_size(self.lds.max_allocated)
        self.kernel_file.function_end()

class CDNA3Kernel(KernelBuilder, CDNA3):
    def __init__(self, kernel_file: KernelFile | None = None, func_name: str = "cdna3_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non):
        KernelBuilder.__init__(self, kernel_file=kernel_file, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, lds_size=64*1024, banks=32, sgprs=102, vgprs=256, agprs=256, ttmpregs=16, dbg_options=dbg_options)
        CDNA3.__init__(self, self.function)

def cdna3_kernel(build: Callable[[CDNA3Kernel], Any], kernel_file: KernelFile | None = None, func_name: str = "cdna3_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non) -> KernelFile:
    with CDNA3Kernel(kernel_file=kernel_file, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options) as ctx:
        build(ctx)
        return ctx.kernel_file

class CDNA4Kernel(KernelBuilder, CDNA4):
    def __init__(self, kernel_file: KernelFile | None = None, func_name: str = "cdna4_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non):
        KernelBuilder.__init__(self, kernel_file=kernel_file, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, lds_size=160*1024, banks=64, sgprs=102, vgprs=256, agprs=256, ttmpregs=16, dbg_options=dbg_options)
        CDNA4.__init__(self, self.function)

def cdna4_kernel(build: Callable[[CDNA4Kernel], Any], kernel_file: KernelFile | None = None, func_name: str = "cdna3_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64, dbg_options: DbgOptions = DbgOptions.Non) -> KernelFile:
    with CDNA4Kernel(kernel_file=kernel_file, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, dbg_options=dbg_options) as ctx:
        build(ctx)
        return ctx.kernel_file