# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from __future__ import annotations # need to foward declare Module to be referenced in Function
from typing import Any, Tuple
import sys
import ctypes
import warnings
import os
from ..amdhsa import KernelArgumentMetadataV3, KernelMetadataMapV3, ValueKindV3
from .hip_utils import hip_check, hip, hiprtc, Stream

# https://github.com/microsoft/hat/blob/faa1e5c6188eedadca9cd16c9911de509ad0b625/hatlib/pyhip/hiprtc.py#L154
# https://github.com/phr00t/flowpilot/blob/84f25d0626bfbada0706b46b4b7f68a605b9ff8c/tinygrad_repo/extra/hip_wrapper.py#L637
# https://github.com/HichamAgueny/FiniteVolumeGPU_HIP/blob/31bf80c6f0b47a8a459ced734403dcfb20c30a3d/GPUSimulators/LxF.py#L121

VALIDATE_KERNEL_ARGUMENTS: bool = os.getenv("SUPERASM_VALIDATE_KERNEL_ARGUMENTS", str(__debug__)).lower() in ('true', '1', 't')

class Program:
    @staticmethod
    def asm_flags(arch: str) -> list[bytes]:
        cflags: list[bytes] = [
            b"-ggdb3", # keep dbg info
            b"-x",
            b"assembler", # assembler-with-cpp
            b"-target",
            b"amdhsa-amd-amdgcn",
            f"--offload-arch={arch}".encode("utf-8"),
            b"-Wno-unused-command-line-argument"
        ]
        return cflags
    
    @staticmethod
    def hip_flags(arch: str) -> list[bytes]:
        cflags: list[bytes] = [
            b"-ggdb3", # keep dbg info
            b"-x",
            b"hip",
            b"-target",
            b"amdhsa-amd-amdgcn",
            f"--offload-arch={arch}".encode("utf-8")
        ]
        return cflags

    def __init__(self, name: str, source: bytes, cflags: list[bytes], headers: dict[bytes, bytes] = {}):
        self.name: str = name

        header_names: list[bytes] = [k for k in headers.keys()]
        header_srcs: list[bytes] = [v for v in headers.values()]
        num_headers: int = len(header_srcs)

        assert len(header_srcs) == len(header_names)

        self.prog: hiprtc._hiprtcProgram | None = hip_check(
            hiprtc.hiprtcCreateProgram(source, name.encode("utf-8"), num_headers, header_srcs, header_names)
        )

        (err, ) = hiprtc.hiprtcCompileProgram(self.prog, len(cflags), cflags)
        log_size:int = hip_check(hiprtc.hiprtcGetProgramLogSize(self.prog))
        log: bytearray = bytearray(log_size)
        hip_check(hiprtc.hiprtcGetProgramLog(self.prog, log))
        self.log: str = log.decode()

        if err != hiprtc.hiprtcResult.HIPRTC_SUCCESS:
            print(self.log, file=sys.stderr)
            raise RuntimeError(self.log)
        
        print(self.log)
        code_obj_size: int = hip_check(hiprtc.hiprtcGetCodeSize(self.prog))
        self.code_obj: bytearray = bytearray(code_obj_size)
        hip_check(hiprtc.hiprtcGetCode(self.prog, self.code_obj))
        print(f"{name} build successful: {code_obj_size} Bytes")
        
    def write_code_object(self, path: str, mode: str = "wb"):
        with open(path, mode) as file:
            file.write(self.code_obj)

    def __del__(self):
        if self.prog is not None:
            hip_check(hiprtc.hiprtcDestroyProgram(self.prog.createRef()))

def _is_device_handle(arg: Any) -> bool:
    """
    Duck-type whether `arg` represents a device-resident allocation that should
    be passed to the kernel as a 64-bit pointer.
    """
    # Standard interop protocols
    if hasattr(arg, "__cuda_array_interface__"):
        return True
    if hasattr(arg, "__hip_array_interface__"):
        return True

    # hip.hipDeviceptr_t and friends -- avoid importing hip just to isinstance.
    cls_name = type(arg).__name__
    if cls_name in ("hipDeviceptr_t", "Pointer", "DeviceArray", "NDBuffer"):
        return True

    # Common device-pointer attribute names across hip-python / cupy / torch.
    for attr in ("_ptr", "device_ptr", "data_ptr"):
        if hasattr(arg, attr):
            return True

    return False

_POINTER_SIZE: int = ctypes.sizeof(ctypes.c_char_p)

def _kernarg_sizeof(arg: Any) -> int:
    """
    Return the number of bytes `arg` will occupy in the HSA kernarg segment.
    """

    # Real ctypes objects
    try:
        return ctypes.sizeof(arg)
    except TypeError:
        pass

    # Bare Python int -> assume 64-bit device pointer
    if isinstance(arg, int):
        warnings.warn(
            f"kernarg_sizeof: bare int {arg!r} treated as 8-byte device pointer; "
            "wrap with ctypes.c_void_p(int(ptr)) to be explicit.",
            stacklevel=2
        )
        return _POINTER_SIZE

    # Device-resident -> always passed as a pointer.
    if _is_device_handle(arg):
        return _POINTER_SIZE

    # Python buffer protocol (numpy arrays, bytes, array.array, ...) -> value arrays
    try:
        with memoryview(arg) as mv:
            return mv.nbytes
    except TypeError:
        pass

    warnings.warn(
        f"kernarg_sizeof: don't know how to size object of type "
        f"{type(arg).__name__!r} (value={arg!r}). "
        "Wrap it in a ctypes type, or expose .nbytes / the buffer protocol."
    )
    return 0

