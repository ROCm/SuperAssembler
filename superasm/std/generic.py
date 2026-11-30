# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

def align_up(value: int, align: int) -> int:
    return ((value+align-1)//align)*align