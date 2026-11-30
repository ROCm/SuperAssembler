# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Tuple
from ..kernel import BuildFunc, KernelFile
from .program import Module, Program, Function, Stream
from .hip_utils import get_arch
from io import StringIO, TextIOBase

def compile(file: KernelFile, kernel_name: str | None = None, arch: str | None = None, optional_output: TextIOBase | None = None) -> Program:
    output: TextIOBase = optional_output or StringIO()

    start:int = output.tell()
    file.serialize(output)
    output.flush()
    stop: int = output.tell()
    length: int = stop-start
    output.seek(start)
    asm_src: str = output.read(length)
    output.seek(stop)

    if optional_output == None: # StringIO() case, otherwise optional_output is responsible for closing
        output.close()

    symbol: str = kernel_name or next(iter(file.kernels.keys()))
    cflags = Program.asm_flags(arch=arch or (get_arch() or "gfx950"))
    return Program(name=symbol, source=asm_src.encode(), cflags=cflags)

def build_kernel_file(file: KernelFile, kernel_name: str| None = None, arch: str | None = None, load_functions: bool = True, optional_output: TextIOBase | None = None) -> Module:
    prog: Program = compile(file=file, kernel_name=kernel_name, arch=arch, optional_output=optional_output)
    module: Module = Module(program=prog, metadata={k: v.metadata for k, v in file.kernels.items()})
    if load_functions:
        for name in file.kernels.keys():
            module.function(symbol=name)
    return module

def build_kernel_func[**P](builder: BuildFunc[P], func_name: str | None = None, arch: str | None = None, optional_output: TextIOBase | None = None, *args: P.args, **kwargs: P.kwargs) -> tuple[Module, Function]:
    knlfile: KernelFile = builder(None, func_name, *args, **kwargs)
    symbol: str = func_name or next(iter(knlfile.kernels.keys()))
    module: Module = build_kernel_file(file=knlfile, kernel_name=symbol, arch=arch, load_functions=True, optional_output=optional_output)
    return module, module.function(symbol=symbol)

def build_kernel_str(rtc_name: str, asm_src: str, arch: str | None = None) -> Module:
    cflags = Program.asm_flags(arch=arch or (get_arch() or "gfx950"))
    prog: Program = Program(name=rtc_name, source=asm_src.encode(), cflags=cflags)
    return Module(program=prog)

def launch_func(kernel: BuildFunc, grid: Tuple[int, int, int], block: Tuple[int, int, int], *args, sharedMemBytes: int = 0, stream: Stream | None = None, **kwargs):
    """Build and run the kernel inline"""
    module, func = build_kernel_func(builder=kernel, func_name=None, arch=get_arch())
    func.call(args=[*args, *kwargs.values()], grid=grid, block=block, sharedMemBytes=sharedMemBytes, stream=stream)