# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from superasm.experimental.kernel_cache import signature_to_str
from superasm.function import Function
from superasm.kernel import KernelFile, kernel, kernel_ret

_FORBIDDEN: str = "(){}"


def _assert_key(key: str, expected: str) -> None:
    assert key == expected
    assert not any(char in key for char in _FORBIDDEN)


def scale(file: KernelFile | None, func_name: str | None, n: int, label: str = "tile") -> KernelFile:
    return file or KernelFile()


def scale_ret(file: KernelFile | None, func_name: str | None, n: int, label: str = "tile") -> tuple[KernelFile, int]:
    return file or KernelFile(), n


def test_signature_to_str_buildfunc() -> None:
    signature: str = signature_to_str(scale, None, "scale", 7, "row")
    _assert_key(signature, "scale_file_None_func_name_scale_n_7_label_row")


def test_signature_to_str_buildretfunc() -> None:
    signature: str = signature_to_str(scale_ret, None, "scale_ret", n=8, label="col")
    _assert_key(signature, "scale_ret_file_None_func_name_scale_ret_n_8_label_col")


def test_signature_to_str_buildretfunc_includes_defaults() -> None:
    signature: str = signature_to_str(scale_ret, None, "scale_ret", 8)
    _assert_key(signature, "scale_ret_file_None_func_name_scale_ret_n_8_label_tile")


@kernel()
def decorated_scale(func: Function, n: int, label: str = "tile") -> None:
    return None


@kernel_ret()
def decorated_scale_ret(func: Function, n: int, label: str = "tile") -> str:
    return label


def test_signature_to_str_decorated_kernel() -> None:
    signature: str = signature_to_str(decorated_scale, n=2, label="rowa")
    _assert_key(signature, "decorated_scale_n_2_label_rowa")


def test_signature_to_str_decorated_kernel_positional() -> None:
    signature: str = signature_to_str(decorated_scale, 2, "rowa")
    _assert_key(signature, "decorated_scale_n_2_label_rowa")


def test_signature_to_str_decorated_kernel_ret() -> None:
    signature: str = signature_to_str(decorated_scale_ret, 8)
    _assert_key(signature, "decorated_scale_ret_n_8_label_tile")


def test_signature_to_str_lds_identity_arguments() -> None:
    def knl_lds_identity_1wave_exec(lds_size: int) -> None:
        return None

    signature: str = signature_to_str(knl_lds_identity_1wave_exec, 65536)
    _assert_key(signature, "knl_lds_identity_1wave_exec_lds_size_65536")


def test_signature_to_str_skips_name_unless_function() -> None:
    def named(name: str, n: int) -> None:
        return None

    signature: str = signature_to_str(named, name="symbol", n=3)
    _assert_key(signature, "named_n_3")
