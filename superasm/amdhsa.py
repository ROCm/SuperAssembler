# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# https://llvm.org/docs/AMDGPUUsage.html#code-object-metadata
# https://github.com/ROCm/rocm-llvm-python/blob/release/rocm-rel-7.1.0/rocm-llvm-python/rocm/amd_comgr/amd_hsa_kernel_descriptor.py#L762

from enum import Enum, StrEnum, IntFlag, auto
from typing import TypedDict, NotRequired

# TODO: https://llvm.org/docs/AMDGPUUsage.html#amdgpu-rounding-mode-enumeration-values-table
class FloatRoundMode(int, Enum):
    NearEven = 0
    PlusInfinity = 1
    MinusInfinity = 2
    Zero = 3

class VGprWorkItemID(int, Enum):
    X = 0
    XY = 1
    XYZ = 2
    Undefined = 3

# https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-vgpr-register-set-up-order-for-unpacked-work-item-id-method-table
def workitem_id_vgpr_requirement(enable_tid: VGprWorkItemID, packed: bool) -> int:
    if packed:
        return 1
    match enable_tid:
        case VGprWorkItemID.X:
            return 1
        case VGprWorkItemID.XY:
            return 2
        case VGprWorkItemID.XYZ:
            return 3
    return 1 # 'Work-Item Id X: Always initialized'

class SGprWorkGroupID(IntFlag):
    X = auto()
    Y = auto()
    Z = auto()

# https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-sgpr-register-set-up-order-table
def workgroup_id_sgpr_requirement(enable_bid: SGprWorkGroupID) -> int:
    regs: int = 0
    regs += 1 if enable_bid & SGprWorkGroupID.X else 0
    regs += 1 if enable_bid & SGprWorkGroupID.Y else 0
    regs += 1 if enable_bid & SGprWorkGroupID.Z else 0
    return regs

class KernelDescV3(TypedDict): # .amdhsa_kernel <name>
    amdhsa_group_segment_fixed_size: NotRequired[int] # Default 0
    amdhsa_private_segment_fixed_size: NotRequired[int] # Default 0
    amdhsa_kernarg_size: NotRequired[int] # Default 0
    amdhsa_user_sgpr_count: NotRequired[int] # Default 0
    amdhsa_user_sgpr_private_segment_buffer: NotRequired[int] # Default 0
    amdhsa_user_sgpr_dispatch_ptr: NotRequired[int] # Default 0
    amdhsa_user_sgpr_queue_ptr: NotRequired[int] # Default 0
    amdhsa_user_sgpr_kernarg_segment_ptr: NotRequired[int] # Default 0
    amdhsa_user_sgpr_dispatch_id: NotRequired[int] # Default 0
    amdhsa_user_sgpr_flat_scratch_init: NotRequired[int] # Default 0
    amdhsa_user_sgpr_private_segment_size: NotRequired[int] # Default 0
    amdhsa_wavefront_size32: NotRequired[int] # Default 0
    amdhsa_uses_dynamic_stack: NotRequired[int] # Default 0
    amdhsa_named_barrier_count: NotRequired[int] # Default 0
    amdhsa_system_sgpr_private_segment_wavefront_offset: NotRequired[int] # Default 0
    amdhsa_enable_private_segment: NotRequired[int] # Default 0
    amdhsa_system_sgpr_workgroup_id_x: NotRequired[int] # Default 1
    amdhsa_system_sgpr_workgroup_id_y: NotRequired[int] # Default 0
    amdhsa_system_sgpr_workgroup_id_z: NotRequired[int] # Default 0
    amdhsa_system_sgpr_workgroup_info: NotRequired[int] # Default 0
    amdhsa_system_vgpr_workitem_id: NotRequired[VGprWorkItemID] # Default 0 https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-system-vgpr-work-item-id-enumeration-values-table
    amdhsa_next_free_vgpr: int # Required, Maximum SGPR number explicitly referenced, plus one
    amdhsa_next_free_sgpr: int # Required, Maximum VGPR number explicitly referenced, plus one
    amdhsa_accum_offset: NotRequired[int] # Required for gfx90a+, Offset of a first AccVGPR in the unified register file
    amdhsa_reserve_vcc: NotRequired[int] # Default 1
    amdhsa_reserve_flat_scratch: NotRequired[int] # Default 1
    amdhsa_reserve_xnack_mask: NotRequired[int] # Default ?
    amdhsa_float_round_mode_32: NotRequired[int] # Default 0
    amdhsa_float_round_mode_16_64: NotRequired[int] # Default 0
    amdhsa_float_denorm_mode_32: NotRequired[int] # Default 0
    amdhsa_float_denorm_mode_16_64: NotRequired[int] # Default 0
    amdhsa_dx10_clamp: NotRequired[int] # Default 1
    amdhsa_ieee_mode: NotRequired[int] # Default 1
    amdhsa_round_robin_scheduling: NotRequired[int] # Default 0
    amdhsa_fp16_overflow: NotRequired[int] # Default 0
    amdhsa_tg_split: NotRequired[int] # Default  ?
    amdhsa_workgroup_processor_mode: NotRequired[int] # Default ? (?cumode)
    amdhsa_memory_ordered: NotRequired[int] # Default 1
    amdhsa_forward_progress: NotRequired[int] # Default 1
    amdhsa_shared_vgpr_count: NotRequired[int] # Default 0
    amdhsa_inst_pref_size: NotRequired[int] # Default 0
    amdhsa_exception_fp_ieee_invalid_op: NotRequired[int] # Default 0
    amdhsa_exception_fp_denorm_src: NotRequired[int] # Default 0
    amdhsa_exception_fp_ieee_div_zero: NotRequired[int] # Default 0
    amdhsa_exception_fp_ieee_overflow: NotRequired[int] # Default 0
    amdhsa_exception_fp_ieee_underflow: NotRequired[int] # Default 0
    amdhsa_exception_fp_ieee_inexact: NotRequired[int] # Default 0
    amdhsa_exception_int_div_zero: NotRequired[int] # Default 0
    amdhsa_user_sgpr_kernarg_preload_length: NotRequired[int] # Default 0
    amdhsa_user_sgpr_kernarg_preload_offset: NotRequired[int] # Default 0

