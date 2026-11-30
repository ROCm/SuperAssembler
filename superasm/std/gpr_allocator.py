# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable, Generic, Sequence, SupportsIndex, Tuple, overload, Final
from ..regs import RegArray, TGPR, Gpr, SReg, VReg, AccReg, TtmpReg
from ..std.generic import align_up
from types import FrameType
import inspect
import re

class GprTuple(Generic[TGPR]):
    def __init__(self, data: list[RegArray[TGPR]]) -> None:
        super().__init__()
        self._data: Final[list[RegArray[TGPR]]] = data
    def __getitem__(self, index: SupportsIndex | slice):
        return self._data[index]
    def __len__(self) -> int:
        return len(self._data)
    def __iter__(self):
        return iter(self._data)

    def __enter__(self):
        return self
    def __exit__(self, type, value, traceback) -> bool:
        for x in self._data:
            assert x._deleter != None, "No deleter registered"
            x._deleter(x)

        return False

type OnAlloc[T: Gpr] = Callable[[list[RegArray[T]], list[RegArray[T]]], Any]
type OnFree[T: Gpr] = Callable[[list[RegArray[T]], list[RegArray[T]]], Any]

class GprAllocator(Generic[TGPR]): # TODO FW: Generic[T: Gpr] -> replace TGPR
    """Bubble GPR Allocator"""
    def __init__(self, regs: Sequence[TGPR]) -> None:
        super().__init__()
        self.type: Final[str] = regs[0].regname
        self.num_regs: Final[int] = len(regs)
        self._free_bubbles: list[RegArray[TGPR]] = [RegArray[TGPR](regs)] # RegArray now always detaches from regs reference
        self._used_bubbles: list[RegArray[TGPR]] = list()
        if __debug__: # for validation
            self._all: Final[list[TGPR]] = list[TGPR](regs)
        self._on_alloc: OnAlloc[TGPR] | None = None # (free, used)
        self._on_free: OnFree[TGPR] | None = None # (free, used)

    def set_on_alloc(self, on_alloc: OnAlloc[TGPR]):
        self._on_alloc = on_alloc

    def set_on_free(self, on_free: OnFree[TGPR]):
        self._on_free = on_free

    def num_free(self) -> int:
        return sum(len(x) for x in self._free_bubbles)
    def num_used(self) -> int:
        return sum(len(x) for x in self._used_bubbles)
    
    def __repr__(self) -> str:
        """Used for in-line annotation while debugging"""
        num_free: int = self.num_free()
        num_used: int = self.num_used()
        return f"Free {self.type}gprs: {num_free}/{num_free+num_used}"

    def print_free(self, reverse: bool = False) -> Tuple[int, int]:
        """Print listing of free register ranges/bubbles.

        Args:
            reverse: Print in reverse order. Defaults to False.

        Returns:
            Tuple containing count of free and used registers: (num_free, num_used)
        """
        num_free: int = self.num_free()
        num_used: int = self.num_used()
        print(f"Free {self.type}gprs: {num_free}/{num_free+num_used}")

        for fb in (reversed(self._free_bubbles) if reverse else self._free_bubbles):
            first = fb[0]
            last = fb[-1]
            if first!=last:
                print(f"{len(fb)}\t[{first}:{last}]")
            else:
                print(f"{len(fb)}\t{fb}")
        return (num_free, num_used)

    def print_used(self, reverse: bool = False) -> Tuple[int, int]:
        """Print listing of used register ranges/bubbles.

        Args:
            reverse: Print in reverse order. Defaults to False.

        Returns:
            Tuple containing count of free and used registers: (num_free, num_used)
        """
        num_free: int = self.num_free()
        num_used: int = self.num_used()
        print(f"Used {self.type}gprs: {num_used}/{num_free+num_used}:")

        for ub in (reversed(self._used_bubbles) if reverse else self._used_bubbles):
            first = ub[0]
            last = ub[-1]
            if first!=last:
                print(f"{len(ub)}\t[{first}:{last}]:\t{ub._varname or "N/A"}")
            else:
                print(f"{len(ub)}\t{ub}:\t\t{ub._varname or "N/A"}")
        return (num_free, num_used)

    @overload
    def alloc(self, *, name: str | None = None) -> TGPR: ...
    @overload
    def alloc(self, num: int, align: int = 1, array: bool = False, name: str | None = None) -> RegArray[TGPR]: ...
    @overload # TODO FW: add align: Sequence[int] so every allocation can have different alignment
    def alloc(self, num: Sequence[int], align: int = 1, array: bool = False, name: str | None = None) -> GprTuple[TGPR]: ...

    def _sort_and_merge(self):
        if __debug__:
            assert self.num_regs == len(self._all) == self.num_free() + self.num_used(), "Allocation lost, not tracked anymore"

        self._free_bubbles.sort(key=lambda x: x[0].index) # sort by start index

        start: int = 0
        def reduce() -> bool:
            nonlocal start
            lenb: int = len(self._free_bubbles)
            if lenb < 2: # nothing to merge
                return False
            
            for i in range(start, lenb-1):
                lhs: RegArray[TGPR] = self._free_bubbles[i]
                rhs: RegArray[TGPR] = self._free_bubbles[i+1]
                li: int = lhs[-1].index
                ri: int = rhs[0].index
                if li+1 == ri:
                    self._free_bubbles.insert(i+1, RegArray[TGPR]([*lhs.regs, *rhs.regs], deleter=self.free))
                    self._free_bubbles.remove(lhs)
                    self._free_bubbles.remove(rhs)
                    start = i
                    return True
            return False

        while reduce():
            pass

        self._free_bubbles.sort(key=len) # sort by size

    def alloc(self, num: int | Sequence[int] = 1, align: int = 1, array: bool = False, name: str | None = None) -> TGPR | RegArray[TGPR] | GprTuple[TGPR]:
        """Allocate GPRs

        Args:
            num: number of regs to allocate. Defaults to 1.
            align: required index alignment of register. Defaults to 1.
            array: return RegArray if num == 1 else TGPR. Defaults to False.
            name: variable name for reports and tracking

        Returns:
            TGPR if num == and not array
            RegArray[TGPR] if num > 1
            GprTuple if num is Sequence[int]
        """
        if isinstance(num, Sequence):
            if len(num) > 0:
                return GprTuple[TGPR](list(self.alloc(n, align=align, array=True, name=name) for n in num)) # we force array=True to have uniform return type
            else:
                assert False, f"Invalid allocation request length {num}"

        if num < 1:
            assert False, f"Invalid allocation request length {num}"

        if name == None and __debug__:
            # NOTE FW: this is quite hacky, but nice black magic to extract the variable names automatically
            frame: FrameType | None = inspect.currentframe() # TODO FW sys._getframe(0)
            if frame != None and frame.f_back != None:
                code_context: list[str] | None = inspect.getframeinfo(frame.f_back).code_context
                if code_context != None and len(code_context) > 0:
                    line: str = code_context[0]
                    # Try to extract the variable name before '='
                    match = re.match(r'^\s*([A-Za-z_]\w*)\s*(?::[^=]+)?=\s*.*\.alloc\s*\(', line)
                    name = match.group(1) if match else None

        # assume bubbles are sorted by size
        for fb in self._free_bubbles:
            lenfb: int = len(fb)
            fb_start: int = fb[0].index
            if num < lenfb:
                fb_end: int = fb[-1].index + 1
                aligned_start: int = align_up(fb_start, align=align)
                if aligned_start + num > fb_end:
                    # aligned block does not fit, try next
                    continue

                align_diff: int = aligned_start - fb_start
                delimiter: int = num+align_diff
                take: RegArray[TGPR] = RegArray[TGPR](fb[align_diff:delimiter], deleter=self.free, varname=name)
                back: RegArray[TGPR] = RegArray[TGPR](fb[delimiter:]) # back portion

                if align_diff > 0: # residual / front portion
                    front: RegArray[TGPR] = RegArray[TGPR](fb[:align_diff])
                    self._free_bubbles.append(front)

                self._free_bubbles.remove(fb)
                if len(back) > 0:
                    self._free_bubbles.append(back)
                self._used_bubbles.append(take)

                self._sort_and_merge()

                if num == 1 and not array:
                    take[0]._deleter = self.free
                    take[0]._varname = name
                    if self._on_alloc:
                        self._on_alloc(self._free_bubbles, self._used_bubbles)
                    return take[0]
                else:
                    if self._on_alloc:
                        self._on_alloc(self._free_bubbles, self._used_bubbles)
                    return take

            if num == lenfb and (fb_start % align) == 0: # perfect fit
                self._used_bubbles.append(fb)
                self._free_bubbles.remove(fb)
                # no need to sort
                fb._deleter = self.free
                fb._varname = name

                if self._on_alloc:
                    self._on_alloc(self._free_bubbles, self._used_bubbles)

                if num == 1 and not array:
                    fb[0]._deleter = self.free
                    fb[0]._varname = name
                    return fb[0]
                else:
                    return fb

        # Failure case, report and assert:
        self.print_used()
        num_free, num_used = self.print_free()
        assert False, f"Failed to allocate {num} {self.type}gprs, only {num_free} out of {num_free+num_used} left! ({ "Fragmented" if num_free >= num else "Insufficient"})"

    def free(self, gpr: TGPR | RegArray[TGPR]):
        """Return a single GPR or RegArray of GPRs to the allocator and merge with other bubbles.
        NOTE: gpr argument will be poisoned and should not be accessed after calling free().

        Args:
            gpr: Allocation to be freed.
        """
        def remove_used(gpr: TGPR | RegArray[TGPR]) -> bool:
            if isinstance(gpr, Gpr):
                for bubble in self._used_bubbles:
                    for reg in bubble:
                        if reg.index == gpr.index:
                            assert len(bubble) == 1 and reg is gpr
                            self._used_bubbles.remove(bubble)
                            return True
            else:
                for bubble in self._used_bubbles:
                    first: TGPR = bubble[0]
                    last: TGPR = bubble[-1]
                    if first.index == gpr[0].index and last.index == gpr[-1].index:
                        assert bubble is gpr
                        self._used_bubbles.remove(bubble)
                        return True
            return False

        if isinstance(gpr, Gpr):
            assert gpr._deleter == self.free, f"{gpr} not allocated by this instance, different deleter"
            removed: bool = remove_used(gpr)
            assert removed, f"{gpr} not allocated by this instance"
            self._free_bubbles.append(RegArray[TGPR]([gpr])) # NOTE FW: RegArray __init__ detaches / clones index, but not _deleter and _varname
            # invalidate input reference
            gpr.index = -1 # type: ignore
            gpr._deleter = None
            gpr._varname = None
        elif isinstance(gpr, RegArray):
            assert gpr._deleter == self.free, f"{gpr} not allocated by this instance, different deleter"
            removed: bool = remove_used(gpr)
            assert removed, f"{gpr} not allocated by this instance"
            self._free_bubbles.append(RegArray[TGPR](gpr.regs)) # NOTE FW: RegArray __init__ detaches / clones index, but not _deleter and _varname
            for reg in gpr: # invalidate input reference
                reg.index = -1 # type: ignore
            gpr._deleter = None
            gpr._varname = None
        else:
            assert False, f"Invalid type of allocation {gpr}"

        self._sort_and_merge()
        if self._on_free:
            self._on_free(self._free_bubbles, self._used_bubbles)

type SGprAllocator = GprAllocator[SReg]
type VGprAllocator = GprAllocator[VReg]
type AccGprAllocator = GprAllocator[AccReg]
type TtmpGprAllocator = GprAllocator[TtmpReg]

def sgpr_alloc(num_regs: int = 102) -> SGprAllocator:
    return GprAllocator[SReg]([SReg(i) for i in range(num_regs)])

def vgpr_alloc(num_regs: int = 256) -> VGprAllocator:
    return GprAllocator[VReg]([VReg(i) for i in range(num_regs)])

def accgpr_alloc(num_regs: int = 256) -> AccGprAllocator:
    return GprAllocator[AccReg]([AccReg(i) for i in range(num_regs)])

def ttmpgpr_alloc(num_regs: int = 16) -> TtmpGprAllocator:
    return GprAllocator[TtmpReg]([TtmpReg(i) for i in range(num_regs)])