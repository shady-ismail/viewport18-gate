# SPDX-FileCopyrightText: 2026 Shady Ismail
#
# SPDX-License-Identifier: Apache-2.0

import sys
import atheris

with atheris.instrument_imports():
    from viewport18_gate.audit import is_external_request, sanitize_selector_slug
    from viewport18_gate.browser import validate_http_target


def TestOneInput(data: bytes) -> None:
    fdp = atheris.FuzzedDataProvider(data)
    s1 = fdp.ConsumeUnicodeNoSurrogates(256)
    s2 = fdp.ConsumeUnicodeNoSurrogates(256)
    try:
        sanitize_selector_slug(s1)
    except Exception:
        pass
    try:
        is_external_request(s1, s2)
    except Exception:
        pass
    try:
        validate_http_target(s1, allow_private_network=False)
    except Exception:
        pass


def main() -> None:
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
