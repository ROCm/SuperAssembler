# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# Runs the unit tests on the GPU of this machine or in the rocjitsu emulator.
# pytest runs with the same python that runs this script:
#   /opt/venv/bin/python3 tests/run.py all              # run on the GPU of this machine
#   /opt/venv/bin/python3 tests/run.py gfx950           # fail if the GPU is not gfx950
#   /opt/venv/bin/python3 tests/run.py --rocjitsu all   # run in rocjitsu once for every arch in ARCHES
#   /opt/venv/bin/python3 tests/run.py --rocjitsu gfx950
#   /opt/venv/bin/python3 tests/run.py --rocjitsu gfx950 -k test_uint_div   # only the tests that match the pytest -k expression

import argparse
import os
import subprocess
import sys

# arch and the mirage profile for it
ARCHES: dict[str, str] = {
    "gfx942": "mi300x",
    "gfx950": "mi350x",
    "gfx1151": "gfx1151",
    # "gfx1250": "mi450x",
}

TESTS_DIR: str = os.path.dirname(os.path.realpath(__file__))

# ROCm installation that has bin/mirage: ROCM_PATH, or /opt/rocm when ROCM_PATH is not set
ROCM_PATH: str = os.environ.get("ROCM_PATH") or "/opt/rocm"

def pytest_cmd(arch: str | None, select: str | None) -> list[str]:
    cmd: list[str] = [sys.executable, "-m", "pytest", TESTS_DIR, "--durations=25", "-v"]
    if select != None:
        cmd += ["-k", select] # matches file, class and test names, e.g. 'test_uint_div' or 'test_std_cdna3'
    if arch != None:
        cmd += ["--arch", arch] # pytest fails if the GPU is not this arch, see tests/conftest.py
    return cmd

def run_pytest(cmd: list[str]) -> int:
    returncode: int = subprocess.run(cmd).returncode
    if returncode == 5: # pytest exit code for 'no tests collected'
        print("no tests were selected, check the -k expression, it matches file, class and test names, e.g. -k test_uint_div")
    return returncode

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("arch", choices=["all", *ARCHES], help="arch to test, or 'all'")
    parser.add_argument("--rocjitsu", action="store_true", help="run in the rocjitsu emulator instead of the GPU of this machine")
    parser.add_argument("-k", dest="select", metavar="EXPRESSION", help="only run the tests that match this pytest -k expression")
    args = parser.parse_args()

    if not args.rocjitsu:
        # this machine has only one GPU, so 'all' just runs on that one
        arch: str | None = None if args.arch == "all" else args.arch
        sys.exit(run_pytest(pytest_cmd(arch, args.select)))

    arches: list[str] = list(ARCHES) if args.arch == "all" else [args.arch]
    failed: list[str] = []
    for arch in arches:
        mirage: list[str] = [os.path.join(ROCM_PATH, "bin", "mirage"), "run", "--profile", ARCHES[arch], "--"]
        if run_pytest(mirage + pytest_cmd(arch, args.select)) != 0:
            failed.append(arch)

    if failed:
        print(f"tests failed on {', '.join(failed)}")
        sys.exit(1)
