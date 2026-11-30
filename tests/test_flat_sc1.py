# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Tests for sc0/sc1 modifier emission on FLAT atomics (impl_FLAT_vdst_vaddr_vdata_saddr).

Per the ISA spec for atomics:
  SC0: 0 = no pre-op return value, 1 = return pre-op memory value (selects vdst).
  SC1: 0 = device scope, 1 = system scope.
  NT : 0 = LLC allocate, 1 = no-allocate.
"""

import pytest

from superasm.function import Function
from superasm.gen.cdna3_isa import CDNA3
from superasm.operands import OFF
from superasm.gen.cdna3_regs import v

def _new_isa() -> tuple[CDNA3, Function]:
    func = Function(name="func")
    return (CDNA3(func), func)

def test_sc1_emitted_as_sc1_not_sc0():
    # Return form (sc0=1) with system scope (sc1=1). The old Sc1Mod typo
    # emitted sc1 as "sc0".
    isa, func = _new_isa()
    isa.global_atomic_add(v[0], v[2:3], v[4], OFF, sc0=1, nt=1, sc1=1)
    text = str(func.instructions[-1])
    assert text.count("sc0") == 1
    assert text.count("sc1") == 1

def test_return_form_emits_vdst():
    # sc0=1 returns the pre-op value, so vdst is present in the operand list.
    isa, func = _new_isa()
    isa.global_atomic_add(v[0], v[2:3], v[4], OFF, sc0=1)
    text = str(func.instructions[-1])
    assert text.startswith("global_atomic_add v0,")

def test_no_return_form_omits_vdst_with_sc1():
    # sc0 unset (no return) -> vdst must be OFF and is omitted; sc1 (system
    # scope) is still a valid standalone modifier.
    isa, func = _new_isa()
    isa.global_atomic_add(None, v[2:3], v[4], OFF, sc1=1)
    text = str(func.instructions[-1])
    assert text.startswith("global_atomic_add v[2:3],")
    assert " sc1" in text
    assert "sc0" not in text

def test_no_return_form_without_sc1():
    isa, func = _new_isa()
    isa.global_atomic_add(None, v[2:3], v[4], OFF)
    text = str(func.instructions[-1])
    assert text.startswith("global_atomic_add v[2:3],")
    assert "sc1" not in text

def test_sc0_return_requires_vdst():
    # sc0=1 with vdst=OFF is inconsistent and must be rejected.
    isa, _ = _new_isa()
    with pytest.raises(AssertionError):
        isa.global_atomic_add(None, v[2:3], v[4], OFF, sc0=1)

def test_vdst_present_requires_sc0():
    # Providing vdst without sc0=1 (no return) is inconsistent.
    isa, _ = _new_isa()
    with pytest.raises(AssertionError):
        isa.global_atomic_add(v[0], v[2:3], v[4], OFF, sc1=1)