class Function:
    def __init__(self, hip_func: hip.hipFunction_t, symbol: str, owner: Module, metadata: KernelMetadataMapV3 | None = None) -> None:
        self.hip_func: hip.hipFunction_t = hip_func
        self.symbol: str = symbol
        self.owner: Module = owner # Module
        self.metadata: KernelMetadataMapV3 | None = metadata

    def call(self, args: list | None, grid: Tuple[int, int, int], block: Tuple[int, int, int], sharedMemBytes: int = 0, stream: Stream | None = None):
        assert isinstance(grid, Tuple), f"grid {grid} is not a Tuple[int, int, int]"
        assert isinstance(block, Tuple), f"block {block} is not a Tuple[int, int, int]"
        assert args == None or isinstance(args, list), f"args {args} is not list | None"
        # check arguments of kernel launch (debug only)
        if self.metadata != None and VALIDATE_KERNEL_ARGUMENTS:
            total_pyarg_size: int = 0
            expected_karg_size: int = self.metadata['kernarg_segment_size']
            kargs: list[KernelArgumentMetadataV3] = self.metadata.get('args', [])
            py_args: list = args or []
            for i, pyarg in enumerate(py_args):
                assert i < len(kargs), f"Python call argument {i} has no kernarg counterpart! Number of args passed: {len(py_args)}/{len(kargs)}"
                pyarg_size: int = _kernarg_sizeof(pyarg)
                karg_name: str = kargs[i].get('name', "")
                total_pyarg_size += pyarg_size
                if not karg_name.endswith("_pad"):
                    karg_size: int = kargs[i]["size"]
                    value_kind: ValueKindV3 = kargs[i]["value_kind"]
                    offset: int = kargs[i]["offset"]
                    karg_is_ptr: bool = value_kind == ValueKindV3.GlobalBuffer or value_kind== ValueKindV3.DynamicSharedPointer
                    pyarg_is_ptr: bool = _is_device_handle(pyarg)
                    assert karg_is_ptr == pyarg_is_ptr, f"Kernel argument {self.symbol}({karg_name}) _is_device_handle does not match value_kind {i}: {type(pyarg).__name__} != {value_kind} [expected]"
                    if karg_is_ptr or pyarg_is_ptr:
                        assert offset % _POINTER_SIZE == 0, f"Kernel pointer argument {self.symbol}({karg_name}) offset not {_POINTER_SIZE}-byte aligned {i}: {offset}"
                    assert pyarg_size == karg_size, f"Kernel argument {self.symbol}({karg_name}) size mismatch for argument {i}: {pyarg_size} != {karg_size} [expected]"
            assert total_pyarg_size == self.metadata['kernarg_segment_size'], f"{self.symbol}(sizeof(args) {total_pyarg_size} != {expected_karg_size} [kernarg_segment_size] | Number of args passed: {len(py_args)}/{len(kargs)}"

        # launch kernel
        hip_check(
            hip.hipModuleLaunchKernel(
                self.hip_func,
                *grid,
                *block,
                sharedMemBytes=sharedMemBytes,
                stream=stream,
                kernelParams=None,
                extra=args)
                )

    def __call__(self, grid: Tuple[int, int, int], block: Tuple[int, int, int], *args, sharedMemBytes: int = 0, stream: Stream | None = None, **kwargs):
        unwrapped_args: list = [*args, *kwargs.values()]
        self.call(args=unwrapped_args, grid=grid, block=block, sharedMemBytes=sharedMemBytes, stream=stream)

class Module:
    def __init__(self, program: Program, metadata: dict[str, KernelMetadataMapV3] | None = None) -> None:
        self.name: str = program.name
        self.code_obj:bytearray = program.code_obj
        self.module: hip.hipModule_t | None = hip_check(hip.hipModuleLoadData(program.code_obj))
        self.functions: dict[str, Function] = dict()
        self.metadata: dict[str, KernelMetadataMapV3] = metadata or dict()

    def write_code_object(self, path: str, mode: str = "wb"):
        with open(path, mode) as file:
            file.write(self.code_obj)

    def function(self, symbol: str) -> Function:
        if self.module == None:
            raise ValueError(f"Invalid HIP module {self.name}")

        func: Function | None = self.functions.get(symbol)
        if func == None:
            func = Function(hip_check(
                hip.hipModuleGetFunction(self.module, symbol.encode("utf-8"))
            ), symbol=symbol, owner=self, metadata=self.metadata.get(symbol))
            self.functions[symbol] = func

        return func

    def __del__(self):
        if self.module != None:
            print(f"Module({self.name}) unloading {self.module}")
            self.functions.clear()
            hip_check(hip.hipModuleUnload(self.module))
            self.module = None