# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable, Final, Self, Sequence, SupportsIndex, overload

class Lds:
    def __init__(self, start: int, element_size: int, elements: int, deleter: Callable[[Self], Any], name: str | None) -> None:
        self.start: int = start
        self.size: int = element_size * elements
        self.end: int = start + self.size
        """start + size, non-inclusive end"""
        self.element_size: int = element_size
        self.elements: int = elements
        """byte stride"""
        assert element_size > 0 and elements > 0, "element_size and elements must be >= 1"
        self._deleter: Callable[[Self], Any] | None = deleter
        self._name: str | None = name

    def _valid(self) -> bool:
        return self._deleter != None and self.end > self.start and self.start >= 0 and self.size == self.end-self.start and self.element_size > 0 and self.elements > 0

    def __getitem__(self, idx: int) -> int:
        assert self._valid(), f"Invalid LDS allocation, possible double-free of LDS fragment {self._name or "N/A"} {hex(self.start)}"
        sub_start: int = self.start + idx*self.element_size
        assert sub_start+self.element_size <= self.end, f"Index {idx} out of range of LDS allocation: {sub_start} + {self.element_size}(stride) > {self.end} (end)"
        return sub_start
    def __len__(self) -> int:
        return self.size

    def free(self) -> None:
        assert self._deleter != None
        assert self._valid(), f"Invalid LDS allocation, possible double-free of LDS fragment {self._name or "N/A"} {hex(self.start)}"
        self._deleter(self)
        self._deleter = None # avoid double-free

    def __enter__(self):
        return self
    def __exit__(self, type, value, traceback) -> bool:
        self.free()
        return False
    
    def __repr__(self) -> str:
        """Used for in-line annotation while debugging"""
        return f"{hex(self.start)}:\t{self.size}Byte {self._name or "N/A"}"

class LdsTuple:
    def __init__(self, data: list[Lds]) -> None:
        super().__init__()
        self._data: Final[list[Lds]] = data
    @overload
    def __getitem__(self, idx: SupportsIndex) -> Lds: ...
    @overload
    def __getitem__(self, idx: slice) -> Sequence[Lds]: ...
    def __getitem__(self, idx: SupportsIndex | slice) -> Lds | Sequence[Lds]:
        return self._data[idx]
    def __len__(self) -> int:
        return len(self._data)
    def __iter__(self):
        return iter(self._data)

    def __enter__(self):
        return self
    def __exit__(self, type, value, traceback) -> bool:
        for x in self._data:
            x.free()
        return False

type OnAlloc = Callable[[list[Lds], list[Lds], int], Any] # on_alloc(free_bubbles, used_bubbles, max_allocated)
type OnFree = Callable[[list[Lds], list[Lds], int], Any] # on_free(free_bubbles, used_bubbles, max_allocated)

