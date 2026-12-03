# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

# The base image can be replaced with SUPERASM_BASE_IMAGE, see devcontainer.json.
ARG BASE_IMAGE=
FROM ${BASE_IMAGE:-ubuntu:24.04}
WORKDIR /workspace

# Change the default shell to bash
SHELL ["/bin/bash", "-c"]

# https://github.com/ROCm/TheRock/blob/main/RELEASES.md#installing-on-debian-based-systems-ubuntu-debian-etc
# https://nightly.repo.amd.com/rocm/core/packages/deb/
ENV RELEASE_ID="20261123-45086323964"

# Install basic development tools
# openssh-client and less: git over ssh and the git pager. libpython3-dev: libpython for the Python scripting of rocgdb.
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates git openssh-client less make cmake ninja-build python3 python3-venv python3-pip libpython3-dev

# Install ROCm nightly
RUN echo "deb [trusted=yes] https://nightly.repo.amd.com/rocm/core/packages/deb/${RELEASE_ID} stable main" | tee /etc/apt/sources.list.d/rocm-multiarch-nightly.list
RUN apt-get update && apt-get install -y --no-install-recommends \
    amdrocm-runtime amdrocm-runtime-dev amdrocm-emulation amdrocm-developer-tools
RUN test -x /opt/rocm/bin/mirage
RUN test -e /opt/rocm/lib/libamdhip64.so
RUN test -e /opt/rocm/lib/librocjitsu_plugin_race.so
RUN test -x /opt/rocm/libexec/rocjitsu/rocjitsu-memory

# Mark workspace 'safe'
RUN git config --global --add safe.directory /workspace

ENV PATH="/opt/rocm/bin:${PATH}"
ENV PATH="/opt/rocm/llvm/bin:${PATH}"
ENV LD_LIBRARY_PATH="/opt/rocm/lib:${LD_LIBRARY_PATH}"

# create venv and prepend before /opt/rocm/bin etc
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:${PATH}"

# install ROCm Super Assembler deps:
COPY rtc-requirements.txt /tmp/rtc-requirements.txt
COPY sample-requirements.txt /tmp/sample-requirements.txt
COPY experimental-requirements.txt /tmp/experimental-requirements.txt
RUN /opt/venv/bin/python3 -m pip install --no-cache-dir -r /tmp/rtc-requirements.txt && rm /tmp/rtc-requirements.txt
RUN /opt/venv/bin/python3 -m pip install --no-cache-dir -r /tmp/sample-requirements.txt && rm /tmp/sample-requirements.txt
RUN /opt/venv/bin/python3 -m pip install --no-cache-dir -r /tmp/experimental-requirements.txt && rm /tmp/experimental-requirements.txt

# create rocjitsu profiles
RUN /opt/rocm/bin/mirage profile create cdna3 --emulator rocjitsu --agent MI300X
RUN /opt/rocm/bin/mirage profile create cdna4 --emulator rocjitsu --agent MI350X

# Lets a rootful `docker run --group-add keep-groups` resolve the group and start.
# Podman treats this name as its keep-groups option and does not use the entry.
RUN groupadd --system keep-groups