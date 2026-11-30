# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes
from enum import Enum

class AddTID(int, Enum):
    Disable = 0
    Enable = 1

class VMMode(int, Enum):
    DropOrZero = 0      # Drop Write / Read 0
    InvalidError = 1    # SEGFAULT

# BUF_FMT used for data_format when using un-typed MUBUF instructions
class DataFormat(int, Enum):
    DF_INVALID                                    = 0x00000000
    DF_8_UNORM                                    = 0x00000001
    DF_8_SNORM                                    = 0x00000002
    DF_8_USCALED                                  = 0x00000003
    DF_8_SSCALED                                  = 0x00000004
    DF_8_UINT                                     = 0x00000005
    DF_8_SINT                                     = 0x00000006
    DF_16_UNORM                                   = 0x00000007
    DF_16_SNORM                                   = 0x00000008
    DF_16_USCALED                                 = 0x00000009
    DF_16_SSCALED                                 = 0x0000000a
    DF_16_UINT                                    = 0x0000000b
    DF_16_SINT                                    = 0x0000000c
    DF_16_FLOAT                                   = 0x0000000d
    DF_8_8_UNORM                                  = 0x0000000e
    DF_8_8_SNORM                                  = 0x0000000f
    DF_8_8_USCALED                                = 0x00000010
    DF_8_8_SSCALED                                = 0x00000011
    DF_8_8_UINT                                   = 0x00000012
    DF_8_8_SINT                                   = 0x00000013
    DF_32_UINT                                    = 0x00000014
    DF_32_SINT                                    = 0x00000015
    DF_32_FLOAT                                   = 0x00000016
    DF_16_16_UNORM                                = 0x00000017
    DF_16_16_SNORM                                = 0x00000018
    DF_16_16_USCALED                              = 0x00000019
    DF_16_16_SSCALED                              = 0x0000001a
    DF_16_16_UINT                                 = 0x0000001b
    DF_16_16_SINT                                 = 0x0000001c
    DF_16_16_FLOAT                                = 0x0000001d

class NumericFormat(int, Enum): # BUF_NUM_FORMAT used for num_format
    UNORM                               = 0x00000000
    SNORM                               = 0x00000001
    USCALED                             = 0x00000002
    SSCALED                             = 0x00000003
    UINT                                = 0x00000004
    SINT                                = 0x00000005
    RESERVED_6                          = 0x00000006
    FLOAT                               = 0x00000007

class IndexStride(int, Enum): 
    IS_8 = 0  # 8 bytes
    IS_16 = 1 # 16 bytes
    IS_32 = 2 # 32 bytes
    IS_64 = 3 # 64 bytes

class BufSrd(ctypes.LittleEndianStructure):
    """
    Private (Scratch) Buffer:
        Used when: AddTID==1 && IdxEn==0
        For this buffer, there is no range checking.
    Raw Buffer:
        Used when: AddTID==0 && SWizzleEn==0 && IdxEn==0
        Out of Range if: (InstOffset + (OffEN ? vgpr_offset : 0)) >= NumRecords
    Structured Buffer:
        Used when: AddTID==0 && Stride!=0 && IdxEn==1
        Out of Range if: Index(vgpr) >= NumRecords

    num_records: In units of: (inst_idxen == 1) ? Bytes : Stride
    const_stride:
        Stride of the record in bytes (0 to 16,383 bytes, or 0 to 262,143 bytes).
        Normally 14 bits, but is extended to 18-bits when:
        const_add_tid_enable = true used with MUBUF instructions which are not format types (or cache invalidate/WB).
        This is extension intended for use with scratch (private) buffers.
    """

    _pack_ = 1
    _fields_ = [
        ("base", ctypes.c_uint64, 48),          # Byte address.
        ("stride", ctypes.c_uint64, 14),        # Stride in Bytes
        ("cache_swizzle", ctypes.c_uint64, 1),  # Buffer access; optionally, swizzle texture cache TC L1 cache banks
        ("swizzle_enable", ctypes.c_uint64, 1), # Swizzle AOS according to stride, index_stride, and element_size, else linear (stride * index + offset).
        #  offset 64
        ("num_records", ctypes.c_uint32, 32),   # Number of records in the buffer.
                                                # In units of Bytes for raw buffers
                                                # In units of Stride for structured buffers, and ignored for private (scratch) buffers.
                                                # In units of: (inst_idxen == 1) ? Bytes : Stride
        # offset 96
        ("dst_sel_x", ctypes.c_uint32, 3),
        ("dst_sel_y", ctypes.c_uint32, 3),
        ("dst_sel_z", ctypes.c_uint32, 3),
        ("dst_sel_w", ctypes.c_uint32, 3),
        # offset 108:
        ("num_format", ctypes.c_uint32, 3),     # 0 = Any for MUBUF. MTBUF Numeric data type (float, int, ...).
        ("data_format", ctypes.c_uint32, 4),    # Number of fields and size of each field. For MUBUF instructions with ADD_TID_EN = 1 This field holds Stride [17:14].
        ("user_vm_enable", ctypes.c_uint32, 1), # Resource is mapped via tiled pool / heap
        ("user_vm_mode", ctypes.c_uint32, 1),   # Use UserVMMode for Unmapped behavior: 0: null (return 0 / drop write); 1:invalid (results in error)
        ("index_stride", ctypes.c_uint32, 2),   # 8, 16, 32, or 64. Used for swizzled buffer addressing.
        ("add_tid_enable", ctypes.c_uint32, 1), # Add thread ID to the index for to calculate the address
        ("reserved1", ctypes.c_uint32, 3),      # Reserved. Must be set to zero
        ("non_volatile", ctypes.c_uint32, 1),   # Non-volatile (0=volatile)
        ("reserved2", ctypes.c_uint32, 2),
        ("type", ctypes.c_uint32, 2)            # Value == 0 for buffer (SQ_RSRC_BUF). Overlaps upper two bits of four-bit TYPE field in 128-bit T# resource.
    ]

    def get_base(self) -> int:
        return int(self.base)

    def set_base(self, base: int):
        assert 0 <= base <= 0xffff_ffff_ffff, "base must be ptr48"
        self.base = (base & 0xffff_ffff_ffff)

    def get_stride(self) -> int:
        """Return the encoded stride as a full 18-bit value."""
        extension: int = int(self.data_format) if self.add_tid_enable == AddTID.Enable else 0
        return int(self.stride) | (extension << 14)

    def set_stride(self, stride: int):
        if self.add_tid_enable == AddTID.Disable:
            assert 0 <= stride <= 0x3fff, "stride must be in 0..3fff" # 14bit
        else:
            assert 0 <= stride <= 0x3ffff, "stride must be in 0..3ffff" # 18bit
            self.data_format = ((stride & 0x3C000) >> 14) # 0011 1100 0000 0000 0000 mask >> 14 extract
        self.stride = (stride & 0x3fff)

    def add_tid_enabled(self) -> bool:
        return self.add_tid_enable == AddTID.Enable
    
