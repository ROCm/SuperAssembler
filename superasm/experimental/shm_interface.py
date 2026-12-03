# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import ctypes
from enum import Enum
import json
from dataclasses import asdict, dataclass, field
from multiprocessing import shared_memory
from typing import Any, Final, Self
import atexit

class ShmHeader(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("version", ctypes.c_uint32),
        ("payload_len", ctypes.c_uint32)
    ]

HEADER_SIZE: int = ctypes.sizeof(ShmHeader)
MAX_PAYLOAD: int = 1 * 1024 * 1024 # MB
SHM_SIZE: int = HEADER_SIZE + MAX_PAYLOAD

class Resource(str, Enum):
    """Source / Destination resource type of data movement"""
    Lds = "lds"
    Buffer = "buffer"
    Reg = "reg"

@dataclass(slots=True)
class AccessEndpoint:
    """One side of a data movement: Source or Destination.

    `ranges` are (start, size) pairs: bytes for Lds/Buffer, register indices
    for Reg. `identifier` is the buffer name/identifier or the register type ("v", "s",
    "acc", "ttmp"); Allocation name for LDS if present, otherwise unspecified.
    """

    resource: Resource
    identifier: str = ""
    element_size: int = 1
    ranges: list[tuple[int, int]] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            resource=Resource(d["resource"]),
            identifier=str(d["identifier"]),
            element_size=int(d["element_size"]),
            ranges=[(int(start), int(size)) for start, size in d["ranges"]],
        )


@dataclass(slots=True)
class AccessRecord:
    """One data movement: src -> dst, caused by `operation`."""

    operation: str  # instruction name, e.g. "buffer_load_dword"
    src: AccessEndpoint
    dst: AccessEndpoint

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            operation=str(d["operation"]),
            src=AccessEndpoint.from_dict(d["src"]),
            dst=AccessEndpoint.from_dict(d["dst"]),
        )

@dataclass(slots=True)
class LdsAllocRecord:
    start: int
    size: int
    name: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            start=int(d["start"]),
            size=int(d["size"]),
            name=str(d["name"]),
        )

@dataclass(slots=True)
class LdsState:
    lds_size: int = 0 # max lds size depending on arch
    max_allocated: int = 0 # max amount live in kernel runtime
    banks: int = 0 # num of banks
    used: list[LdsAllocRecord] = field(default_factory=list)
    free: list[LdsAllocRecord] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            lds_size=int(d["lds_size"]),
            max_allocated=int(d["max_allocated"]),
            banks=int(d["banks"]),
            used=[LdsAllocRecord.from_dict(x) for x in d.get("used", [])],
            free=[LdsAllocRecord.from_dict(x) for x in d.get("free", [])],
        )

@dataclass(slots=True)
class BufferState:
    identifier: str = ""
    start: int = 0 # virtual start, we don't know actual allocaiton at compiltime
    size: int = 0 # size in bytes
    element_size: int = 1 # size of an element in bytes
    stride: int = 0 # row size in bytes

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            identifier=str(d["identifier"]),
            start=int(d["start"]),
            size=int(d["size"]),
            element_size=int(d["element_size"]),
            stride=int(d["stride"]),
        )

@dataclass(slots=True)
class RegSpan:
    start: int = 0
    end: int = 0 # inclusive, same as RegArray
    name: str = ""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            name=str(d["name"]),
            start=int(d["start"]),
            end=int(d["end"])
        )

@dataclass(slots=True)
class RegState:
    reg_type: str = "" # s, v, acc, ttmp
    max_regs: int = 0# 102, 256, 256, 16
    used: list[RegSpan] = field(default_factory=list)
    free: list[RegSpan] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            reg_type=str(d["reg_type"]),
            max_regs=int(d["max_regs"]),
            used=[RegSpan.from_dict(x) for x in d.get("used", [])],
            free=[RegSpan.from_dict(x) for x in d.get("free", [])],
        )

