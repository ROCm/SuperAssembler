# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from io import StringIO

import pytest

from superasm.debuginfo import DbgOptions
from superasm.experimental.kernel_builder import CDNA3Kernel, CDNA4Kernel
from superasm.experimental.kernel_cache import KernelCache, signature_to_str
from superasm.function import Function
from superasm.gen.cdna3_isa import CDNA3
from superasm.gen.cdna4_isa import CDNA4
from superasm.kernel import kernel, kernel_ret
from superasm.rtc.build_utils import build_kernel_file
from superasm.rtc.hip_utils import get_arch
from superasm.rtc.program import Function as RtcFunction

pytestmark = pytest.mark.usefixtures("requires_hiprtc")


def test_get_missing_kernel() -> None:
    cache: KernelCache = KernelCache()
    assert cache.get("missing") is None


@pytest.mark.arch("gfx9")
def test_add_module_rejects_duplicate() -> None:
    @kernel()
    def stored(func: Function) -> None:
        I: CDNA3 = CDNA3(func)
        I.s_endpgm()

    cache: KernelCache = KernelCache()
    module = build_kernel_file(file=stored(), kernel_name="stored", arch=get_arch())
    cache.add_module("stored", module)
    loaded: RtcFunction | None = cache.get("stored")
    assert loaded is not None
    assert loaded.symbol == "stored"
    with pytest.raises(AssertionError, match="already in cache"):
        cache.add_module("stored", module)


@pytest.mark.arch("gfx9")
def test_add_kernel_buildfunc_caches() -> None:
    calls: list[int] = []

    @kernel()
    def scale(func: Function, n: int) -> None:
        calls.append(n)
        I: CDNA3 = CDNA3(func)
        I.s_endpgm()

    cache: KernelCache = KernelCache()
    output: StringIO = StringIO()
    first: RtcFunction = cache.add_kernel("scale_k", scale, dbg_options=DbgOptions.Non, optional_output=output, n=5)
    second: RtcFunction = cache.add_kernel("scale_k", scale, n=9)

    assert calls == [5]
    assert first is second
    assert first.symbol == "scale_k"
    assert cache.get("scale_k") is first
    assembly: str = output.getvalue()
    assert "scale_k" in assembly
    assert "s_endpgm" in assembly


@pytest.mark.arch("gfx950")
def test_add_kernel_buildretfunc() -> None:
    returned: list[str] = []

    @kernel_ret()
    def scale_ret(func: Function, n: int, label: str) -> str:
        I: CDNA4 = CDNA4(func)
        I.s_endpgm()
        value: str = f"{label}-{n}"
        returned.append(value)
        return value

    cache: KernelCache = KernelCache()
    compiled: RtcFunction = cache.add_kernel("ret_k", scale_ret, dbg_options=DbgOptions.Non, n=2, label="rowa")

    assert returned == ["rowa-2"]
    assert compiled.symbol == "ret_k"
    assert cache.get("ret_k") is compiled


@pytest.mark.arch("gfx9")
def test_add_kernel_infer_name() -> None:
    @kernel()
    def scale(func: Function, n: int, label: str = "tile") -> None:
        I: CDNA3 = CDNA3(func)
        I.s_endpgm()

    cache: KernelCache = KernelCache()
    compiled: RtcFunction = cache.add_kernel_infer_name(scale, dbg_options=DbgOptions.Non, n=2, label="rowa")
    expected: str = signature_to_str(scale, n=2, label="rowa")

    assert expected == "scale_n_2_label_rowa"
    assert compiled.symbol == expected
    assert not any(char in expected for char in "(){}")
    assert cache.get(expected) is compiled
    assert compiled is cache.add_kernel_infer_name(scale, dbg_options=DbgOptions.Non, n=2, label="rowa")


@pytest.mark.arch("gfx9")
def test_add_kernel_infer_name_positional() -> None:
    """2 and "rowa" are kernel arguments, placed after dbg_options, arch, and optional_output.

    add_kernel_infer_name forwards them positionally into add_kernel's *args, so scale receives n=2 and label="rowa".
    """
    seen: list[tuple[int, str]] = []

    @kernel()
    def scale(func: Function, n: int, label: str = "tile") -> None:
        seen.append((n, label))
        I: CDNA3 = CDNA3(func)
        I.s_endpgm()

    cache: KernelCache = KernelCache()
    compiled: RtcFunction = cache.add_kernel_infer_name(scale, DbgOptions.Non, None, None, 2, "rowa")
    expected: str = signature_to_str(scale, 2, "rowa")

    assert seen == [(2, "rowa")]
    assert expected == "scale_n_2_label_rowa"
    assert compiled.symbol == expected
    assert cache.get(expected) is compiled


def test_add_kernel_rejects_keyword_then_positional_args() -> None:
    """Keywords for func_name and build, then a positional (2, "rowa"), assign func_name twice.

    Python raises TypeError before scale runs. add_kernel_infer_name avoids this by passing its cache parameters positionally, ahead of the kernel arguments.
    """
    seen: list[tuple[int, str]] = []

    @kernel()
    def scale(func: Function, n: int, label: str = "tile") -> None:
        seen.append((n, label))
        I: CDNA3 = CDNA3(func)
        I.s_endpgm()

    cache: KernelCache = KernelCache()
    with pytest.raises(TypeError, match="multiple values for argument 'func_name'"):
        cache.add_kernel(func_name="scale_k", build=scale, dbg_options=DbgOptions.Non, arch=None, optional_output=None, *(2, "rowa"))  # type: ignore[reportCallIssue]
    assert seen == []


@pytest.mark.arch("gfx9")
def test_cdna3_and_cdna4_cache_builders() -> None:
    cache: KernelCache = KernelCache()
    visits: list[str] = []

    def build_cdna3(knl: CDNA3Kernel) -> None:
        visits.append(knl.func_name)
        knl.s_endpgm()

    def build_cdna4(knl: CDNA4Kernel) -> None:
        visits.append(knl.func_name)
        knl.s_endpgm()

    cdna3: RtcFunction = cache.cdna3("c3", build_cdna3, dbg_options=DbgOptions.Non)
    cdna3_again: RtcFunction = cache.cdna3("c3", build_cdna3, dbg_options=DbgOptions.Non)
    cdna4: RtcFunction = cache.cdna4("c4", build_cdna4, dbg_options=DbgOptions.Non)

    assert visits == ["c3", "c4"]
    assert cdna3 is cdna3_again
    assert cdna3.symbol == "c3"
    assert cdna4.symbol == "c4"
    assert cache.get("c3") is cdna3
    assert cache.get("c4") is cdna4