class LdsAllocator:
    def __init__(self, size: int, banks: int) -> None:
        self.size: Final[int] = size
        self.banks: Final[int] = banks
        self.max_allocated: int = 0
        self._free_bubbles: list[Lds] = [Lds(start=0, element_size=1, elements=size, deleter=self.free, name=None)]
        self._used_bubbles: list[Lds] = list()
        self._on_alloc: OnAlloc | None = None
        self._on_free: OnFree | None = None

    def set_on_alloc(self, callback: OnAlloc):
        self._on_alloc = callback

    def set_on_free(self, callback: OnFree):
        self._on_free = callback

    def num_free(self) -> int:
        return sum(len(x) for x in self._free_bubbles)
    def num_used(self) -> int:
        return sum(len(x) for x in self._used_bubbles)
    
    def print_used(self, reverse: bool = False) -> int:
        num_used: int = self.num_used()
        print(f"LDS: {num_used}/{self.size} used:")

        for frag in (reversed(self._used_bubbles) if reverse else self._used_bubbles):
            print(f"{frag.size}\t{hex(frag.start)}-{hex(frag.end)}\t{frag._name or "N/A"}")

        return num_used

    def print_free(self, reverse: bool = False) -> int:
        num_free: int = self.num_used()
        print(f"LDS: {num_free}/{self.size} free:")

        for frag in (reversed(self._free_bubbles) if reverse else self._free_bubbles):
            print(f"{frag.size}\t{hex(frag.start)}-{hex(frag.end)}\t{frag._name or "N/A"}")

        return num_free

    def __repr__(self) -> str:
        """Used for in-line annotation while debugging"""
        num_free: int = self.num_free()
        return f"Free LDS: {num_free}/{self.size}"

    def find_free_addr(self, size: int, addr_range: tuple[int, int] | None = None) -> int | None:
        """Return the first address that can hold a contiguous allocation of *size* bytes.

        Args:
            size: Size of the allocation
            addr_range: optional tuple [start, end] address range in which the allocation should be placed

        Returns:
            First address that can hold a contiguous allocation of *size* bytes (addr_range[0] if provided) or None if no large enough bubble is available.
        """

        assert size > 0, f"Invalid size {size} <= 0!"

        if addr_range:
            assert addr_range[1] > 0, "addr_range end must be greater 0"
            assert addr_range[0] >=0, "addr_range start must be greater -1"
            assert (addr_range[1]-addr_range[0]) >= size, "Invalid target address range (range < size)"

        for frag in self._free_bubbles:
            if frag.size >= size:
                if addr_range != None:
                    adjusted_start: int = max(frag.start, addr_range[0]) # make sure returned start is in the range
                    adjusted_end: int = min(frag.end, addr_range[1])
                    if adjusted_start+size <= adjusted_end:
                        return adjusted_start
                else:
                    return frag.start

        return None
    
    def find_alloc_for_addr(self, addr: int) -> Lds | None:
        """Find used allocation that contains address

        Args:
            addr: Address to search for

        Returns:
            Allocated LDS fragment containing the address or None if not found
        """
        for frag in self._used_bubbles:
            if addr >= frag.start and addr < frag.end:
                return frag
        return None

    @overload
    def alloc(self, element_size: int, elements: int = 1, name: str | None = None, addr_pin: int | None = None) -> Lds: ...
    @overload
    def alloc(self, element_size: int, elements: Sequence[int], name: str | None = None, addr_pin: int| None = None) -> LdsTuple: ...
    @overload
    def alloc(self, element_size: Sequence[int], elements: int = 1, name: str | None = None, addr_pin: int| None = None) -> LdsTuple: ...
    @overload
    def alloc(self, element_size: Sequence[int], elements: Sequence[int], name: str | None = None, addr_pin: int| None = None) -> LdsTuple: ...

    def alloc(self, element_size: int | Sequence[int], elements: int | Sequence[int] = 1, name: str | None = None, addr_pin: int | None = None) -> Lds | LdsTuple:
        """Allocate element_size * elements bytes.

        Args:
            element_size: size per element in the requested LDS allocation (stride)
            elements: number of elements. Defaults to 1.
            name: name of the allocation. Defaults to None.
            addr_pin: request allocation to be placed exactly at pinned address

        Returns:
            Lds allocation with stride
        """

        if isinstance(element_size, Sequence) or isinstance(elements, Sequence):
            num_allocs: int = len(element_size) if isinstance(element_size, Sequence) else len(elements) if isinstance(elements, Sequence) else -1
            assert num_allocs > 0, "Invalid amount of element_size or elements"
            if isinstance(element_size, Sequence) and isinstance(elements, Sequence):
                assert len(element_size) == len(elements) == num_allocs

            _element_sizes: Sequence[int] = element_size if isinstance(element_size, Sequence) else [element_size] * num_allocs
            _elements: Sequence[int] = elements if isinstance(elements, Sequence) else [elements] * num_allocs
            cur_pin: int = addr_pin if addr_pin != None else -1
            pins: list[int] = [cur_pin] + [cur_pin := cur_pin + _element_sizes[i]*_elements[i] for i in range(num_allocs-1)]
            assert len(pins) == num_allocs
            sub_allocs: list[Lds] = [self.alloc(element_size=_element_sizes[i], elements=_elements[i], name=name, addr_pin=pins[i] if addr_pin != None else None) for i in range(num_allocs)]
            return LdsTuple(sub_allocs)

        assert element_size > 0, f"Invalid element_size {element_size} < 1"
        assert elements > 0, f"Invalid elements {elements} < 1"

        req_size: int = element_size * elements
        pin_end: int = addr_pin + req_size if addr_pin!=None else -1
        def perfect_pin(f: Lds) -> bool:
            return (addr_pin == None) or (f.start == addr_pin and f.end == pin_end)
        
        if addr_pin != None:
            assert addr_pin > -1, f"Negative address pin {addr_pin}"
            assert pin_end > addr_pin, f"Invalid address pin range: end {pin_end} <= start {addr_pin}"
            assert (pin_end - addr_pin) == req_size, f"Requested address pin [{addr_pin}-{pin_end}] does not cover req_size: {req_size}"

        #print(f"alloc: {name or "N/A"} req_size {req_size} = element_size {element_size} * elements {elements} at addr_pin {addr_pin}")

        for frag in self._free_bubbles:
            if frag.size == req_size and perfect_pin(frag): # perfect fit, no sort needed
                self._used_bubbles.append(frag)
                self._free_bubbles.remove(frag)
                frag.element_size = element_size
                frag.elements = elements
                frag._name = name
                frag._deleter = self.free
                assert frag._valid(), "Returned fragment not valid"
                self.max_allocated = max(self.max_allocated, frag.end)
                if self._on_alloc: # report allocation
                    self._on_alloc(self._free_bubbles, self._used_bubbles, self.max_allocated)
                return frag
            if frag.size > req_size:
                take: Lds
                if addr_pin != None: # user requested specific address
                    if addr_pin >= frag.start and pin_end <= frag.end:
                        take = Lds(start=addr_pin, element_size=element_size, elements=elements, deleter=self.free, name=name)
                        # return left & right trim if addr_pin range is a subset of the current fragment/bubble
                        if addr_pin > frag.start: # bubble[start, addr_pin[
                            self._free_bubbles.append(Lds(start=frag.start, element_size=1, elements=(addr_pin-frag.start), deleter=self.free, name=None))
                        if pin_end < frag.end: # bubble[pin_end, frag.end[
                            self._free_bubbles.append(Lds(start=pin_end, element_size=1, elements=(frag.end-pin_end), deleter=self.free, name=None))
                        self._free_bubbles.remove(frag)
                    else:
                        continue
                else: # shrink existing bubble
                    take = Lds(start=frag.start, element_size=element_size, elements=elements, deleter=self.free, name=name)
                    frag.size -= req_size
                    frag.start = take.end
                    frag.end = frag.start + frag.size
                    frag.element_size = 1
                    frag.elements = frag.size
                    assert frag._valid(), "Remaining fragment not valid"
                # only need to sort by size:
                self._free_bubbles.sort(key=lambda x: x.size)
                assert take._valid(), "Returned fragment not valid"
                self._used_bubbles.append(take)
                assert self.size == sum(len(x) for x in self._free_bubbles) + sum(len(x) for x in self._used_bubbles), "Inconsistent total size"
                self.max_allocated = max(self.max_allocated, take.end)
                if self._on_alloc: # report allocation
                    self._on_alloc(self._free_bubbles, self._used_bubbles, self.max_allocated)
                return take

        self.print_used()
        num_free: int = self.print_free()
        assert False, f"Failed to allocate LDS fragment of size {req_size} with element_size {element_size} out of {self.size} (free:{num_free})"

    def alloc_with_padding(self, num_allocs: int, element_size: int, elements: int, padding_size: int, name: str | None = None) -> list[Lds]:
        """Allocate num_allocs segments with elements of element_size, where each allocation is directly followed by padding_size bytes padding (contiguous allocation).
        Inserted paddings are directly freed once num_allocs segments are allocated and padding gaps are ensured.
        This is useful for cases where the padding for bank-conflict avoidance can be reused for other small allocations to further compact LDS usage.
        Enforces that all allocations and paddings form contiguous block of memory (no fragmentation into smaller pre-existing free bubbles)

        Args:
            num_allocs: Number of allocations (and paddings)
            element_size: Number of Bytes per element
            elements: Number of elements per allocation
            padding_size: Size of padding in bytes per allocation
            name: Base name to use for each suballocation: f"{name}_{i}" and f"{name}_{i}_pad"

        Returns:
            list of allocations separated by padding_size
        """

        contiguous_size: int = (element_size*elements+padding_size)*num_allocs
        addr_pin: int | None = self.find_free_addr(size=contiguous_size)
        assert addr_pin != None, f"Failed to find contiguous memory range for {contiguous_size} bytes"

        allocs: list[Lds] = list()
        pads: list[Lds] = list()

        for i in range(num_allocs):
            allocs.append(self.alloc(element_size=element_size, elements=elements, name=f"{name}_{i}" if name else None))
            pads.append(self.alloc(element_size=1, elements=padding_size, name=f"{name}_{i}_pad" if name else None))
            assert allocs[i].end == pads[i].start, f"Gap between allocation and padding for {i}"

        for i in range(1, num_allocs):
            assert allocs[i].start == pads[i-1].end, f"Gap between elements for {i}"

        for pad in pads:
            self.free(pad)

        return allocs

    def free(self, fragment: Lds) -> None:
        assert fragment._deleter == self.free and fragment in self._used_bubbles, f"Fragment {fragment} not owned by this allocator {self}"
        self._used_bubbles.remove(fragment)
        # Detach and return to free list
        self._free_bubbles.append(Lds(start=fragment.start, element_size=fragment.element_size, elements=fragment.elements, deleter=self.free, name=None))
        # Poison fragment to detect use-after-free
        fragment.start = -1
        fragment.end = -1
        fragment.size = -1
        fragment.element_size = -1
        fragment.elements = -1
        assert not fragment._valid()

        # sort_and_merge
        assert self.size == sum(len(x) for x in self._free_bubbles) + sum(len(x) for x in self._used_bubbles)

        self._free_bubbles.sort(key=lambda x: x.start) # sort by start index

        start: int = 0
        def reduce() -> bool:
            nonlocal start
            lenb: int = len(self._free_bubbles)
            if lenb < 2: # nothing to merge
                return False
            
            for i in range(start, lenb-1):
                lhs: Lds = self._free_bubbles[i]
                rhs: Lds = self._free_bubbles[i+1]
                if lhs.end == rhs.start:
                    self._free_bubbles.insert(i+1, Lds(start=lhs.start, element_size=1, elements=rhs.end-lhs.start, deleter=self.free, name=None))
                    self._free_bubbles.remove(lhs)
                    self._free_bubbles.remove(rhs)
                    start = i
                    return True
            return False

        while reduce():
            pass

        self._free_bubbles.sort(key=lambda x: x.size) # sort by size
        # report de-allocation
        if self._on_free:
            self._on_free(self._free_bubbles, self._used_bubbles, self.max_allocated)