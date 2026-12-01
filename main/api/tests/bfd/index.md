### Tests

### VerifyBFDPeersHealth

Verifies the health of BFD peers across all VRFs.

> [!WARNING]
>
> Seamless BFD (S-BFD) is **not** supported.

**Expected Results**

- Success: The test will pass if all BFD peers are `up`, remote discriminators (disc) are non-zero and last downtime is above `down_threshold` (if provided).
- Failure: The test will fail if any BFD peer is not `up`, remote disc is zero or last downtime is below `down_threshold` (if provided).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.bfd:
>   - VerifyBFDPeersHealth:
>       down_threshold: 2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `down_threshold` | `int \| None` | Optional down threshold in hours to check if a BFD peer was down before those hours or not. | `Field(default=None, gt=0)` |

### VerifyBFDPeersIntervals

Verifies the operational timers of BFD peer sessions.

> [!WARNING]
>
> Seamless BFD (S-BFD) is **not** supported.

**Expected Results**

- Success: The test will pass if all specified BFD peer sessions are operating with the proper timers.
- Failure: The test will fail if any specified BFD peer session is not found or not operating with the proper timers.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.bfd:
>   - VerifyBFDPeersIntervals:
>       bfd_peers:
>         # Multi-hop session in VRF default
>         - peer_address: 192.0.255.8
>           tx_interval: 3600
>           rx_interval: 3600
>           multiplier: 3
>         # Multi-hop session in VRF DEV
>         - peer_address: 192.0.255.7
>           vrf: DEV
>           tx_interval: 3600
>           rx_interval: 3600
>           multiplier: 3
>         # Single-hop session on local transport interface Ethernet3 in VRF PROD
>         - peer_address: 192.168.10.2
>           vrf: PROD
>           interface: Ethernet3
>           tx_interval: 1200
>           rx_interval: 1200
>           multiplier: 3
>           detection_time: 3600  # Optional
>         # IPv6 peers also supported
>         - peer_address: fd00:dc:1::1
>           tx_interval: 1200
>           rx_interval: 1200
>           multiplier: 3
>           detection_time: 3600  # Optional
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bfd_peers` | `list[BFDPeer]` | List of BFD peers. | *\-* |
| `BFDPeer` | `type[BFDPeer]` | To maintain backward compatibility. | `BFDPeer` |

### VerifyBFDPeersRegProtocols

Verifies the registered protocols of BFD peer sessions.

> [!WARNING]
>
> Seamless BFD (S-BFD) is **not** supported.

**Expected Results**

- Success: The test will pass if all specified BFD peers have the proper registered protocols.
- Failure: The test will fail if any specified BFD peer is not found or doesn’t have the proper registered protocols.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.bfd:
>   - VerifyBFDPeersRegProtocols:
>       bfd_peers:
>         # Multi-hop session in VRF default
>         - peer_address: 192.0.255.8
>           protocols: [ bgp ]
>         # Multi-hop session in VRF DEV
>         - peer_address: 192.0.255.7
>           vrf: DEV
>           protocols: [ bgp, vxlan ]
>         # Single-hop session on local transport interface Ethernet3 in VRF PROD
>         - peer_address: 192.168.10.2
>           vrf: PROD
>           interface: Ethernet3
>           protocols: [ ospf ]
>           detection_time: 3600  # Optional
>         # IPv6 peers also supported
>         - peer_address: fd00:dc:1::1
>           protocols: [ isis ]
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bfd_peers` | `list[BFDPeer]` | List of BFD peers. | *\-* |
| `BFDPeer` | `type[BFDPeer]` | To maintain backward compatibility. | `BFDPeer` |

### VerifyBFDSpecificPeers

Verifies the state of BFD peer sessions.

> [!WARNING]
>
> Seamless BFD (S-BFD) is **not** supported.

**Expected Results**

- Success: The test will pass if all specified BFD peers are `up` and remote discriminators (disc) are non-zero.
- Failure: The test will fail if any specified BFD peer is not found, not `up` or remote disc is zero.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.bfd:
>   - VerifyBFDSpecificPeers:
>       bfd_peers:
>         # Multi-hop session in VRF default
>         - peer_address: 192.0.255.8
>         # Multi-hop session in VRF DEV
>         - peer_address: 192.0.255.7
>           vrf: DEV
>         # Single-hop session on local transport interface Ethernet3 in VRF PROD
>         - peer_address: 192.168.10.2
>           vrf: PROD
>           interface: Ethernet3
>         # IPv6 peers also supported
>         - peer_address: fd00:dc:1::1
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bfd_peers` | `list[BFDPeer]` | List of BFD peers. | *\-* |
| `BFDPeer` | `type[BFDPeer]` | To maintain backward compatibility. | `BFDPeer` |

### Input models

### BFDPeer

Model for a BFD peer.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `peer_address` | `IPv4Address \| IPv6Address` | IPv4 or IPv6 address of the BFD peer. | *\-* |
| `vrf` | `str` | VRF of the BFD peer. | `'default'` |
| `interface` | `Interface \| None` | Single-hop transport interface. Use \`None\` for multi-hop sessions. | `None` |
| `protocols` | `list[BfdProtocol] \| None` | List of protocols using BFD with this peer. Required field in the \`VerifyBFDPeersRegProtocols\` test. | `None` |
| `tx_interval` | `BfdInterval \| None` | Operational transmit interval of the BFD session in milliseconds. Required field in the \`VerifyBFDPeersIntervals\` test. | `None` |
| `rx_interval` | `BfdInterval \| None` | Operational minimum receive interval of the BFD session in milliseconds. Required field in the \`VerifyBFDPeersIntervals\` test. | `None` |
| `multiplier` | `BfdMultiplier \| None` | Multiplier of the BFD session. Required field in the \`VerifyBFDPeersIntervals\` test. | `None` |
| `detection_time` | `int \| None` | Detection time of the BFD session in milliseconds. Defines how long it takes for BFD to detect connection failure. Optional field in the \`VerifyBFDPeersIntervals\` test. | `None` |
