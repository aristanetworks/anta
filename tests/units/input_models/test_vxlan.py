# Copyright (c) 2026 Arista Networks, Inc.
# Use of this source code is governed by the Apache License 2.0
# that can be found in the LICENSE file.
"""Tests for VXLAN test input models."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from anta.catalog import AntaCatalog, RawCatalogInput
from anta.input_models.vxlan import VxlanFloodList
from anta.tests.vxlan import VerifyVxlanFloodVtep


@pytest.mark.parametrize(
    ("selection", "expected"),
    [
        (10, (10,)),
        ("10", (10,)),
        ("10,20,100,200,710-711", (10, 20, 100, 200, 710, 711)),
        (" 10, 20 - 22 ", (10, 20, 21, 22)),
        ("0,4093-4094", (0, 4093, 4094)),
        ("10-10", (10,)),
        ("20,10-12", (20, 10, 11, 12)),
    ],
)
def test_valid_vlans(selection: int | str, expected: tuple[int, ...]) -> None:
    """Preserve original selection and expand in declaration order."""
    model = VxlanFloodList(vlans=selection, vteps=[])
    assert model.vlan_ids == expected
    assert model.model_dump() == {"vlans": selection, "vteps": []}


@pytest.mark.parametrize("selection", ["", "10,", "10,,20", "abc", "10-", "20-10", "-1", "4095", "4094-999999999", "10,10", "10-12,11-13"])
def test_invalid_vlans(selection: str) -> None:
    """Reject malformed, out-of-bounds and overlapping selections."""
    with pytest.raises(ValidationError):
        VxlanFloodList(vlans=selection, vteps=[])


@pytest.mark.parametrize("selections", [(10, "9-11"), ("10-12", "12-14"), (10, "10")])
def test_overlapping_lists(selections: tuple[int | str, int | str]) -> None:
    """Reject overlaps across separate flood lists."""
    with pytest.raises(ValidationError, match="specified more than once"):
        VerifyVxlanFloodVtep.Input(flood_lists=[VxlanFloodList(vlans=selection, vteps=[]) for selection in selections])


def test_compact_serialization() -> None:
    """Do not serialize expanded VLAN IDs even for the full range."""
    inputs = VerifyVxlanFloodVtep.Input.model_validate({"flood_lists": [{"vlans": "1-4094", "vteps": ["198.51.100.2"]}]})
    assert inputs.flood_lists[0].vlan_ids == tuple(range(1, 4095))
    assert inputs.model_dump(mode="json", include={"flood_lists"}) == {"flood_lists": [{"vlans": "1-4094", "vteps": ["198.51.100.2"]}]}


@pytest.mark.parametrize("vtep", ["not-an-ip", "2001:db8::1"])
def test_invalid_vteps(vtep: str) -> None:
    """Reject invalid or non-IPv4 peers."""
    with pytest.raises(ValidationError):
        VxlanFloodList.model_validate({"vlans": 10, "vteps": [vtep]})


def test_empty_flood_lists() -> None:
    """Require at least one flood list."""
    with pytest.raises(ValidationError):
        VerifyVxlanFloodVtep.Input(flood_lists=[])


def test_compact_catalog_dump() -> None:
    """Keep the full range compact in the serialized catalog."""
    config: RawCatalogInput = {"anta.tests.vxlan": [{"VerifyVxlanFloodVtep": {"flood_lists": [{"vlans": "1-4094", "vteps": []}]}}]}
    catalog = AntaCatalog.from_dict(config)
    assert catalog.dump().model_dump(mode="json") == config
