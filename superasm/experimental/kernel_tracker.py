# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from __future__ import annotations # BuffeRef forward decl
import json
import os
import socket
import subprocess
import sys
from pathlib import Path
from typing import Final, Any, Sequence

from ..regs import RegArray, VReg, AccReg
from ..operands import Off
from ..debuginfo import DbgInfo, SUPERASM_MODULE_EXCLUSION, first_frame_not_in_prefix
from ..std.gpr_allocator import GprAllocator, Gpr
from ..std.lds_allocator import LdsAllocator, Lds
from ..std.cdna3.mubuf import BufSrd
from .shm_interface import (
    ShmWriter, KernelState, LdsAllocRecord, AccessEndpoint, AccessRecord,
    RegSpan, RegState, BufferState, Resource,
)
from .addressing.lds import LDSConfig
from .addressing.vmem import VMemConfig

ALLOCATION_TRACKER_VALIDATE_ACCESS: bool = os.getenv("SUPERASM_ALLOCATION_TRACKER_VALIDATE_ACCESS", str(__debug__)).lower() in ('true', '1', 't')

_DBG_EXCLUSION: tuple[str, ...] = SUPERASM_MODULE_EXCLUSION + (
    "superasm.std.lds_allocator",
    "superasm.std.gpr_allocator",
    "superasm.regs", # reg.free
    "superasm.experimental.kernel_tracker",
)

def _capture_dbginfo() -> DbgInfo:
    return DbgInfo.from_frame(first_frame_not_in_prefix(_DBG_EXCLUSION))

def _port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.2)
        return s.connect_ex((host, port)) == 0

def _to_lds_alloc_records(bubbles: list[Lds], default_name: str) -> list[LdsAllocRecord]:
    return [
        LdsAllocRecord(start=b.start, size=b.size, name=b._name or default_name)
        for b in bubbles
    ]

def _to_gpr_alloc_records[T: Gpr](bubbles: list[RegArray[T]], default_name: str) -> list[RegSpan]:
    return [
        RegSpan(start=b[0].index, end=b[-1].index, name=b._varname or default_name)
        for b in bubbles
    ]

def _to_addr_ranges(addr: list[int], element_size: int) -> list[tuple[int, int]]: # tuple [start + size (num bytes)]
    """Collapse accessed addresses into contiguous (start, size) ranges."""
    ranges: list[tuple[int, int]] = []
    for a in sorted(set(addr)):
        if ranges and a == ranges[-1][0] + ranges[-1][1]:  # extends the last element
            start, size = ranges[-1]
            ranges[-1] = (start, size + element_size)
        else:
            ranges.append((a, element_size))
    return ranges

def _lds_ep(addr: list[int], element_size: int, identifier: str = "") -> AccessEndpoint:
    return AccessEndpoint(Resource.Lds, identifier, element_size, _to_addr_ranges(addr, element_size))

def _buffer_ep(identifier: str, addr: list[int], element_size: int) -> AccessEndpoint:
    return AccessEndpoint(Resource.Buffer, identifier, element_size, _to_addr_ranges(addr, element_size))

def _reg_ep[T: Gpr](regs: Sequence[T] | T) -> AccessEndpoint:
    """ranges are register indices, not bytes."""
    if isinstance(regs, Sequence):
        first: T = regs[0]
        last: T = regs[-1]
        return AccessEndpoint(Resource.Reg, first.regname, 1, [(first.index, last.index-first.index+1)])
    else:
        return AccessEndpoint(Resource.Reg, regs.regname, 1, [(regs.index, 1)])

def _append_jsonl(path: Path, payload: dict[str, Any]) -> None:
    try:
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload) + "\n")
    except OSError as ex:
        print(f"Failed to append to '{path}': {ex}")

