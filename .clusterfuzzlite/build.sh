#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Shady Ismail
#
# SPDX-License-Identifier: Apache-2.0

export PYTHONPATH="$SRC/viewport18-gate/src"
compile_python_fuzzer "$SRC/viewport18-gate/.clusterfuzzlite/fuzz_viewport18.py" --hidden-import=viewport18_gate.audit --hidden-import=viewport18_gate.browser
