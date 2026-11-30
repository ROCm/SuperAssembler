# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

"""Shared fixtures for DWARF debug info tests."""

import pytest
import os

def _hiprtc_available() -> bool:
    print(f"LD_PRELOAD: {os.getenv("LD_PRELOAD", "")}")

    try:
        from rocm.bindings import hip, hiprtc
        return hiprtc is not None and hip is not None
    except (ImportError, OSError):
        return False

_HAS_HIPRTC: bool = _hiprtc_available()

@pytest.fixture
def requires_hiprtc() -> None:
    if not _HAS_HIPRTC:
        pytest.skip("hiprtc (ROCm) not available")

_RUNS_ON_ROCJITSU: bool = "librocjitsu" in os.getenv("LD_PRELOAD", "")

@pytest.fixture
def no_rocjitsu() -> None:
    if _RUNS_ON_ROCJITSU:
        pytest.skip("requires hw / no-rocjitsu")

def _get_arch() -> str | None:
    try:
        from superasm.rtc.hip_utils import get_arch
        return get_arch()
    except (ImportError, OSError):
        return None

_GFX_ARCH: str | None = _get_arch()

def pytest_addoption(parser: pytest.Parser) -> None:
    """pytest calls this once when it reads the command line. Adds the option --arch.
    tests/run.py passes --arch for a named arch. The CI runs tests/run.py --rocjitsu <arch> once per arch of its matrix."""
    parser.addoption("--arch", help="fail if the GPU is not this arch, e.g. gfx950")

def pytest_configure(config: pytest.Config) -> None:
    """pytest calls this once after it read the command line, before it collects the tests. Registers the marker arch.
    Then pytest --markers lists it, and pytest does not warn about an unknown mark for @pytest.mark.arch(...) and pytestmark = pytest.mark.arch(...) in the tests."""
    config.addinivalue_line("markers", "arch(*prefixes): skip unless the GPU arch starts with one of the prefixes, e.g. arch('gfx9') or arch('gfx942', 'gfx950')")

def pytest_report_header(config: pytest.Config) -> str:
    return f"gpu: {_GFX_ARCH}"

def pytest_report_teststatus(report: pytest.TestReport, config: pytest.Config) -> tuple[str, str, str] | None:
    """pytest calls this for every report of a test (setup, call, teardown) and prints the returned word with -v. Returns (category, short letter, word).
    Adds the arch to the word of a test that ran: PASSED gfx950 or FAILED gfx950. None keeps the default of pytest, so a skipped test keeps its reason.
    The category is the one of pytest, so the counts in the summary do not change. tests/run.py passes -v, so each test line in the log of a CI job has the arch."""
    if report.when != "call" or _GFX_ARCH == None:
        return None
    if report.outcome == "passed":
        return "passed", ".", f"PASSED {_GFX_ARCH}"
    if report.outcome == "failed":
        return "failed", "F", f"FAILED {_GFX_ARCH}"
    return None

def pytest_sessionstart(session: pytest.Session) -> None:
    """pytest calls this once before it collects the tests. With --arch, pytest exits with code 1 if the GPU is not that arch.
    Then tests/run.py and the CI job fail. Without --arch a missing GPU (e.g. rocjitsu is broken) skips all GPU tests and the run passes."""
    arch: str | None = session.config.getoption("--arch")
    if arch != None and arch != _GFX_ARCH:
        pytest.exit(f"expected GPU {arch} but found {_GFX_ARCH}", returncode=1)

def pytest_runtest_setup(item: pytest.Item) -> None:
    """pytest calls this before the setup of every test. Skips a test with the marker arch unless the GPU arch starts with one of its prefixes.
    Only the closest mark counts: the one of a pytest.param, then the test, then the class, then pytestmark of the module. So arch("gfx950") on a test overrides arch("gfx9") on its module.
    A test without the marker always runs: it needs no GPU."""
    mark: pytest.Mark | None = item.get_closest_marker("arch")
    if mark == None:
        return
    prefixes: tuple[str, ...] = mark.args
    if _GFX_ARCH == None or not _GFX_ARCH.startswith(prefixes):
        pytest.skip(f"requires {' or '.join(prefixes)}")