def _deep_diff(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    """Entries in `new` that differ from `old`. Fixed schema: keys never vanish."""
    out: dict[str, Any] = {}
    for k, nv in new.items():
        ov: Any = old.get(k)
        if isinstance(ov, dict) and isinstance(nv, dict):
            sub: dict[str, Any] = _deep_diff(ov, nv)
            if sub:
                out[k] = sub
        elif ov != nv or k not in old:
            out[k] = nv
    return out

type VADDR = list[tuple[int, int]] | list[int]
type VADDR_WV = list[VADDR]

def _split_vaddr(
    values: list[tuple[int, int]] | list[int], offen: bool, idxen: bool
) -> tuple[list[int], list[int]]:
    if values and isinstance(values[0], tuple) and offen and idxen:
        ranges: list[tuple[int, int]] = values # type: ignore[reportAssignmentType]
        return (
            [offset for offset, _ in ranges],
            [index for _, index in ranges],
        )
    if values and offen and not idxen and isinstance(values[0], int):
        return values, [] # type: ignore[reportReturnType]
    if values and not offen and idxen and isinstance(values[0], int):
        return [], values # type: ignore[reportReturnType]
    return [], []

class KernelTracker:
    def __init__(
        self,
        kernel_tag: str,
        lds_config: LDSConfig,
        vmem_config: VMemConfig,
        host: str = "127.0.0.1",
        port: int = 8080,
        publish_to_viewer: bool = True,
        jsonl_trace_path: str | Path | None = None,
        diff_trace: bool = True, # False = full trace
        clear_previous_dump: bool = True,
        max_accesses: int | None = None,
    ) -> None:
        self.kernel_tag: Final[str] = kernel_tag
        self.lds_config: Final[LDSConfig] = lds_config
        self.vmem_config: Final[VMemConfig] = vmem_config
        self.host: Final[str] = host
        self.port: Final[int] = port
        self.publish_to_viewer: Final[bool] = publish_to_viewer
        self.jsonl_trace_path: Final[Path | None] = Path(jsonl_trace_path) if jsonl_trace_path != None else None
        self.diff_trace: Final[bool] = diff_trace
        self.max_accesses: Final[int | None] = max_accesses

        self._lds_allocator: LdsAllocator | None = None
        self._state: KernelState = KernelState(kernel_tag=kernel_tag)
        self._prev_state: dict[str, Any] = {}

        self._shm_writer: ShmWriter | None = ShmWriter(self.kernel_tag) if self.publish_to_viewer else None

        # start server viewer early 
        if self.publish_to_viewer and not _port_open(self.host, self.port):
            subprocess.Popen(
                [sys.executable, "-m", "superasm.experimental.kernel_viewer_server",
                "--kernel-tag", self.kernel_tag, "--port", str(self.port)],
                start_new_session=True,  # detached: unaffected by the debugger pausing this process
            )

        if self.jsonl_trace_path:
            self.jsonl_trace_path.parent.mkdir(parents=True, exist_ok=True)
            if clear_previous_dump:
                self.jsonl_trace_path.unlink(missing_ok=True)

    def register_lds_allocator(self, allocator: LdsAllocator):
        assert self._lds_allocator == None
        self._lds_allocator = allocator
        self._state.lds.lds_size = allocator.size
        self._state.lds.banks = allocator.banks

        def publish_lds_allocations(free_bubbles: list[Lds], used_bubbles: list[Lds], max_allocated: int):
            self._state.lds.lds_size = allocator.size
            self._state.lds.max_allocated = max_allocated
            self._state.lds.banks = allocator.banks
            self._state.lds.used = _to_lds_alloc_records(used_bubbles, default_name="N/A")
            self._state.lds.free = _to_lds_alloc_records(free_bubbles, default_name="N/A")

            self._publish_state()

        allocator.set_on_alloc(publish_lds_allocations)
        allocator.set_on_free(publish_lds_allocations)

        publish_lds_allocations(allocator._free_bubbles, allocator._used_bubbles, allocator.max_allocated)

    def register_gpr_allocator[T: Gpr](self, allocator: GprAllocator[T]):
        def publish_gpr_allocation(free_bubbles: list[RegArray[T]], used_bubbles: list[RegArray[T]]):
            reg_type: str = allocator.type
            reg_state: RegState = self._state.regs.get(reg_type, RegState(reg_type=reg_type, max_regs=allocator.num_regs))
            assert reg_state.max_regs == allocator.num_regs
            reg_state.free = _to_gpr_alloc_records(free_bubbles, default_name="N/A")
            reg_state.used = _to_gpr_alloc_records(used_bubbles, default_name="N/A")
            self._state.regs[reg_type] = reg_state

            self._publish_state()

        allocator.set_on_alloc(publish_gpr_allocation)
        allocator.set_on_free(publish_gpr_allocation)

        publish_gpr_allocation(allocator._free_bubbles, allocator._used_bubbles)

    def declare_buffer(self, identifier: str, base_ptr: int, size: int, stride: int, element_size: int):
        """Declare (name) a buffer (memory range) to be referenced in other tracking operations/accesses"""
        assert identifier not in self._state.buffers, f"Buffer with identifier {identifier} already declared"
        self._state.buffers[identifier] = BufferState(identifier=identifier, start=base_ptr, size=size, element_size=element_size, stride=stride)

    def declare_mubuf(self, identifier: str, srsrc: BufSrd, element_size: int = 1):
        """Declare (name) a buffer (memory range) to be referenced in other tracking operations/accesses"""
        assert identifier not in self._state.buffers, f"Buffer with identifier {identifier} already declared"
        stride: int = srsrc.get_stride()
        size: int = int(srsrc.num_records) if stride <= 1 else int(srsrc.num_records) * stride
        self._state.buffers[identifier] = BufferState(identifier=identifier, start=srsrc.get_base(), size=size, element_size=element_size, stride=stride)

    def stop(self) -> None:
        if self._shm_writer != None:
            self._shm_writer.close(unlink=True)

    def _publish_state(self):
        dbg: DbgInfo = _capture_dbginfo()

        self._state.source_file = dbg.file
        self._state.source_line = dbg.line
        self._state.source_func = dbg.func

        if self.publish_to_viewer and self._shm_writer != None:
            self._shm_writer.publish_kernel_state(self._state)

        if self.jsonl_trace_path:
            cur_state: dict[str, Any] = self._state.to_dict(last_n=1)
            _append_jsonl(self.jsonl_trace_path, _deep_diff(self._prev_state, cur_state) if self.diff_trace else cur_state)
            self._prev_state = cur_state

        self._state.sequence += 1

    def _record_access(self, operation: str, src: AccessEndpoint, dst: AccessEndpoint) -> None:
        """Record one data movement so the viewer can highlight both endpoints."""
        self._state.accesses.append(AccessRecord(operation=operation, src=src, dst=dst))
        if self.max_accesses is not None and len(self._state.accesses) > self.max_accesses:
            self._state.accesses.pop(0)

    def _get_buffer_identifier(self, addr: int) -> str | None:
        for _, buffer in self._state.buffers.items():
            if buffer.start <= addr < (buffer.start+buffer.size):
                return buffer.identifier
        return None

    # MEM_addr = srsrc.Base + Soffset + IOffset(offset12) + Voffset(vaddr[0]) + srsrc.Stride * (Vindex(vaddr[1]) + TID)
    # LDS_addr = LDSbase (hw-alloc) + LDS_offset(M0[15:0]) + IOffset(offset12) + (TIDinWave * 4|16) [0..64] * element_size
    def buffer_load(self, operation: str, element_size: int, vdst: Sequence[VReg] | Sequence[AccReg] | VReg | AccReg | None, vaddr: VADDR_WV | Off, srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: list[int] | None = None, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        assert element_size % 4 == 0

        # determin number of waves based on inputs
        num_waves: int = len(vaddr) if isinstance(vaddr, list) else 0
        if num_waves < 1:
            num_waves = len(exec_mask) if isinstance(exec_mask, list) else 1
        if num_waves < 1:
            assert isinstance(m0, list)
            num_waves = len(m0) if m0 != None else 1 # m0 dictates number of waves if voffset, vindex, exec not specified

        assert (idxen == 0 and offen==0) == isinstance(vaddr, Off)

        base: int = srsrc.get_base()
        stride: int = srsrc.get_stride()
        add_tid: bool = srsrc.add_tid_enabled()

        wave_m0: list[int] | list[None] = m0 if m0 else [None] * num_waves # num_waves = 1
        wave_exec: list[int] = exec_mask if isinstance(exec_mask, list) else [exec_mask] * num_waves
        assert len(wave_m0) == num_waves
        assert len(wave_exec) == num_waves

        for wave in range(num_waves):
            voffset: list[int]
            vindex: list[int]
            voffset, vindex = _split_vaddr(vaddr[wave] if isinstance(vaddr, list) else [], offen=(offen==1), idxen=(idxen==1))

            vmem_addr: list[int] = self.vmem_config.buffer_load(soffset=soffset, ioffset=offset12, voffset=voffset, vindex=vindex, stride=stride, base=base, add_tid=add_tid, exec_mask=wave_exec[wave])
            buffer_identifier: str = self._get_buffer_identifier(vmem_addr[0]) or (f"buf_{identifier or vmem_addr[0]:#x}")
            if ALLOCATION_TRACKER_VALIDATE_ACCESS:
                dbg: DbgInfo = _capture_dbginfo()
                assert self._get_buffer_identifier(vmem_addr[0]) != None, f"{identifier} vmem address {vmem_addr[0]}|{vmem_addr[0]:#x} Out-of-Bounds! No matching buffer declaration found for {dbg.file}:{dbg.line}"
                assert self._get_buffer_identifier(vmem_addr[-1]) != None, f"{identifier} vmem address {vmem_addr[-1]}|{vmem_addr[-1]:#x} Out-of-Bounds! No matching buffer declaration found for {dbg.file}:{dbg.line}"

            src: AccessEndpoint = _buffer_ep(identifier=buffer_identifier, addr=vmem_addr, element_size=element_size)
            dst: AccessEndpoint
            if lds == 1:
                assert vdst == None
                wm0: int | None = wave_m0[wave]
                assert wm0 != None
                lds_addr: list[int] = self.lds_config.buffer_ds_addr(m0=wm0, ioffset=offset12, stride=element_size, exec_mask=wave_exec[wave])
                lds_alloc: Lds | None = self._lds_allocator.find_alloc_for_addr(lds_addr[0]) if self._lds_allocator != None else None

                if self._lds_allocator != None and ALLOCATION_TRACKER_VALIDATE_ACCESS:
                    dbg: DbgInfo = _capture_dbginfo()
                    assert lds_alloc != None, f"{identifier} LDS address {lds_addr[0]}|{lds_addr[0]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"
                    assert self._lds_allocator.find_alloc_for_addr(lds_addr[-1]) != None, f"{identifier} address {lds_addr[-1]}|{lds_addr[-1]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"

                lds_identifier: str = lds_alloc._name if lds_alloc and lds_alloc._name else (identifier or f"lds_{lds_addr[0]:#x}") 
                dst = _lds_ep(addr=lds_addr, element_size=element_size, identifier=lds_identifier)
            else:
                assert vdst != None
                dst = _reg_ep(vdst)

            self._record_access(operation=operation, src=src, dst=dst)

        # publish for all waves at once
        self._publish_state()

    def buffer_load_dword(self, vdst: VReg | AccReg | None, vaddr: VADDR | Off, srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dword", element_size=4, vdst=vdst, vaddr=[vaddr] if isinstance(vaddr, list) else vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=[m0], exec_mask=exec_mask, identifier=identifier)
    def buffer_load_dword_wv(self, vdst: VReg | AccReg | None, vaddr: VADDR_WV | Off,  srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: list[int] | None = None, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dword", element_size=4, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=m0, exec_mask=exec_mask, identifier=identifier)

    def buffer_load_dwordx2(self, vdst: Sequence[VReg] | Sequence[AccReg] | None, vaddr: VADDR | Off, srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, m0: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx2", element_size=8, vdst=vdst, vaddr=[vaddr] if isinstance(vaddr, list) else vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, m0=[m0], exec_mask=exec_mask, identifier=identifier)
    def buffer_load_dwordx2_wv(self, vdst: Sequence[VReg] | Sequence[AccReg] | None, vaddr: VADDR_WV | Off,  srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, m0: list[int] | None = None, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx2", element_size=8, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, m0=m0, exec_mask=exec_mask, identifier=identifier)

    def buffer_load_dwordx3(self, vdst: Sequence[VReg] | Sequence[AccReg]| None, vaddr: VADDR | Off, srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx3", element_size=12, vdst=vdst, vaddr=[vaddr] if isinstance(vaddr, list) else vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=[m0], exec_mask=exec_mask, identifier=identifier)
    def buffer_load_dwordx3_wv(self,vdst: Sequence[VReg] | Sequence[AccReg] | None, vaddr: VADDR_WV | Off,  srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: list[int] | None = None, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx3", element_size=12, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=m0, exec_mask=exec_mask, identifier=identifier)

    def buffer_load_dwordx4(self, vdst: Sequence[VReg] | Sequence[AccReg] | None, vaddr: VADDR | Off, srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx4", element_size=16, vdst=vdst, vaddr=[vaddr] if isinstance(vaddr, list) else vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=[m0], exec_mask=exec_mask, identifier=identifier)
    def buffer_load_dwordx4_wv(self, vdst: Sequence[VReg] | Sequence[AccReg] | None, vaddr: VADDR_WV | Off,  srsrc: BufSrd, soffset: int = 0, offset12: int = 0, offen: int = 0, idxen: int = 0, lds:int = 0, m0: list[int] | None = None, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.buffer_load(operation="buffer_load_dwordx4", element_size=16, vdst=vdst, vaddr=vaddr, srsrc=srsrc, soffset=soffset, offset12=offset12, offen=offen, idxen=idxen, lds=lds, m0=m0, exec_mask=exec_mask, identifier=identifier)

    # vaddr: VReg, vdata: VReg | AccReg, offset16: int | None = None, gds: int | None = None
    def ds_write(self, operation: str, element_size:int, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg] | VReg | AccReg, offset16: int = 0, exec_mask: list[int] = [0xFFFF_FFFF_FFFF_FFFF], identifier:str | None = None):
        assert len(vaddr) == len(exec_mask)
        src: AccessEndpoint = _reg_ep(vdata) # TODO (feat) validate register allocation for ALLOCATION_TRACKER_VALIDATE_ACCESS
        for a, e in zip(vaddr, exec_mask):
            lds_addr: list[int] = self.lds_config.ds_addr(offset=offset16, vaddr=a, exec_mask=e)
            lds_alloc: Lds | None = self._lds_allocator.find_alloc_for_addr(lds_addr[0]) if self._lds_allocator != None else None

            if self._lds_allocator != None and ALLOCATION_TRACKER_VALIDATE_ACCESS:
                dbg: DbgInfo = _capture_dbginfo()
                assert lds_alloc != None, f"{identifier} LDS address {lds_addr[0]}|{lds_addr[0]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"
                assert self._lds_allocator.find_alloc_for_addr(lds_addr[-1]) != None, f"{identifier} address {lds_addr[-1]}|{lds_addr[-1]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"

            lds_identifier: str = lds_alloc._name if lds_alloc and lds_alloc._name else (identifier or f"lds_{lds_addr[0]:#x}")
            dst: AccessEndpoint = _lds_ep(addr=lds_addr, element_size=element_size, identifier=lds_identifier)
            self._record_access(operation=operation, src=src, dst=dst)
        self._publish_state()

    def ds_write_b8(self, vaddr: list[int], vdata: VReg | AccReg, offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b8", element_size=1, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b8_wv(self, vaddr: list[list[int]], vdata: VReg | AccReg, offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b8", element_size=1, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_write_b16(self, vaddr: list[int], vdata: VReg | AccReg, offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b16", element_size=2, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b16_wv(self, vaddr: list[list[int]], vdata: VReg | AccReg, offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b16", element_size=2, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_write_b32(self, vaddr: list[int], vdata: VReg | AccReg, offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b32", element_size=4, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b32_wv(self, vaddr: list[list[int]], vdata: VReg | AccReg, offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b32", element_size=4, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_write_b64(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b64", element_size=8, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b64_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b64", element_size=8, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_write_b96(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b96", element_size=12, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b96_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b96", element_size=12, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_write_b128(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b128", element_size=16, vaddr=[vaddr], vdata=vdata, offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_write_b128_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_write(operation="ds_write_b128", element_size=16, vaddr=vaddr, vdata=vdata, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read(self, operation: str, element_size:int, vdst: Sequence[VReg] | Sequence[AccReg] | VReg | AccReg, vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] = [0xFFFF_FFFF_FFFF_FFFF], identifier:str | None = None):
        assert len(vaddr) == len(exec_mask)
        dst: AccessEndpoint = _reg_ep(vdst)
        for a, e in zip(vaddr, exec_mask):
            lds_addr: list[int] = self.lds_config.ds_addr(offset=offset16, vaddr=a, exec_mask=e)
            lds_alloc: Lds | None = self._lds_allocator.find_alloc_for_addr(lds_addr[0]) if self._lds_allocator != None else None

            if self._lds_allocator != None and ALLOCATION_TRACKER_VALIDATE_ACCESS:
                dbg: DbgInfo = _capture_dbginfo()
                assert lds_alloc != None, f"{identifier} LDS address {lds_addr[0]}|{lds_addr[0]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"
                assert self._lds_allocator.find_alloc_for_addr(lds_addr[-1]) != None, f"{identifier} address {lds_addr[-1]}|{lds_addr[-1]:#x} Out-of-Bounds! No matching LDS allocation found for {dbg.file}:{dbg.line}"

            lds_identifier: str = lds_alloc._name if lds_alloc and lds_alloc._name else (identifier or f"lds_{lds_addr[0]:#x}")
            src: AccessEndpoint = _lds_ep(addr=lds_addr, element_size=element_size, identifier=lds_identifier)
            self._record_access(operation=operation, src=src, dst=dst)
        self._publish_state()

    def ds_read_b8(self, vdst: VReg | AccReg, vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b8", element_size=1, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b8_wv(self, vdst: VReg | AccReg, vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b8", element_size=1, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read_b16(self, vdst: VReg | AccReg, vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b16", element_size=2, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b16_wv(self, vdst: VReg | AccReg, vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b16", element_size=2, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read_b32(self, vdst: VReg | AccReg, vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b32", element_size=4, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b32_wv(self, vdst: VReg | AccReg, vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b32", element_size=4, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read_b64(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b64", element_size=8, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b64_wv(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b64", element_size=8, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read_b96(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b96", element_size=12, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b96_wv(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b96", element_size=12, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def ds_read_b128(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[int], offset16: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b128", element_size=16, vdst=vdst, vaddr=[vaddr], offset16=offset16, exec_mask=[exec_mask], identifier=identifier)
    def ds_read_b128_wv(self, vdst: Sequence[VReg] | Sequence[AccReg], vaddr: list[list[int]], offset16: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier:str | None = None):
        self.ds_read(operation="ds_read_b128", element_size=16, vdst=vdst, vaddr=vaddr, offset16=offset16, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    # global_store_dwordx4                         vaddr,    vdata,       saddr       offset13s sc0 nt sc1
    """
    A 64-bit flat global address or a 32-bit offset depending on addressing mode:
    Address = vaddr + offset13s. vaddr is a 64-bit address. This mode is indicated by saddr set to off.
    Address = saddr + vaddr + offset13s. vaddr is a 32-bit offset. This mode is used when saddr is not off.
    Size: 1 or 2 dwords.

    Operands: v
    """
    def global_store(self, operation: str, element_size: int, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg] | VReg | AccReg, saddr: int | None = None, offset13s: int = 0, exec_mask: list[int] = [0xFFFF_FFFF_FFFF_FFFF], identifier: str | None = None):
        src: AccessEndpoint = _reg_ep(vdata)
        assert len(vaddr) == len(exec_mask)
        for a,e in zip(vaddr, exec_mask):
            vmem_addr: list[int] = self.vmem_config.global_store(vaddr=a, saddr=saddr or 0, offset13s=offset13s, exec=e)
            buffer_identifier: str = self._get_buffer_identifier(vmem_addr[0]) or (f"buf_{identifier or vmem_addr[0]:#x}")

            if ALLOCATION_TRACKER_VALIDATE_ACCESS:
                dbg: DbgInfo = _capture_dbginfo()
                assert self._get_buffer_identifier(vmem_addr[0]) != None, f"{identifier} vmem address {vmem_addr[0]}|{vmem_addr[0]:#x} Out-of-Bounds! No matching buffer declaration found for {dbg.file}:{dbg.line}"
                assert self._get_buffer_identifier(vmem_addr[-1]) != None, f"{identifier} vmem address {vmem_addr[-1]}|{vmem_addr[-1]:#x} Out-of-Bounds! No matching buffer declaration found for {dbg.file}:{dbg.line}"

            dst: AccessEndpoint = _buffer_ep(identifier=buffer_identifier, addr=vmem_addr, element_size=element_size)
            self._record_access(operation=operation, src=src, dst=dst)
        self._publish_state()

    def global_store_dword(self, vaddr: list[int], vdata: VReg | AccReg, saddr: int | None = None, offset13s: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dword", element_size=4, vaddr=[vaddr], vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=[exec_mask], identifier=identifier)
    def global_store_dword_wv(self, vaddr: list[list[int]], vdata: VReg | AccReg, saddr: int | None = None, offset13s: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dword", element_size=4, vaddr=vaddr, vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def global_store_dwordx2(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx2", element_size=8, vaddr=[vaddr], vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=[exec_mask], identifier=identifier)
    def global_store_dwordx2_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx2", element_size=8, vaddr=vaddr, vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def global_store_dwordx3(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx3", element_size=12, vaddr=[vaddr], vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=[exec_mask], identifier=identifier)
    def global_store_dwordx3_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx3", element_size=12, vaddr=vaddr, vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)

    def global_store_dwordx4(self, vaddr: list[int], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx4", element_size=16, vaddr=[vaddr], vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=[exec_mask], identifier=identifier)
    def global_store_dwordx4_wv(self, vaddr: list[list[int]], vdata: Sequence[VReg] | Sequence[AccReg], saddr: int | None = None, offset13s: int = 0, exec_mask: list[int] | int = 0xFFFF_FFFF_FFFF_FFFF, identifier: str | None = None):
        self.global_store(operation="global_store_dwordx4", element_size=16, vaddr=vaddr, vdata=vdata, saddr=saddr, offset13s=offset13s, exec_mask=exec_mask if isinstance(exec_mask, list) else [exec_mask]*len(vaddr), identifier=identifier)