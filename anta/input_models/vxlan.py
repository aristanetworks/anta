# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Module containing input models for VXLAN tests."""

from __future__ import annotations

import re
from ipaddress import IPv4Address

from pydantic import BaseModel, ConfigDict, TypeAdapter, field_validator

from anta.custom_types import VlanId


class VxlanFloodList(BaseModel):
    """Model for a VXLAN VLAN flood VTEP list."""

    model_config = ConfigDict(extra="forbid")
    vlans: VlanId | str
    """VLAN ID or comma-separated VLAN IDs/ranges (e.g. `100` or `'101,200,710-711'`)."""
    vteps: list[IPv4Address]
    """Expected flood VTEP IPv4 addresses. An empty list requires an empty flood list."""

    @staticmethod
    def _expand_vlans(value: VlanId | str) -> tuple[int, ...]:
        """Expand and validate VLAN selections while preserving declaration order."""
        adapter = TypeAdapter(VlanId)
        expanded: dict[int, None] = {}
        for token in str(value).split(","):
            match = re.fullmatch(r"([0-9]+)(?:\s*-\s*([0-9]+))?", token.strip())
            if match is None:
                msg = f"Invalid VLAN selection: {value}"
                raise ValueError(msg)
            start = adapter.validate_python(match[1])
            end = adapter.validate_python(match[2]) if match[2] is not None else start
            if start > end:
                msg = f"Invalid VLAN range: {token.strip()}"
                raise ValueError(msg)
            for vlan in range(start, end + 1):
                if vlan in expanded:
                    msg = f"VLAN {vlan} is specified more than once"
                    raise ValueError(msg)
                expanded[vlan] = None
        return tuple(expanded)

    @field_validator("vlans")
    @classmethod
    def validate_vlans(cls, value: VlanId | str) -> VlanId | str:
        """Validate VLAN selection syntax, bounds, and duplicates."""
        cls._expand_vlans(value)
        return value

    @property
    def vlan_ids(self) -> tuple[int, ...]:
        """Return the expanded VLAN IDs in declaration order."""
        return self._expand_vlans(self.vlans)