@dataclass(slots=True)
class KernelState:
    sequence: int = 0
    kernel_tag: str = ""
    source_file: str = ""
    source_line: int = 0
    source_func: str = ""
    lds: LdsState = field(default_factory=LdsState)
    regs: dict[str, RegState] = field(default_factory=dict)
    buffers: dict[str, BufferState] = field(default_factory=dict)
    accesses: list[AccessRecord] = field(default_factory=list)

    def to_dict(self, last_n: int = -1) -> dict[str, Any]:
        last_n = last_n if last_n > 0 else len(self.accesses)
        return {
            "sequence": self.sequence,
            "kernel_tag": self.kernel_tag,
            "source_file": self.source_file,
            "source_line": self.source_line,
            "source_func": self.source_func,
            "lds": asdict(self.lds), #self.lds.to_dict()
            "regs": {k: asdict(v) for k, v in self.regs.items()},
            "buffers": {k: asdict(v) for k, v in self.buffers.items()},
            "accesses": [asdict(a) for a in self.accesses[-last_n:]],
        }
    
    def to_json(self, num_lds_accesses: int = -1) -> str:
        return json.dumps(self.to_dict(num_lds_accesses))

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        return cls(
            sequence=int(d["sequence"]),
            kernel_tag=str(d["kernel_tag"]),
            source_file=str(d["source_file"]),
            source_line=int(d["source_line"]),
            source_func=str(d["source_func"]),
            lds=LdsState.from_dict(d["lds"]),
            regs={k: RegState.from_dict(v) for k, v in d.get("regs", {}).items()},
            buffers={k: BufferState.from_dict(v) for k, v in d.get("buffers", {}).items()},
            accesses=[AccessRecord.from_dict(x) for x in d.get("accesses", [])]
        )

class ShmWriter:
    def __init__(self, interface_name: str) -> None:
        self.interface_name: Final[str] = interface_name
        self._opened: bool = False

        try:
            self.shm: shared_memory.SharedMemory = shared_memory.SharedMemory(
                name=interface_name, create=True, size=SHM_SIZE
            )
            self._opened = True
            atexit.register(self.close)
            print(f"Created shared-memory interface '{interface_name}' size: {SHM_SIZE}")
        except FileExistsError as e:
            print(f"Unlink '{interface_name}': {e}")
            shared_memory.SharedMemory(interface_name).unlink()
            raise e
        if self.shm.buf == None:
            raise RuntimeError(f"Invalid shared memory buffer for {interface_name}")

        # from_buffer() overlays the ctypes struct on top of that memory, no copy involved.
        self.header: ShmHeader = ShmHeader.from_buffer(self.shm.buf, 0)
        self.header.version = 0
        self.header.payload_len = 0

    def publish(self, payload: bytes) -> None:
        if len(payload) > MAX_PAYLOAD:
            raise ValueError(f"{self.interface_name} payload ({len(payload)}B) exceeds MAX_PAYLOAD ({MAX_PAYLOAD}B)")
        if self.shm.buf == None:
            raise RuntimeError(f"Invalid shared memory buffer for {self.interface_name}")
        # body first, header.version bumped last -> reader never observes a torn payload
        self.shm.buf[HEADER_SIZE:HEADER_SIZE + len(payload)] = payload
        self.header.payload_len = len(payload)
        self.header.version += 1

    def publish_kernel_state(self, kernel_state: KernelState):
        self.publish(payload=kernel_state.to_json().encode("utf-8"))

    def close(self, unlink: bool = True) -> None:
        print(f"Closing {self.interface_name} open:[{self._opened}]")
        if self._opened:
            self._opened = False
            del self.header # release the ctypes view before closing the underlying mmap
            self.shm.close()
            if unlink:
                self.shm.unlink()

class ShmReader:
    """Used by the standalone viewer process. Attaches to an existing segment by name."""

    def __init__(self, interface_name: str) -> None:
        self.interface_name: Final[str] = interface_name
        self._opened: bool = False
        self.shm: shared_memory.SharedMemory = shared_memory.SharedMemory(name=interface_name)
        self._opened = True
        atexit.register(self.close)
        print(f"Open LdsShmReader({interface_name})")
        if self.shm.buf == None:
            raise RuntimeError(f"Invalid shared memory buffer for {interface_name}")
        self.header: ShmHeader = ShmHeader.from_buffer(self.shm.buf, 0)
        self.prev_version: int = -1

    def read(self) -> tuple[int, bytes]:
        # snapshot header fields locally before reading the payload, in case the
        # writer bumps version again mid-read (rare, but cheap to guard against)
        version: int = self.header.version
        payload_len: int = self.header.payload_len
        if payload_len == 0:
            return version, bytes()

        if self.shm.buf == None:
            raise RuntimeError(f"Invalid shared memory buffer for {self.interface_name}")

        try:
            raw: bytes = bytes(self.shm.buf[HEADER_SIZE:HEADER_SIZE + payload_len])
            return version, raw
        except Exception as e:
            print(e)
        return version, bytes()

    def read_kernel_state(self) -> KernelState | None:
        version, data = self.read()
        if data and version != self.prev_version:
            self.prev_version = version
            return KernelState.from_dict(json.loads(data.decode("utf-8")))
        return None

    def close(self) -> None:
        print(f"Closing {self.interface_name} open:[{self._opened}]")
        if self._opened:
            self._opened = False
            del self.header
            self.shm.close() # reader does not unlink, writer owns and tracks
