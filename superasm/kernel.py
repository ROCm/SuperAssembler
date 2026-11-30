# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from io import StringIO, TextIOBase
from typing import Callable, TypeVar, ParamSpec, Concatenate

from .analysis.gfx9_func_finalize import _gfx9_finalize_func
from .encoding.generic import Context
from .amdhsa import VGprWorkItemID, SGprWorkGroupID
from .function import FinalizeFunc, Function
from .instruction import Instruction
from .asmfile import AsmFile
from .debuginfo import DbgOptions

P = ParamSpec("P")  # Remaining parameters
R = TypeVar("R")    # Return type

# kernel(func: Function, *args... ) -> R
type KernelFunc[R, **P] = Callable[Concatenate[Function, P], R]
# build(file: KernelFile | None, func_name: str | None, *args: P.args) -> KernelFile (passthrough)
type BuildFunc[**P] = Callable[Concatenate[KernelFile | None, str | None, P], KernelFile]
# build_ret(file: KernelFile | None, func_name: str | None, *args: P.args) -> tuple[KernelFile, R] (passthrough with return value)
type BuildRetFunc[R, **P] = Callable[Concatenate[KernelFile | None, str | None, P], tuple[KernelFile, R]]

class KernelFile:
    def __init__(self, dbg_options: DbgOptions = DbgOptions.Non) -> None:
        self.kernels: dict[str, Function] = dict()
        self.dbg_options: DbgOptions = dbg_options

    def first_symbol(self) -> str:
        """return name of the first kernel function"""
        return next(iter(self.kernels.keys()))

    def serialize(self, output: TextIOBase) -> AsmFile:
        asm: AsmFile = AsmFile(file=output)
        asm.write_kernel(list(self.kernels.values()))
        return asm
    
    def __str__(self) -> str:
        with StringIO() as file:
            self.serialize(file)
            return file.getvalue()

    def function_begin(self, name: str, enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, lds_size: int = 0, workgroup_size: int = 64, on_finalize: FinalizeFunc = _gfx9_finalize_func) -> Function:
        self.func: Function = Function(name=name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size, lds_size=lds_size, dbg_options=self.dbg_options, on_finalize=on_finalize)
        Context.set(self.func)
        self.func.label(name=name) # entry point
        self.kernels[name] = self.func
        return self.func
    
    def function_end(self, endpgm_inst: str = "s_endpgm"):
        last: Instruction | None = self.func.instructions[-1] if len(self.func.instructions) > 0 else None
        if last == None or last.mnemonic.startswith("s_endpgm") == False:
            self.func.add_inst(endpgm_inst)
        self.func.finalize()

def kernel(
    workgroup_size: int = 64,
    lds_size: int = 0,
    enable_tid: VGprWorkItemID = VGprWorkItemID.X,
    enable_bid: SGprWorkGroupID = SGprWorkGroupID.X,
    dbg_options: DbgOptions = DbgOptions.Non,
    on_finalize: FinalizeFunc = _gfx9_finalize_func
):
    def decorator[**P](func: KernelFunc[None, P]):
        def wrapper(
            file: KernelFile | None = None,
            func_name: str | None = None,
            *args: P.args,
            **kwargs: P.kwargs,
        ) -> KernelFile:
            name: str = func_name or func.__name__
            knlfile: KernelFile = file or KernelFile(dbg_options=dbg_options)

            func_context: Function = knlfile.function_begin(
                name=name,
                enable_tid=enable_tid,
                enable_bid=enable_bid,
                lds_size=lds_size,
                workgroup_size=workgroup_size,
                on_finalize=on_finalize
            )
            func(func_context, *args, **kwargs)
            knlfile.function_end()

            return knlfile

        setattr(wrapper, "__kernel_func__", func)
        return wrapper

    return decorator

def kernel_ret(
    workgroup_size: int = 64,
    lds_size: int = 0,
    enable_tid: VGprWorkItemID = VGprWorkItemID.X,
    enable_bid: SGprWorkGroupID = SGprWorkGroupID.X,
    dbg_options: DbgOptions = DbgOptions.Non,
    on_finalize: FinalizeFunc = _gfx9_finalize_func
):
    def decorator[R, **P](func: KernelFunc[R, P]):
        def wrapper(
            file: KernelFile | None = None,
            func_name: str | None = None,
            *args: P.args,
            **kwargs: P.kwargs,
        ) -> tuple[KernelFile, R]:
            name: str = func_name or func.__name__
            knlfile: KernelFile = file or KernelFile(dbg_options=dbg_options)

            func_context: Function = knlfile.function_begin(
                name=name,
                enable_tid=enable_tid,
                enable_bid=enable_bid,
                lds_size=lds_size,
                workgroup_size=workgroup_size,
                on_finalize=on_finalize
            )
            result: R = func(func_context, *args, **kwargs)
            knlfile.function_end()

            return knlfile, result

        setattr(wrapper, "__kernel_func__", func)
        return wrapper

    return decorator