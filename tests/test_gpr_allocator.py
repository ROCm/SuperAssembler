# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.std.gpr_allocator import sgpr_alloc, SGprAllocator

def test_aligned_alloc_bubble_end_edge():
    s: SGprAllocator = sgpr_alloc()
    assert s.num_regs == 102
    assert s.num_free() == 102
    assert s.num_used() == 0
    s0_2 = s.alloc(3)
    assert s0_2[0].index == 0 and s0_2[-1].index == 2
    s3_7 = s.alloc(5)
    assert s3_7[0].index == 3 and s3_7[-1].index == 7
    s8_9 = s.alloc(2)
    assert s8_9[0].index == 8 and s8_9[-1].index == 9

    assert s.num_used() == 10
    assert s.num_free() == 102-10
    
    s3_7.free()
    assert s3_7[0].index == -1 and s3_7[-1].index == -1
    assert s.num_used() == 5
    assert s.num_free() == 102-5

    s4_7 = s.alloc(4, align=2)
    assert s4_7[0].index == 4 and s4_7[-1].index == 7

    assert s.num_used() == 9
    assert s.num_free() == 102-9

    assert s._free_bubbles[0][0].index == 3