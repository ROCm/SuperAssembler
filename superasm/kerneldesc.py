# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from .amdhsa import VGprWorkItemID, SGprWorkGroupID, CodeObjectV3, CodeObjectMetadataV3, KernelMetadataMapV3, KernelArgumentMetadataV3, ValueKindV3, AddressSpaceV3
from .std.generic import align_up

def cov3(sgpr_count: int, vgpr_count: int, accvgpr_count: int, ttmp_count: int, lds_size: int = 0, enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X) -> CodeObjectV3:
    vgpr_count_aligned: int = align_up(vgpr_count, align=4)
    next_free_vgpr: int =  align_up(vgpr_count_aligned + accvgpr_count, align=4)
    # TODO: test .amdgcn.next_free_vgpr and next_free_vgpr are same as computed below
    # .amdgcn.next_free_vgpr https://llvm.org/docs/AMDGPUUsage.html#amdgcn-next-free-vgpr
    # .amdgcn.next_free_vgpr https://llvm.org/docs/AMDGPUUsage.html#amdgcn-next-free-sgpr
    co: CodeObjectV3 = {
        'amdhsa_kernel': {
            'amdhsa_next_free_sgpr': sgpr_count + ttmp_count, 
            'amdhsa_next_free_vgpr': next_free_vgpr,
            'amdhsa_accum_offset': vgpr_count_aligned,
            'amdhsa_group_segment_fixed_size': lds_size,
            'amdhsa_user_sgpr_kernarg_segment_ptr': 1, # kernel argument pointer passed via s[0:1] (assuming no enable_sgpr_private_segment_buffer, enable_sgpr_dispatch_ptr, enable_sgpr_queue_ptr)
            'amdhsa_system_sgpr_workgroup_id_x': 1 if enable_bid & SGprWorkGroupID.X else 0, # block idx passed via s[2]
            'amdhsa_system_sgpr_workgroup_id_y': 1 if enable_bid & SGprWorkGroupID.Y else 0, # block idx passed via s[3]
            'amdhsa_system_sgpr_workgroup_id_z': 1 if enable_bid & SGprWorkGroupID.Z else 0, # block idx passed via s[4]
            'amdhsa_system_vgpr_workitem_id': enable_tid # thread / work-item ID in v[0] (assuming packed layout) https://llvm.org/docs/AMDGPUUsage.html#amdgpu-amdhsa-register-layout-for-packed-work-item-id-method-table
        }
    }
    return co
    
def metav3() -> CodeObjectMetadataV3:
    meta: CodeObjectMetadataV3 = {
        'version': (1, 0),
        'kernels': []
    }
    return meta

def add_kernelv3(co_meta: CodeObjectMetadataV3, kernel: KernelMetadataMapV3):
    co_meta['kernels'].append(kernel)

def kernelv3(kernel_name: str, workgroup_size: int, sgpr_count: int = 0, vgpr_count: int = 0, agpr_count: int =0, kernarg_size: int = 0, wavefront_size = 64, lds_size: int = 0) -> KernelMetadataMapV3:
    kernel: KernelMetadataMapV3 = {
        'name': kernel_name,
        'symbol': f'{kernel_name}.kd',
        'kernarg_segment_size': kernarg_size,
        'group_segment_fixed_size': lds_size,
        'private_segment_fixed_size': 0,
        'kernarg_segment_align': 4,
        'wavefront_size': wavefront_size,
        'sgpr_count': sgpr_count,
        'vgpr_count': vgpr_count,
        'agpr_count': agpr_count,
        'max_flat_workgroup_size': workgroup_size
    }
    return kernel

def add_arg(kernel: KernelMetadataMapV3, name: str, kind: ValueKindV3, size: int, address_space: AddressSpaceV3 | None = None, is_const: bool | None = None) -> int:
    args: list[KernelArgumentMetadataV3] = kernel.get('args', list())
    arg_algin: int = kernel['kernarg_segment_align']

    prev_end: int = 0
    if len(args) > 0:
        prev_arg: KernelArgumentMetadataV3 = args[-1]
        prev_end = prev_arg['offset'] + prev_arg['size']

    offset: int = align_up(prev_end, align=arg_algin)
    arg: KernelArgumentMetadataV3 = KernelArgumentMetadataV3({
        'name': name,
        'size': size,
        'value_kind': kind,
        'offset': offset
    })

    if address_space != None:
        arg['address_space'] = address_space
    
    if is_const != None:
        arg['is_const'] = is_const

    args.append(arg)
    kernel['args'] = args
    kernel['kernarg_segment_size'] = offset + size

    return offset

def arg_int32(kernel: KernelMetadataMapV3, name: str) -> int:
    return add_arg(kernel=kernel, name=name, kind=ValueKindV3.ByValue, size=4)

def arg_int64(kernel: KernelMetadataMapV3, name: str) -> int:
    return add_arg(kernel=kernel, name=name, kind=ValueKindV3.ByValue, size=8)

def arg_srsrc(kernel: KernelMetadataMapV3, name: str) -> int:
    return add_arg(kernel=kernel, name=name, kind=ValueKindV3.ByValue, size=16)

def arg_ptr64(kernel: KernelMetadataMapV3, name: str, is_const: bool = False) -> int:
    return add_arg(kernel=kernel, name=name, kind=ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=is_const)

def arg_ptr64_const(kernel: KernelMetadataMapV3, name: str) -> int:
    return add_arg(kernel=kernel, name=name, kind=ValueKindV3.GlobalBuffer, size=8, address_space=AddressSpaceV3.Global, is_const=True)