# https://llvm.org/docs/AMDGPUUsage.html#code-object-v3-and-above-directives
class CodeObjectV3(TypedDict):
    amdgcn_target: NotRequired[str] # <target-triple>-<target-id>
    amdhsa_code_object_version: NotRequired[str] # TODO: unkown type
    amdhsa_kernel: KernelDescV3 # required, TODO change key type to Tuple [str, str | none (value)]

# .amdhsa_kernel func_name
#     .amdhsa_group_segment_fixed_size 65536
#     .amdhsa_user_sgpr_kernarg_segment_ptr 1
#     .amdhsa_system_sgpr_workgroup_id_x 1
#     .amdhsa_system_vgpr_workitem_id 0
#     .amdhsa_next_free_sgpr max_sgpr
#     .amdhsa_next_free_vgpr max_vpgr
#     .amdhsa_accum_offset max_vpgr
# .end_amdhsa_kernel

class ValueKindV3(StrEnum):
    ByValue = "by_value"
    GlobalBuffer = "global_buffer"
    DynamicSharedPointer = "dynamic_shared_pointer"
    Sampler = "sampler"
    Image = "image"
    Pipe = "pipe"
    Queue = "queue"
    HiddenGlobalOffsetX = "hidden_global_offset_x"
    HiddenGlobalOffsetY = "hidden_global_offset_y"
    HiddenGlobalOffsetZ = "hidden_global_offset_z"
    HiddenNone = "hidden_none" # padding
    HiddenPrintfBuffer = "hidden_printf_buffer"
    HiddenHostCallBuffer = "hidden_hostcall_buffer"
    HiddenDefaultQueue = "hidden_default_queue"
    HiddenCompletionAction = "hidden_completion_action"
    HiddenMultiGridSyncArg = "hidden_multigrid_sync_arg"

class AddressSpaceV3(StrEnum):
    Private = "private"
    Global = "global"
    Constant = "constant"
    Local = "local"
    Generic = "generic"
    Region = "region"

class AccessV3(StrEnum):
    ReadOnly = "read_only"
    WriteOnly = "write_only"
    ReadWrite = "read_write"

# https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-code-object-kernel-argument-metadata-map-table-v3
class KernelArgumentMetadataV3(TypedDict):
    name: NotRequired[str]
    type_name: NotRequired[str]
    size: int # Kernel argument size in bytes.
    offset: int # Kernel argument offset in bytes. The offset must be a multiple of the alignment required by the argument.
    value_kind: ValueKindV3 # required
    #.value_type Unused and deprecated. This should no longer be emitted, but is accepted for compatibility.
    pointee_align: NotRequired[int]
    address_space: NotRequired[AddressSpaceV3] # value_kind == global_buffer and dynamic_shared_pointer only
    access: NotRequired[AccessV3] # value_kind == image and pipe only
    actual_access: NotRequired[AccessV3] # global_buffer, image or pipe only
    is_const: NotRequired[bool] # global_buffer only
    is_restrict: NotRequired[bool] # global_buffer only
    is_volatile: NotRequired[bool] # global_buffer only
    is_pipe: NotRequired[bool] # global_buffer only