def print_bufsrd(srd: BufSrd):
    print(f"base:\t\t{srd.base} [{srd.base:#x}]")
    print(f"stride:\t\t{srd.stride} [{srd.stride:#x}]")
    print(f"cache_swizzle:\t{srd.cache_swizzle}")
    print(f"swizzle_enable:\t{srd.swizzle_enable}")
    print(f"num_records:\t{srd.num_records} [{srd.num_records:#x}]")
    print(f"dst_sel_x:\t{srd.dst_sel_x}")
    print(f"dst_sel_y:\t{srd.dst_sel_y}")
    print(f"dst_sel_z:\t{srd.dst_sel_z}")
    print(f"dst_sel_w:\t{srd.dst_sel_w}")
    print(f"num_format:\t{srd.num_format} [{NumericFormat(srd.num_format)}]")
    print(f"data_format:\t{srd.data_format} [{DataFormat(srd.data_format)}]")
    print(f"user_vm_enable:\t{srd.user_vm_enable}")
    print(f"user_vm_mode:\t{srd.user_vm_mode} [{VMMode(srd.user_vm_mode)}]")
    print(f"index_stride:\t{srd.index_stride} [{IndexStride(srd.index_stride)}]")
    print(f"add_tid_enable:\t{srd.add_tid_enable} [{AddTID(srd.add_tid_enable)}]")
    print(f"reserved1:\t{srd.reserved1}")
    print(f"non_volatile:\t{srd.non_volatile}")
    print(f"reserved2:\t{srd.reserved2}")
    print(f"type:\t{srd.type}")

class BufSrdUnion(ctypes.Union):
    _pack_ = 1
    _fields_ = [
        ("buf", BufSrd),
        ("u32", ctypes.c_uint32 * 4),
    ]

def bufsrd_from_u32s(base: int, base_stride_swizzle: int, num_records: int, flags: int) -> BufSrd:
    u: BufSrdUnion = BufSrdUnion()
    u.u32[0] = ctypes.c_uint32(base)
    u.u32[1] = ctypes.c_uint32(base_stride_swizzle)
    u.u32[2] = ctypes.c_uint32(num_records)
    u.u32[3] = ctypes.c_uint32(flags)
    return u.buf

def u32_from_bufsrd(srd: BufSrd) -> tuple[int, int, int, int]:
    u: BufSrdUnion = BufSrdUnion(srd)
    result: tuple[int, int, int, int] = (int(u.u32[0]), int(u.u32[1]), int(u.u32[2]), int(u.u32[3]))
    return result

def mubuf_host(base: int, num_records: int, stride: int = 0, add_tid: AddTID = AddTID.Disable, data_format: DataFormat = DataFormat.DF_32_FLOAT, vm_mode: VMMode = VMMode.DropOrZero, non_volatile: bool = False) -> BufSrd:
    assert isinstance(base, int), f"{base} must be of type int for address masking!"
    if add_tid == AddTID.Disable:
        assert 0 <= stride <= 0x3fff, "stride must be in 0..3fff" # 14bit
    else:
        assert 0 <= stride <= 0x3ffff, "stride must be in 0..3ffff" # 18bit

    assert 0 <= num_records <= 0xffff_ffff, "num_records must be u32"
    assert 0 <= base <= 0xffff_ffff_ffff, "base must be ptr48"

    stride_18bit_extension: int = ((stride & 0x3C000) >> 14) # 0011 1100 0000 0000 0000 mask >> 14 extract

    srd: BufSrd = BufSrd(
        base=(base & 0xffff_ffff_ffff), # 48 bit mask
        stride=(stride & 0x3fff), # 14-bit mask: 0011 1111 1111 1111
        cache_swizzle=0,
        swizzle_enable=0,
        num_records=num_records,
        dst_sel_x=0,
        dst_sel_y=0,
        dst_sel_z=0,
        dst_sel_w=0,
        num_format=0,
        data_format=data_format.value if add_tid == AddTID.Disable else stride_18bit_extension, # 0011 1100 0000 0000 0000: ADD_TID_EN = 1 This field holds Stride [17:14].
        user_vm_enable=0,
        user_vm_mode=vm_mode.value,
        index_stride=0,
        add_tid_enable=add_tid.value,
        reserved1=0,
        non_volatile=1 if non_volatile else 0,
        reserved2=0,
        type=0 # buffer
        )
    #print(f"SQ_RSRC_BUF: {bytes(srd).hex()}")
    return srd