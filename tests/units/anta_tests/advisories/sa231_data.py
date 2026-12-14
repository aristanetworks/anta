# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Sanitized native observations from SA231 lab qualification."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

_DIRECTORY = Path(__file__).parents[3] / "data" / "advisories" / "sa231"
HTTP_SERVER = json.loads((_DIRECTORY / "http-server.json").read_text(encoding="utf-8"))
EXTENSIONS = json.loads((_DIRECTORY / "extensions.json").read_text(encoding="utf-8"))
BOOT_EXTENSIONS = json.loads((_DIRECTORY / "boot-extensions.json").read_text(encoding="utf-8"))
HOTFIX = "sa231-SecurityAdvisory231_Hotfix.swix"


def eos_data(http: dict[str, Any], *, installed: bool = False, persistent: bool = True) -> list[dict[str, Any] | str]:
    """Return independent wrappers for each fact-owned command, including shared HTTP output."""
    return [
        deepcopy(http),
        deepcopy(http),
        deepcopy(EXTENSIONS) if installed else {"extensions": {}},
        deepcopy(BOOT_EXTENSIONS) if installed and persistent else {"extensions": []},
    ]