class KindV3(StrEnum):
    Normal = "normal"
    Init = "init"
    Fini = "fini"

# https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-code-object-kernel-metadata-map-table-v3
class KernelMetadataMapV3(TypedDict): # also Kernel Attribute Metadata Map
    name: str # required
    symbol: str # required
    language: NotRequired[str] # "Assembler"
    language_version: NotRequired[tuple[int, int]]
    args: NotRequired[list[KernelArgumentMetadataV3]]
    reqd_workgroup_size: NotRequired[tuple[int, int, int]]
    workgroup_size_hint: NotRequired[tuple[int, int, int]]
    vec_type_hint: NotRequired[str]
    device_enqueue_symbol: NotRequired[str]
    kernarg_segment_size: int # required
    group_segment_fixed_size: int # required LDS: The amount of group segment memory required by a work-group in bytes. This does not include any dynamically allocated group segment memory that may be added when the kernel is dispatched. 
    private_segment_fixed_size: int # required The amount of fixed private address space memory required for a work-item in bytes. If the kernel uses a dynamic call stack then additional space must be added to this value for the call stack.
    kernarg_segment_align: int # required 4
    wavefront_size: int # required 32/64
    sgpr_count: int # required: Number of scalar registers required by a wavefront for GFX6-GFX9. A register is required if it is used explicitly, or if a higher numbered register is used explicitly. This includes the special SGPRs for VCC, Flat Scratch (GFX7-GFX9) and XNACK (for GFX8-GFX9). It does not include the 16 SGPR added if a trap handler is enabled. It is not rounded up to the allocation granularity.
    vgpr_count: int # required: Number of vector registers required by each work-item for GFX6-GFX9. A register is required if it is used explicitly, or if a higher numbered register is used explicitly.
    agpr_count: NotRequired[int] # required: Number of accumulator registers required by each work-item for GFX90A, GFX908.
    max_flat_workgroup_size: int # required: Maximum flat work-group size supported by the kernel in work-items. Must be >=1 and consistent with ReqdWorkGroupSize if not 0, 0, 0.
    sgpr_spill_count: NotRequired[int]
    vgpr_spill_count: NotRequired[int]
    kind: NotRequired[KindV3]
    max_num_work_groups_x: NotRequired[int]
    max_num_work_groups_y: NotRequired[int]
    max_num_work_groups_z: NotRequired[int]

# https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-code-object-metadata-v3
class CodeObjectMetadataV3(TypedDict):
    # amdhsa.version
    version: tuple[int, int] # = (1, 0) required
    #printf: NotRequired[list[str]] # ID:N:S[0]:S[1]:...:S[N-1]:FormatString
    # amdhsa.kernels
    kernels: list[KernelMetadataMapV3]

class CodeObjectMetadataV4(CodeObjectMetadataV3): # version [1, 1]
    # amdhsa.target
    target: str # amdgcn-amd-amdhsa--gfx950: <target-triple> [ "-" <target-id> ]

# class CodeObjectMetadataV5(CodeObjectMetadataV4): # version [1, 2]
#     uses_dynamic_stack: NotRequired[bool]
#     workgroup_processor_mode: NotRequired[bool]

# https://llvm.org/docs/AMDGPUUsage.html#id117
# .amdgpu_metadata
# amdhsa.version: [ 1, 0 ]
# amdhsa.kernels:
#   - .name: vector_add_cpp_mubuf_add_tid
#     .symbol: vector_add_cpp_mubuf_add_tid.kd
#     .sgpr_count: 16
#     .vgpr_count: 8
#     .kernarg_segment_align: 4
#     .kernarg_segment_size: KERNEL_ARGS_SIZE
#     .group_segment_fixed_size: 65536
#     .private_segment_fixed_size: 0
#     .wavefront_size: 64
#     .max_flat_workgroup_size: FLAT_WORKGROUP_SIZE
#     .args:
#     - { .name: A, .size: 16, .offset: 0,  .value_kind: global_buffer, .address_space: global, .is_const: true}
#     - { .name: B, .size: 16, .offset: 16, .value_kind: global_buffer, .address_space: global, .is_const: true}
#     - { .name: C, .size: 16, .offset: 32, .value_kind: global_buffer, .address_space: global, .is_const: false}
# .end_amdgpu_metadata