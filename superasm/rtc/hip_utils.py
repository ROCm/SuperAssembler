# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from typing import Any, Callable
from rocm.bindings import hip, hiprtc
from rocm.bindings.util import types as rocm_types
import sys
import os

LD_PRELOAD: str = os.getenv("LD_PRELOAD", "")
RUNNING_ON_ROCJITSU: bool = "librocjitsu" in LD_PRELOAD
for ld in LD_PRELOAD.split(':'):
    print(f"LD_PRELOAD {ld} exists: {os.path.exists(ld)}")

type DeviceArray = rocm_types.DeviceArray
type Stream = hip.hipStream_t #ihipStream_t

# call_result: Tuple
def hip_check(call_result: tuple[hip.hipError_t | hiprtc.hiprtcResult, Any]) -> Any:
    err: hip.hipError_t | hiprtc.hiprtcResult = call_result[0]
    result: Any = call_result[1:]
    if isinstance(err, hip.hipError_t) and err != hip.hipError_t.hipSuccess:
        error_desc: str = f"hipError_t: {str(hip.hipGetErrorString(err)[1])} [{err}], RUNNING_ON_ROCJITSU={RUNNING_ON_ROCJITSU} LD_PRELOAD='{LD_PRELOAD}'"
        print(error_desc, file=sys.stderr)
        raise RuntimeError(error_desc)
    elif (isinstance(err, hiprtc.hiprtcResult) and err != hiprtc.hiprtcResult.HIPRTC_SUCCESS):
        error_desc: str = f"hiprtcResult: {str(hiprtc.hiprtcGetErrorString(err)[1])} [{err}], RUNNING_ON_ROCJITSU={RUNNING_ON_ROCJITSU} LD_PRELOAD='{LD_PRELOAD}'"
        print(error_desc, file=sys.stderr)
        raise RuntimeError(error_desc)
    if len(result) == 1:
        result = result[0]
    return result

def print_device_properties(device: int = 0):
    props: hip.hipDeviceProp_t = hip_check(hip.hipGetDeviceProperties(device))
    for attrib in sorted(props.PROPERTIES()):
        print(f"{attrib}={getattr(props,attrib)}")

def print_device_attributes(device: int = 0):
    for attrib in sorted(hip.hipDeviceAttribute_t): # hipDeviceAttribute_t is enum type
        err, value = hip.hipDeviceGetAttribute(attrib, device)
        if err == hip.hipError_t.hipSuccess:
            print(f"{attrib.name}={value}")

def get_arch(device: int = 0) -> str | None:
    try:
        props: hip.hipDeviceProp_t = hip_check(hip.hipGetDeviceProperties(device))
        arch: str = props.gcnArchName
        return arch.split(':')[0] if ':' in arch else arch
    except RuntimeError as re:
        print(re, file=sys.stderr)
        return None

def get_CUs(device: int = 0) -> int:
    props: hip.hipDeviceProp_t = hip_check(hip.hipGetDeviceProperties(device))
    return props.multiProcessorCount

def get_XCCs(device: int = 0) -> int:
    xccs: int = hip_check(
        hip.hipDeviceGetAttribute(
            hip.hipDeviceAttribute_t.hipDeviceAttributeNumberOfXccs,
            device
        )
    )
    return xccs

def ticks_to_seconds(ticks: int, device: int = 0) -> float:
    wallclock_khz = hip_check(
        hip.hipDeviceGetAttribute(
            hip.hipDeviceAttribute_t.hipDeviceAttributeWallClockRate,
            device
        )
    )
    freq_hz = float(wallclock_khz) * 1000.0 # kHz -> Hz
    return ticks / freq_hz

_JITSU_EVENT_ELAPSED_TIME_WORKAROUND: float = -1.0
"""NOTE that when running under rocjitsu emulator, hipEventElapsedTime() always returns 0.0 causing div-by-zero execptions later.
Until that is fixed, lets return some fixed value"""

def bench(callable: Callable[[], Any], warmup: int = 0, rounds: int = 1, stream: Stream | None = None) -> tuple[float, float, float, float]:
    """Benchmark GPU runtime of callable, doing warmup and execution rounds

    Args:
        callable: Kernel/s to benchmark
        warmup: number of warmup rounds before benchmark. Defaults to 0.
        rounds: number of repeats. Defaults to 1.

    Returns:
        tuple[float, float, float, flat] = (average runtime in ms, mean runtime in ms, min runtime in ms, max runtime in ms)
    """
    assert warmup > -1 and rounds > 0
    start_ev: hip.hipEvent_t = hip_check(hip.hipEventCreate())
    stop_ev: hip.hipEvent_t = hip_check(hip.hipEventCreate())

    for _ in range(warmup):
        callable()

    if warmup > 0:
        if stream != None:
            hip_check(hip.hipStreamSynchronize(stream))
        else:
            hip_check(hip.hipDeviceSynchronize())

    total_ms: float = 0

    samples: list[float] = []
    for r in range(rounds):
        hip_check(hip.hipEventRecord(start_ev, stream))
        callable()
    
        hip_check(hip.hipEventRecord(stop_ev, stream))
        hip_check(hip.hipEventSynchronize(stop_ev))
        
        ms: float = hip_check(hip.hipEventElapsedTime(start_ev, stop_ev))
        total_ms += ms
        samples.append(ms)

    hip_check(hip.hipEventDestroy(start_ev))
    hip_check(hip.hipEventDestroy(stop_ev))

    samples.sort()
    num_samples: int = len(samples)
    median_ms: float = -1.0
    if num_samples <= 1:
        median_ms = total_ms
    elif num_samples % 2 == 0: # [0, 1, 2, 3]
        lower: float = samples[(num_samples//2)-1]
        upper: float = samples[num_samples//2]
        median_ms = (lower+upper) / 2.0
    else: # [0, 1, 2, 3, 4]
        median_ms = samples[num_samples//2]

    min_ms: float = samples[0]
    max_ms: float = samples[-1]

    if total_ms == 0.0 and RUNNING_ON_ROCJITSU:
        print("hipEventElapsedTime returned 0.0ms!")
        return _JITSU_EVENT_ELAPSED_TIME_WORKAROUND, _JITSU_EVENT_ELAPSED_TIME_WORKAROUND, _JITSU_EVENT_ELAPSED_TIME_WORKAROUND, _JITSU_EVENT_ELAPSED_TIME_WORKAROUND

    avg_ms: float = total_ms / rounds
    return avg_ms, median_ms, min_ms, max_ms