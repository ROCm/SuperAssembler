# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# Runs tests/test_hazards.py on the GPU of this machine. Then runs every hazard kernel with 0, 1, 2, ... wait states.
# Writes to hazard_results/<arch>/:
#   pytest.log     output of pytest, with the assembly and the result line of every test
#   results.jsonl  one line per kernel and wait count, see run_hazard in test_hazards.py
#   sweep.log      output of the kernel runs, with the assembly of every kernel
#   verdict.txt    one line per kernel. The script also prints it
#   .venv/bin/python3 tests/run_hazards.py

import json
import os
import subprocess
import sys

from superasm.rtc.hip_utils import RUNNING_ON_ROCJITSU
from test_hazards import ARCH, HAZARDS, NUM_WAVES, RUNS, Hazard, run_hazard

EXTRA_WAIT_STATES: int = 2 # the sweep stops at the wait states of the @hazard + this
TIMEOUT: int = 600 # seconds, for pytest and for all wait counts of one hazard

def verdict(hazard: Hazard, wrong: dict[int, int]) -> str:
    """wrong: the number of wrong waves per wait count."""
    # The sweep runs the wait counts 0 to hazard.wait_states + EXTRA_WAIT_STATES, so a full sweep has that + 1 results.
    # A kernel that does not build, crashes or hits the timeout has fewer. The checks below need all of them
    if len(wrong) != hazard.wait_states + EXTRA_WAIT_STATES + 1:
        return "the sweep did not finish, see sweep.log"
    if all(count == 0 for count in wrong.values()):
        return "not reproduced"
    if all(count > 0 for count in wrong.values()):
        return "wrong with every wait count, check the kernel"
    last_wrong: int = max(wait_states for wait_states, count in wrong.items() if count > 0)
    if last_wrong >= hazard.wait_states:
        return f"real, still wrong with {last_wrong} wait states"
    return "real" if wrong[0] > 0 else f"right without wait states, wrong with {last_wrong}"

if __name__ == '__main__':
    if ARCH == None:
        sys.exit("no GPU found")
    if RUNNING_ON_ROCJITSU:
        sys.exit("rocjitsu does not model wait state hazards, run this on a GPU")

    if len(sys.argv) == 3: # the sweep of one hazard. The loop below starts it as a process with the kernel name and the results file
        hazard: Hazard = next(hazard for hazard in HAZARDS if hazard.kernel.__name__ == sys.argv[1])
        for wait_states in range(hazard.wait_states + EXTRA_WAIT_STATES + 1):
            run_hazard(hazard, wait_states, sys.argv[2])
        sys.exit(0)

    hazards: list[Hazard] = [hazard for hazard in HAZARDS if ARCH.startswith(hazard.arch)]
    out_dir: str = os.path.join("hazard_results", ARCH)
    os.makedirs(out_dir, exist_ok=True)
    results_path: str = os.path.join(out_dir, "results.jsonl")
    open(results_path, "w").close() # the sweeps append to it

    print(f"pytest, see {out_dir}/pytest.log")
    with open(os.path.join(out_dir, "pytest.log"), "w", encoding="utf-8") as log:
        try:
            subprocess.run([sys.executable, "-m", "pytest", os.path.join(os.path.dirname(__file__), "test_hazards.py"), "-v", "-rA"], stdout=log, stderr=subprocess.STDOUT, timeout=TIMEOUT) # -rA: also print the output of the tests that pass
        except subprocess.TimeoutExpired:
            log.write(f"===== timeout after {TIMEOUT} s\n")

    # one process per hazard. Then a kernel that does not build, crashes or hangs loses only its own results
    with open(os.path.join(out_dir, "sweep.log"), "w", encoding="utf-8") as log:
        for hazard in hazards:
            print(f"sweep {hazard.kernel.__name__}")
            log.write(f"===== {hazard.kernel.__name__}\n")
            log.flush()
            try:
                returncode: int = subprocess.run([sys.executable, __file__, hazard.kernel.__name__, results_path], stdout=log, stderr=subprocess.STDOUT, timeout=TIMEOUT).returncode
                log.write(f"===== exit code {returncode}\n")
            except subprocess.TimeoutExpired:
                log.write(f"===== timeout after {TIMEOUT} s\n")

    # wrong[hazard][wait_states] is the number of wrong waves
    wrong: dict[str, dict[int, int]] = {hazard.kernel.__name__: {} for hazard in hazards}
    without_wait_states: dict[str, dict] = {}
    with open(results_path, encoding="utf-8") as results:
        for line in results:
            result: dict = json.loads(line)
            wrong[result["hazard"]][result["wait_states"]] = sum(result["wrong_waves_per_run"])
            if result["wait_states"] == 0:
                without_wait_states[result["hazard"]] = result

    lines: list[str] = [
        f"{ARCH}, {RUNS} runs with {NUM_WAVES} waves each",
        "kernel, wait states of its @hazard (source), verdict, wrong waves per wait count as 'wait states:wrong waves'",
    ]
    for hazard in hazards:
        name: str = hazard.kernel.__name__
        counts: str = " ".join(f"{wait_states}:{count}" for wait_states, count in sorted(wrong[name].items()))
        lines.append(f"{name:48} {hazard.wait_states:>2} ({hazard.count_from:7}) {verdict(hazard, wrong[name]):46} {counts}")
        result = without_wait_states.get(name, {})
        if wrong[name].get(0, 0) > 0:
            lines.append(f"{'':48} without wait states: wrong waves per run {result['wrong_waves_per_run']}, values {result['wrong_values']}")
    with open(os.path.join(out_dir, "verdict.txt"), "w", encoding="utf-8") as verdict_file:
        verdict_file.write("\n".join(lines) + "\n")
    print("\n".join(lines))
