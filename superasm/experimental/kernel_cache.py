# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import inspect
from typing import Any, Callable

from ..kernel import BuildFunc, BuildRetFunc, KernelFile
from ..debuginfo import DbgOptions

from .kernel_builder import CDNA3Kernel
from .kernel_builder import CDNA4Kernel

from ..rtc.hip_utils import get_arch
from ..rtc.program import Function, Module
from ..rtc.build_utils import build_kernel_file

from io import TextIOBase

def signature_to_str(factory: Callable[..., Any], *args: Any, **kwargs: Any) -> str:
    kernel: Callable[..., Any] | None = getattr(factory, "__kernel_func__", None)
    name: str = kernel.__name__ if kernel != None else factory.__name__
    signature: inspect.Signature = inspect.signature(factory)
    if kernel != None:
        # @kernel / @kernel_ret hide the kernel parameters behind *args/**kwargs.
        parameters: list[inspect.Parameter] = list(inspect.signature(kernel).parameters.values())[1:]
        signature = inspect.Signature(parameters)
    bound: inspect.BoundArguments = signature.bind(*args, **kwargs)
    bound.apply_defaults()
    key: str = "_".join(
        [name, *(f"{param}_{value}" for param, value in bound.arguments.items() if param != 'name' or isinstance(value, Function))]
    )
    return key

class KernelCache:
    def __init__(self, ) -> None:
        self.modules: dict[str, Module] = dict()

    def get(self, func_name: str) -> Function | None:
        module: Module | None = self.modules.get(func_name)
        if module:
            return module.function(symbol=func_name)
        return None

    def add_module(self, func_name: str, module: Module):
        assert func_name not in self.modules, f"Module {func_name} already in cache!"
        self.modules[func_name] = module

    def add_kernel[**P](self, func_name: str, build: BuildFunc[P] | BuildRetFunc[Any, P], dbg_options: DbgOptions | None = None, arch: str | None = None, optional_output: TextIOBase | None = None, *args: P.args, **kwargs: P.kwargs) -> Function:
        module: Module | None = self.modules.get(func_name)
        if module == None:
            built: KernelFile | tuple[KernelFile, Any] = build(KernelFile(dbg_options) if dbg_options != None else None, func_name, *args, **kwargs)
            file: KernelFile = built[0] if isinstance(built, tuple) else built
            self.modules[func_name] = module = build_kernel_file(file=file, kernel_name=func_name, arch=arch or get_arch(), optional_output=optional_output)
        return module.function(func_name)

    def add_kernel_infer_name[**P](self, build: BuildFunc[P] | BuildRetFunc[Any, P], dbg_options: DbgOptions | None = None, arch: str | None = None, optional_output: TextIOBase | None = None, *args: P.args, **kwargs: P.kwargs) -> Function:
        func_name: str = signature_to_str(build, *args, **kwargs)
        # Named arguments here would be followed by *args. Python then fills func_name with the first positional kernel argument and raises TypeError before the builder runs.
        return self.add_kernel(func_name, build, dbg_options, arch, optional_output, *args, **kwargs)
    
    def cdna3(self, func_name: str, build: Callable[[CDNA3Kernel], Any], dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut, optional_output: TextIOBase | None = None) -> Function:
        module: Module | None = self.modules.get(func_name)
        if module == None:
            file: KernelFile = KernelFile(dbg_options)
            with CDNA3Kernel(file, func_name=func_name) as knl:
                build(knl)
            self.modules[func_name] = module = build_kernel_file(file=file, kernel_name=func_name, arch=get_arch() or "gfx942", optional_output=optional_output)
        return module.function(func_name)

    def cdna4(self, func_name: str, build: Callable[[CDNA4Kernel], Any], dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut, optional_output: TextIOBase | None = None) -> Function:
        module: Module | None = self.modules.get(func_name)
        if module == None:
            file: KernelFile = KernelFile(dbg_options)
            with CDNA4Kernel(file, func_name=func_name) as knl:
                build(knl)
            self.modules[func_name] = module = build_kernel_file(file=file, kernel_name=func_name, arch=get_arch() or "gfx950", optional_output=optional_output)
        return module.function(func_name)