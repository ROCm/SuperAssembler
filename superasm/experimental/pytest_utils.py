# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable, Tuple

from ..amdhsa import SGprWorkGroupID, VGprWorkItemID
from ..debuginfo import DbgOptions
from ..kernel import BuildFunc
from ..rtc.program import Function as RtcFunction, Stream as RtcStream
from ..rtc.hip_utils import hip_check, hip
from .kernel_cache import KernelCache
from .kernel_builder import CDNA3Kernel, CDNA4Kernel
from . import kernel_executer
from io import TextIOBase

import pytest

class PyTestFunction: # renamed to avoid: 'PytestCollectionWarning: cannot collect test class ... because it has a __init_'
    def __init__(self, func: RtcFunction) -> None:
        self.func = func

    def call(self, args: list | None, grid: Tuple[int, int, int], block: Tuple[int, int, int], sharedMemBytes: int = 0, stream: RtcStream | None = None):
        try:
            self.func.call(args=args, grid=grid, block=block, sharedMemBytes=sharedMemBytes, stream=stream)
            if stream != None:
                hip_check(hip.hipStreamSynchronize(stream))
            else:
                hip_check(hip.hipDeviceSynchronize())
        except RuntimeError as re:
            pytest.fail(f"Failure {type(re).__name__} raised: {re}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")

    def __call__(self, grid: Tuple[int, int, int], block: Tuple[int, int, int], *args, sharedMemBytes: int = 0, stream: RtcStream | None = None, **kwargs):
        self.call(args=[*args, *kwargs.values()], grid=grid, block=block, sharedMemBytes=sharedMemBytes, stream=stream)

class PyTestCache:
    def __init__(self) -> None:
        self.cache: KernelCache = KernelCache()

    def add_kernel[**P](self, func_name: str, build: BuildFunc[P], dbg_options: DbgOptions | None = None, arch: str | None = None, optional_output: TextIOBase | None = None, *args: P.args, **kwargs: P.kwargs) -> PyTestFunction:
        try:
            return PyTestFunction(func=self.cache.add_kernel(func_name=func_name, build=build, dbg_options=dbg_options, arch=arch, optional_output=optional_output, *args, **kwargs))
        except RuntimeError as re:
            pytest.fail(f"Failure {type(re).__name__} raised: {re}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")
        raise AssertionError("unreachable")

    def cdna3(self, func_name: str, build: Callable[[CDNA3Kernel], Any], dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut, optional_output: TextIOBase | None = None) -> PyTestFunction:
        try:
            return PyTestFunction(func=self.cache.cdna3(func_name=func_name, build=build, dbg_options=dbg_options, optional_output=optional_output))
        except RuntimeError as re:
            pytest.fail(f"Failure {type(re).__name__} raised: {re}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")
        raise AssertionError("unreachable")

    def cdna4(self, func_name: str, build: Callable[[CDNA4Kernel], Any], dbg_options: DbgOptions = DbgOptions.PrintEmittedInstToStdOut, optional_output: TextIOBase | None = None) -> PyTestFunction:
        try:
            return PyTestFunction(func=self.cache.cdna4(func_name=func_name, build=build, dbg_options=dbg_options, optional_output=optional_output))
        except RuntimeError as re:
            pytest.fail(f"Failure {type(re).__name__} raised: {re}")
        except Exception as ge:
            pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")
        raise AssertionError("unreachable")

def compile_cdna3_kernel(build: Callable[[CDNA3Kernel], Any], func_name: str = "cdna3_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64) -> PyTestFunction:
    try:
        return PyTestFunction(func=kernel_executer.compile_cdna3_kernel(build=build, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size))
    except RuntimeError as re:
        pytest.fail(f"Failure {type(re).__name__} raised: {re}")
    except Exception as ge:
        pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")
    raise AssertionError("unreachable")

def compile_cdna4_kernel(build: Callable[[CDNA4Kernel], Any], func_name: str = "cdna4_kernel", enable_tid: VGprWorkItemID = VGprWorkItemID.X, enable_bid: SGprWorkGroupID = SGprWorkGroupID.X, workgroup_size: int = 64) -> PyTestFunction:
    try:
        return PyTestFunction(func=kernel_executer.compile_cdna4_kernel(build=build, func_name=func_name, enable_tid=enable_tid, enable_bid=enable_bid, workgroup_size=workgroup_size))
    except RuntimeError as re:
        pytest.fail(f"Failure {type(re).__name__} raised: {re}")
    except Exception as ge:
        pytest.fail(f"Unexpected {type(ge).__name__} raised: {ge}")
    raise AssertionError("unreachable")