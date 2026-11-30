# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""
Tests for LDS Allocator
"""

import pytest

from superasm.std.lds_allocator import Lds, LdsAllocator, LdsTuple

def test_assert_on_invalid_element_size():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=0)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=-1)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=-1*lds.size)

def test_assert_on_invalid_elements():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=1, elements=0)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=1, elements=-1)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=1, elements=-1*lds.size)

def test_assert_on_invalid_element_size_and_elements():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=0, elements=0)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=-1, elements=-1)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=-1, elements=0)
    with pytest.raises(AssertionError):
        lds.alloc(element_size=0, elements=-1*lds.size)

def test_assert_on_overrun():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)
    assert lds.size == 1024
    with pytest.raises(AssertionError):
        lds.alloc(1234)
    assert lds.num_free() == 1024

def test_merge_and_reuse_one_bubble():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)

    a0: Lds = lds.alloc(2, name="a0")
    a1: Lds = lds.alloc(4, 3, name="a1")
    a2: Lds = lds.alloc(4, 4, name="a2")
    a3: Lds = lds.alloc(3, name="a3")

    assert len(lds._free_bubbles) == 1
    assert len(lds._used_bubbles) == 4

    assert a0.size == 2
    assert a1.size == 12
    assert a2.size == 16
    assert a3.size == 3
    
    assert lds.num_used() == 2+12+16+3
    assert lds.num_free() == 1024-(2+12+16+3)

    a1_start: int = a1.start
    a2_end:int = a2.end

    lds.free(a1)
    assert not a1._valid()
    assert len(lds._free_bubbles) == 2
    assert len(lds._used_bubbles) == 3

    assert lds.num_used() == 2+16+3
    assert lds.num_free() == 1024-(2+16+3)

    assert lds.find_alloc_for_addr(a2.start) != None
    lds.free(a2)
    assert lds.find_alloc_for_addr(a2_end-1) == None

    assert not a2._valid()
    assert len(lds._free_bubbles) == 2 # still just 2 as a1 and a2 should be merged
    assert len(lds._used_bubbles) == 2

    assert lds.num_used() == 2+3
    assert lds.num_free() == 1024-(2+3)

    merged:Lds = lds._free_bubbles[0]
    assert merged.start == a1_start
    assert merged.end == a2_end
    assert merged.size == 12+16
    assert lds.find_alloc_for_addr(merged.start) == None
    assert lds.find_alloc_for_addr(merged.start + merged.size//2) == None

    remainder: Lds = lds._free_bubbles[1]
    assert remainder.start == a3.end == (2+12+16+3)
    assert remainder.size == 1024-(2+12+16+3)
    assert remainder.end == 1024
    assert lds.find_alloc_for_addr(remainder.start) == None
    assert lds.find_alloc_for_addr(remainder.start + remainder.size//2) == None

def test_scoped_allocation():
    lds: LdsAllocator = LdsAllocator(1024, banks=32)

    a0: Lds = lds.alloc(2, name="a0")
    with lds.alloc(element_size=[12, 16]) as (a1, a2):
        assert a1.size == 12
        assert a2.size == 16
        assert len(lds._free_bubbles) == 1
        assert len(lds._used_bubbles) == 3
    
    assert len(lds._free_bubbles) == 1
    assert len(lds._used_bubbles) == 1
    assert lds._used_bubbles[0].start == a0.start
    assert lds._used_bubbles[0].end == a0.end
    assert lds._free_bubbles[0].start == a0.end

    a3: Lds = lds.alloc(3, name="a3")
    assert len(lds._free_bubbles) == 1
    assert len(lds._used_bubbles) == 2
    assert lds._free_bubbles[0].start == a3.end
    assert lds._used_bubbles[1].start == a3.start

def test_batch_element_size():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)

    element_size: list[int] = [1, 1, 4, 5, 64]
    alloc: LdsTuple = lds.alloc(element_size=element_size)
    for a, es in zip(alloc, element_size):
        assert a.element_size == es
        assert a.elements == 1
        assert a.size == es

def test_batch_elements():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)

    elements: list[int] = [1, 1, 4, 5, 64]
    alloc: LdsTuple = lds.alloc(element_size=1, elements=elements)
    for a, e in zip(alloc, elements):
        assert a.element_size == 1
        assert a.elements == e
        assert a.size == e

def test_batch_element_size_and_elements():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)

    elements: list[int] = [1, 1, 4, 5, 64]
    elements_sizes: list[int] = [1, 4, 8, 10, 3]
    alloc: LdsTuple = lds.alloc(element_size=elements_sizes, elements=elements)
    for a, es, e in zip(alloc, elements_sizes, elements):
        assert a.element_size == es
        assert a.elements == e
        assert a.size == e*es

def test_batch_element_size_and_elements_different_sized():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)

    elements: list[int] = [1, 1, 4, 5]
    elements_sizes: list[int] = [1, 4, 8, 10, 3]
    with pytest.raises(AssertionError):
        lds.alloc(element_size=elements_sizes, elements=elements)

def _alloc_with_padding_tuple(lds: LdsAllocator, num_allocs: int, element_size: int, elements: int, padding_size: int) -> tuple[list[Lds], list[Lds]]:
    contiguous_size: int = (element_size*elements+padding_size)*num_allocs
    addr_pin: int | None = lds.find_free_addr(size=contiguous_size)
    assert addr_pin != None, f"Failed to find contiguous memory range for {contiguous_size} bytes"

    _element_size: list[int] = [element_size if i % 2 == 0 else 1 for i in range(num_allocs*2)]
    _elements: list[int] = [elements if i % 2 == 0 else padding_size for i in range(num_allocs*2)]
    allocs_tuple: LdsTuple = lds.alloc(element_size=_element_size,elements=_elements, addr_pin=addr_pin)
    assert len(allocs_tuple) == num_allocs*2
    assert sum(a.size for a in allocs_tuple) == contiguous_size

    for i in range(1, len(allocs_tuple)): # contiguous
        assert allocs_tuple[i].start == allocs_tuple[i-1].end
        assert allocs_tuple[i-1].size == _element_size[i-1] * _elements[i-1]
        if (i-1) % 2 == 0:
            assert allocs_tuple[i-1].element_size == element_size
            assert allocs_tuple[i-1].elements == elements
        else:
            assert allocs_tuple[i-1].element_size == 1
            assert allocs_tuple[i-1].elements == padding_size

    # split by [allocations, pad]
    return ([alloc for i, alloc in enumerate(allocs_tuple) if i%2 == 0],[pad for i, pad in enumerate(allocs_tuple) if i%2 != 0])

def test_alloc_with_padding():
    ldsA: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    ldsRef: LdsAllocator = LdsAllocator(0xFFFF, banks=32)

    allocs_ref, pads_ref = _alloc_with_padding_tuple(lds=ldsRef, num_allocs=5, element_size=4, elements=64, padding_size=17)

    allocs_A: list[Lds] = ldsA.alloc_with_padding(num_allocs=5, element_size=4, elements=64, padding_size=17)

    assert len(allocs_A) == len(allocs_ref)
    assert len(allocs_A) == len(pads_ref)
    assert ldsA.num_used() == ldsRef.num_used() - 5*17
    assert sum(a.size for a in allocs_A) == sum(ref.size for ref in allocs_ref) == 5*(4*64)

    offset: int = 0
    i: int = 0
    for ref, ref_pad, a in zip(allocs_ref, pads_ref, allocs_A):
        assert a.start == offset
        assert a.start == ref.start
        assert a.end == ref.end
        assert a.end == ref_pad.start
        assert ref_pad.size == 17
        assert a.element_size == ref.element_size
        assert a.elements == ref.elements

        pad: Lds = ldsA._free_bubbles[i]
        assert pad.start == pads_ref[i].start
        assert ldsA.find_alloc_for_addr(pads_ref[i].start) == None

        assert pad.start == a.end
        if i < len(allocs_ref)-1:
            assert pad.size == 17

        a_loc: Lds | None = ldsA.find_alloc_for_addr(ref.start)
        assert a_loc != None
        assert a_loc.start == ref.start

        offset += (4*64+17)
        i += 1

def test_find_free_addr_start():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    assert lds.find_free_addr(64) == 0 and lds.find_free_addr(64) != None

def test_find_free_addr_size_exceeds_limit():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    assert lds.find_free_addr(0xFFFF) == 0 and lds.find_free_addr(0xFFFF) != None
    assert lds.find_alloc_for_addr(0xFFFF) == None
    assert lds.find_free_addr(0xFFFF+1) == None
    assert lds.find_alloc_for_addr(0xFFFF+1) == None

def test_find_free_addr_size_invalid():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    with pytest.raises(AssertionError):
        lds.find_free_addr(0)
    with pytest.raises(AssertionError):
        lds.find_free_addr(-123)
    with pytest.raises(AssertionError):
        lds.find_free_addr(-0)
    with pytest.raises(AssertionError):
        lds.find_free_addr(-0xFFFF)
    with pytest.raises(AssertionError):
        lds.find_free_addr(-(0xFFFF-1))

def test_find_free_addr_range():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    a0: Lds = lds.alloc(50)
    a1: Lds = lds.alloc(25) # 50
    a2: Lds = lds.alloc(50) # 75
    a1.free()
    assert a2.start == 75

    assert lds.find_free_addr(25) == 50
    assert lds.find_free_addr(50) == 75+50
    assert lds.find_free_addr(5, (50, 60)) == 50
    assert lds.find_free_addr(5, (55, 60)) == 55

    assert lds.find_free_addr(10, (70, 80)) == None # requested range overlaps fragment boundary

    with pytest.raises(AssertionError):
        lds.find_free_addr(10, (50, 55)) # range too small
    with pytest.raises(AssertionError):
        lds.find_free_addr(10, (-50, 55)) # range start negative
    with pytest.raises(AssertionError):
        lds.find_free_addr(10, (50, -1)) # range end negative
    with pytest.raises(AssertionError):
        lds.find_free_addr(10, (60, 50)) # range negative
    with pytest.raises(AssertionError):
        lds.find_free_addr(10, (0, 0)) # range end can't be 0

    a0.free()
    assert lds.find_free_addr(1, (0,1)) == 0

def test_find_free_addr_takes_free_gap():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    allocs: list[Lds] = lds.alloc_with_padding(num_allocs=8, element_size=8, elements=32, padding_size=13)
    assert lds.find_free_addr(14) == allocs[-1].end

    free_addr: int = 8*32
    for a in allocs:
        assert a.end == free_addr
        assert a.end == lds.find_free_addr(13)
        assert lds.find_free_addr(10) == free_addr
        pad: Lds = lds.alloc(13, addr_pin=free_addr)
        assert pad.start == free_addr
        free_addr += 8*32 + 13

def test_addr_pin_fragment_trim_front():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    assert len(lds._free_bubbles) == 1

    a0: Lds = lds.alloc(16, addr_pin=0xFFFF-16)
    assert a0.start == 0xFFFF-16
    assert a0.end == 0xFFFF

    assert len(lds._free_bubbles) == 1
    before:Lds = lds._free_bubbles[0]
    assert before.start == 0
    assert before.end == a0.start

    assert lds.find_alloc_for_addr(before.start) == None

def test_addr_pin_fragment_trim_back():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    assert len(lds._free_bubbles) == 1

    a0: Lds = lds.alloc(16, addr_pin=0)
    assert a0.start == 0
    assert a0.end == 16

    assert len(lds._free_bubbles) == 1
    after:Lds = lds._free_bubbles[0]
    assert after.start == 16
    assert after.end == 0xFFFF

    assert lds.find_alloc_for_addr(after.start) == None

def test_addr_pin_fragment_trim_front_and_back():
    lds: LdsAllocator = LdsAllocator(0xFFFF, banks=32)
    assert len(lds._free_bubbles) == 1

    a0: Lds = lds.alloc(16, addr_pin=8)
    assert a0.start == 8

    assert len(lds._free_bubbles) == 2
    before:Lds = lds._free_bubbles[0]
    assert before.start == 0
    assert before.end == 8
    assert lds.find_alloc_for_addr(before.start) == None
    after:Lds = lds._free_bubbles[1]
    assert after.start == 8+16
    assert after.start == a0.end
    assert after.end == 0xFFFF
    assert lds.find_alloc_for_addr(after.start) == None