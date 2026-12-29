---
title: EVPN L2 multicast live validation
hide:
  - tags
tags:
  - Reports
  - NRFU
  - Multicast
---

<!--
  ~ Copyright (c) 2026 Arista Networks, Inc.
  ~ Use of this source code is governed by the Apache License 2.0
  ~ that can be found in the LICENSE file.
  -->

# EVPN L2 multicast live validation

This report records a read-only NRFU run against three access VTEPs in an EOS
EVPN/VXLAN POC lab on **2026-12-29**. Host FQDNs and credentials are omitted;
the evidence uses the inventory aliases `acc1`, `acc2`, and `acc4`.

## Run scope and result

The run selected `acc1`, `acc2`, and `acc4`; the other six inventory devices
were excluded by tags. ANTA scheduled eight test instances and all eight
passed. The raw ANTA JSON is in
[evpn-l2-multicast-live-validation-results.json](evpn-l2-multicast-live-validation-results.json).

| Test | Devices | Result |
| --- | --- | --- |
| `VerifyIGMPSnoopingVlanState` | acc1, acc2, acc4 | 3/3 passed |
| `VerifyIGMPSnoopingGroupMemberships` | acc4 | 1/1 passed |
| `VerifyEVPNMulticastMapping` | acc1, acc2, acc4 | 3/3 passed |
| `VerifyEVPNMulticastDecapRoute` | acc4 | 1/1 passed |

The run used the lab inputs in
[evpn-l2-multicast-live-validation-catalog.yml](evpn-l2-multicast-live-validation-catalog.yml)
with this NRFU selection:

```sh
anta --log-level INFO nrfu --enable \
  --tags mcast-vlan102,mcast-acc4 \
  --inventory <lab-inventory> \
  --catalog evpn-l2-multicast-live-validation-catalog.yml \
  json --output evpn-l2-multicast-live-validation-results.json
```

Credentials were supplied by the existing lab harness environment and were not
passed in command arguments or saved in this report. The selected ANTA tests
and capture commands use read-only `show` operations; no traffic was started
and no EOS configuration was changed.

## EOS evidence

The sanitized excerpts in
[evpn-l2-multicast-live-validation-eos.txt](evpn-l2-multicast-live-validation-eos.txt)
were captured immediately after the final NRFU run. They show:

- IGMP snooping enabled, pruning active, EVPN proxy active, and VLAN flooding
  disabled on VLAN 102 across all three VTEPs.
- The ASM group `225.0.1.4` learned on VLAN 102 through `Ethernet29` on acc4.
- The EVPN multicast mapping for VLAN 102 / VNI 10102 to underlay group
  `235.0.0.102`, with matching S-PMSI advertisements.
- The two acc4 decapsulation joins and matching PIM routes for sources
  `10.255.2.1` and `10.255.2.2`, incoming on `Ethernet25`, outgoing on
  `Vlan102`, in `upJoined` state.

These checks validate control-plane state. They do not prove application
packet delivery. The NRFU results and follow-up EOS capture are observations
from a short collection window, not an atomic network snapshot.
