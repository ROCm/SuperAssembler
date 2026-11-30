# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

from enum import StrEnum
import yaml
from yaml.representer import SafeRepresenter
yaml.SafeDumper.add_multi_representer(StrEnum, SafeRepresenter.represent_str)

class YamlQuotedStr(str):
    pass

yaml.SafeDumper.add_representer(
    YamlQuotedStr,
    lambda d, data: d.represent_scalar('tag:yaml.org,2002:str', data, style="'"),
)