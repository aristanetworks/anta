> [!NOTE]
>
> **BGP Test Compatibility Note**
>
> ANTA BGP tests are designed for the `multi-agent` routing protocol model. Starting from EOS 4.30.1F, `service routing protocols models` is set to `multi-agent` by default, and from EOS 4.32.0F it becomes the only supported model.
>
> The following tests are available for devices using the legacy `ribd` model on earlier EOS versions:
>
> - `VerifyBGPPeerSessionRibd`
> - `VerifyBGPPeersHealthRibd`

### Tests

### VerifyBGPAdvCommunities

Verifies the advertised communities of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates that given community types are advertised. If not provided, validates that all communities (standard, extended, large) are advertised.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - Each peer advertises the given community types.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A peer does not advertise any of the given community types.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPAdvCommunities:
>         bgp_peers:
>           - peer_address: 172.30.11.17
>             vrf: default
>           - peer_address: 172.30.11.21
>             vrf: MGMT
>             advertised_communities: ["standard", "extended"]
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: default
>             advertised_communities: ["standard", "extended"]
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPExchangedRoutes

Verifies the advertised and received routes of BGP IPv4 peer(s).

This test performs the following checks for each advertised and received route for each peer:

- Confirms that the route exists in the BGP route table.
- If `check_active` input flag is True, verifies that the route is ‘valid’ and ‘active’.
- If `check_active` input flag is False, verifies that the route is ‘valid’.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified advertised/received routes are found in the BGP route table.
  - All routes are ‘active’ and ‘valid’ or ‘valid’ only per the `check_active` input flag.
- Failure: If any of the following occur:

  - An advertised/received route is not found in the BGP route table.
  - Any route is not ‘active’ and ‘valid’ or ‘valid’ only per `check_active` input flag.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPExchangedRoutes:
>         check_active: True
>         bgp_peers:
>           - peer_address: 172.30.255.5
>             vrf: default
>             advertised_routes:
>               - 192.0.254.5/32
>             received_routes:
>               - 192.0.255.4/32
>           - peer_address: 172.30.255.1
>             vrf: default
>             advertised_routes:
>               - 192.0.255.1/32
>               - 192.0.254.5/32
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `check_active` | `bool` | Flag to check if the provided prefixes must be active and valid. If False, checks if the prefixes are valid only. | `True` |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPNlriAcceptance

Verifies that all received NLRI are accepted for all AFI/SAFI configured for BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Verifies that all received NLRI were accepted by comparing `nlrisReceived` with `nlrisAccepted`.

**Expected Results**

- Success: If `nlrisReceived` equals `nlrisAccepted`, indicating all NLRI were accepted.
- Failure: If any of the following occur:

  - The specified VRF is not configured.
  - `nlrisReceived` does not equal `nlrisAccepted`, indicating some NLRI were rejected or filtered.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPNlriAcceptance:
>         bgp_peers:
>           - peer_address: 10.100.0.128
>             vrf: default
>             capabilities:
>               - ipv4Unicast
>           - peer_address: 2001:db8:1::2
>             vrf: default
>             capabilities:
>               - ipv6Unicast
>           - peer_address: fe80::2%Et1
>             vrf: default
>             capabilities:
>               - ipv6Unicast
>           # RFC 5549
>           - peer_address: fe80::2%Et1
>             vrf: default
>             capabilities:
>               - ipv6Unicast
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP IPv4 peers. | *\-* |

### VerifyBGPPeerASNCap

Verifies the four octet ASN capability of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates that the capability is present in the peer configuration.
3. Confirms that the capability is advertised, received, and enabled.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - The four octet ASN capability is present in each peer configuration.
  - The capability is properly negotiated (advertised, received, and enabled) for all peers.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - The four octet ASN capability is not present for a peer.
  - The capability is not properly negotiated (not advertised, received, or enabled) for any peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerASNCap:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerCount

Verifies the count of BGP peers for given address families.

This test performs the following checks for each specified address family:

1. Confirms that the specified VRF is configured.
2. Counts the number of peers that are:

   - If `check_peer_state` is set to True, Counts the number of BGP peers that are in the `Established` state and have successfully negotiated the specified AFI/SAFI
   - If `check_peer_state` is set to False, skips validation of the `Established` state and AFI/SAFI negotiation.

**Expected Results**

- Success: If the count of BGP peers matches the expected count with `check_peer_state` enabled/disabled.
- Failure: If any of the following occur:

  - The specified VRF is not configured.
  - The BGP peer count does not match expected value with `check_peer_state` enabled/disabled.”

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerCount:
>         address_families:
>           - afi: "evpn"
>             num_peers: 2
>           - afi: "ipv4"
>             safi: "unicast"
>             vrf: "PROD"
>             num_peers: 2
>           - afi: "ipv4"
>             safi: "unicast"
>             vrf: "default"
>             num_peers: 3
>           - afi: "ipv4"
>             safi: "multicast"
>             vrf: "DEV"
>             num_peers: 3
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `address_families` | `list[BgpAddressFamily]` | List of BGP address families. | *\-* |

### VerifyBGPPeerDropStats

Verifies BGP NLRI drop statistics of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates the BGP drop statistics:

   - If specific drop statistics are provided, checks only those counters.
   - If no specific drop statistics are provided, checks all available counters.
   - Confirms that all checked counters have a value of zero.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All specified drop statistics counters (or all counters if none specified) are zero.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - Any checked drop statistics counter has a non-zero value.
  - A specified drop statistics counter does not exist.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerDropStats:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             drop_stats:
>               - inDropAsloop
>               - prefixEvpnDroppedUnsupportedRouteType
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             drop_stats:
>               - inDropAsloop
>               - prefixEvpnDroppedUnsupportedRouteType
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             drop_stats:
>               - inDropAsloop
>               - prefixEvpnDroppedUnsupportedRouteType
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerGroup

Verifies BGP peer group of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Confirms the peer group is correctly assigned to the specified BGP peer.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - The peer group is correctly assigned to the specified BGP peer.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - The peer group is not correctly assigned to the specified BGP peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerGroup:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             peer_group: IPv4-UNDERLAY-PEERS
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             peer_group: IPv4-UNDERLAY-PEERS
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             peer_group: IPv4-UNDERLAY-PEERS
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerMD5Auth

Verifies the MD5 authentication and state of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates that the BGP session is in `Established` state.
3. Confirms that MD5 authentication is enabled for the peer.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All peers are in `Established` state.
  - MD5 authentication is enabled for all peers.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A peer’s session state is not `Established`.
  - MD5 authentication is not enabled for a peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerMD5Auth:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>           - peer_address: 172.30.11.5
>             vrf: default
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerMPCaps

Verifies the multiprotocol capabilities of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. For each specified capability:

   - Validates that the capability is present in the peer configuration.
   - Confirms that the capability is advertised, received, and enabled.
3. When strict mode is enabled (`strict: true`):

   - Verifies that only the specified capabilities are configured.
   - Ensures an exact match between configured and expected capabilities.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All specified capabilities are present and properly negotiated.
  - In strict mode, only the specified capabilities are configured.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A specified capability is not found.
  - A capability is not properly negotiated (not advertised, received, or enabled).
  - In strict mode, additional or missing capabilities are detected.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerMPCaps:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             strict: False
>             capabilities:
>               - ipv4 labeled-Unicast
>               - ipv4MplsVpn
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             strict: False
>             capabilities:
>               - ipv4 labeled-Unicast
>               - ipv4MplsVpn
>           # RFC5549
>           - interface: Ethernet1
>             vrf: default
>             strict: False
>             capabilities:
>               - ipv4 labeled-Unicast
>               - ipv4MplsVpn
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerRouteLimit

Verifies maximum routes and warning limit for BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Confirms the maximum routes and maximum routes warning limit, if provided, match the expected value.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - The maximum routes/maximum routes warning limit match the expected value for a peer.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - The maximum routes/maximum routes warning limit do not match the expected value for a peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerRouteLimit:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             maximum_routes: 12000
>             warning_limit: 10000
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             maximum_routes: 12000
>             warning_limit: 10000
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             maximum_routes: 12000
>             warning_limit: 10000
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerRouteRefreshCap

Verifies the route refresh capabilities of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates that the route refresh capability is present in the peer configuration.
3. Confirms that the capability is advertised, received, and enabled.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - The route refresh capability is present in each peer configuration.
  - The capability is properly negotiated (advertised, received, and enabled) for all peers.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - The route refresh capability is not present for a peer.
  - The capability is not properly negotiated (not advertised, received, or enabled) for any peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerRouteRefreshCap:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerSession

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the session state of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Verifies that the BGP session is `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
3. Ensures that both input and output TCP message queues are empty. Can be disabled by setting `check_tcp_queues` input flag to `False`.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All peers sessions state are `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
  - All peers have empty TCP message queues if `check_tcp_queues` is `True` (default).
  - All peers are established for specified minimum duration.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A peer’s session state is not `Established` or if specified, has not remained established for at least the duration specified by the `minimum_established_time`.
  - A peer has non-empty TCP message queues (input or output) when `check_tcp_queues` is `True`.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerSession:
>         minimum_established_time: 10000
>         check_tcp_queues: false
>         bgp_peers:
>           - peer_address: 10.1.0.1
>             vrf: default
>           - peer_address: 10.1.0.2
>             vrf: default
>           - peer_address: 10.1.255.2
>             vrf: DEV
>           - peer_address: 10.1.255.4
>             vrf: DEV
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: default
>           - interface: Vlan3499
>             vrf: PROD
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minimum_established_time` | `PositiveInt \| None` | Minimum established time (seconds) for all BGP sessions. | `None` |
| `check_tcp_queues` | `bool` | Flag to check if the TCP session queues are empty for all BGP peers. | `True` |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerSessionRibd

Verifies the session state of BGP peers.

Compatible with EOS operating in `ribd` routing protocol model.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Verifies that the BGP session is `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
3. Ensures that both input and output TCP message queues are empty. Can be disabled by setting `check_tcp_queues` input flag to `False`.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All peers sessions state are `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
  - All peers have empty TCP message queues if `check_tcp_queues` is `True` (default).
  - All peers are established for specified minimum duration.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A peer’s session state is not `Established` or if specified, has not remained established for at least the duration specified by the `minimum_established_time`.
  - A peer has non-empty TCP message queues (input or output) when `check_tcp_queues` is `True`.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerSessionRibd:
>         minimum_established_time: 10000
>         check_tcp_queues: false
>         bgp_peers:
>           - peer_address: 10.1.0.1
>             vrf: default
>           - peer_address: 10.1.255.4
>             vrf: DEV
>           - peer_address: fd00:dc:1::1
>             vrf: default
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minimum_established_time` | `PositiveInt \| None` | Minimum established time (seconds) for all the BGP sessions. | `None` |
| `check_tcp_queues` | `bool` | Flag to check if the TCP session queues are empty for all BGP peers. Defaults to \`True\`. | `True` |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeerTtlMultiHops

Verifies BGP TTL and max-ttl-hops count for BGP peers.

This test performs the following checks for each specified BGP peer:

1. Verifies the specified BGP peer exists in the BGP configuration.
2. Verifies the TTL and max-ttl-hops attribute matches the expected value.

**Expected Results**

- Success: The test will pass if all specified peers exist with TTL and max-ttl-hops attributes matching the expected values.
- Failure: If any of the following occur:

  - A specified BGP peer is not found.
  - A TTL or max-ttl-hops attribute doesn’t match the expected value for any peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerTtlMultiHops:
>         bgp_peers:
>             - peer_address: 172.30.11.1
>               vrf: default
>               ttl: 3
>               max_ttl_hops: 3
>             - peer_address: 172.30.11.2
>               vrf: test
>               ttl: 30
>               max_ttl_hops: 30
>             - peer_address: fd00:dc:1::1
>               vrf: default
>               ttl: 30
>               max_ttl_hops: 30
>             # RFC5549
>             - interface: Ethernet1
>               vrf: MGMT
>               ttl: 30
>               max_ttl_hops: 30
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of peer(s). | *\-* |

### VerifyBGPPeerUpdateErrors

Verifies BGP update error counters of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates the BGP update error counters:

   - If specific update error counters are provided, checks only those counters.
   - If no update error counters are provided, checks all available counters.
   - Confirms that all checked counters have a value of zero.

Note: For “disabledAfiSafi” error counter field, checking that it’s not “None” versus 0.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All specified update error counters (or all counters if none specified) are zero.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - Any checked update error counters has a non-zero value.
  - A specified update error counters does not exist.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeerUpdateErrors:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             update_errors:
>               - inUpdErrWithdraw
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             update_errors:
>               - inUpdErrWithdraw
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             update_errors:
>               - inUpdErrWithdraw
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBGPPeersHealth

Verifies the health of BGP peers for given address families.

This test performs the following checks for each specified address family:

1. Validates that the VRF is configured.
2. Checks if there are any peers for the given AFI/SAFI.
3. For each relevant peer:

   - Verifies that the BGP session is `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
   - Confirms that the AFI/SAFI state is `negotiated`.
   - Checks that both input and output TCP message queues are empty. Can be disabled by setting `check_tcp_queues` to `False`.

**Expected Results**

- Success: If all checks pass for all specified address families and their peers.
- Failure: If any of the following occur:

  - The specified VRF is not configured.
  - No peers are found for a given AFI/SAFI.
  - A peer’s session state is not `Established` or if specified, has not remained established for at least the duration specified by the `minimum_established_time`.
  - The AFI/SAFI state is not ‘negotiated’ for any peer.
  - Any TCP message queue (input or output) is not empty when `check_tcp_queues` is `True` (default).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeersHealth:
>         minimum_established_time: 10000
>         address_families:
>           - afi: "evpn"
>           - afi: "ipv4"
>             safi: "unicast"
>             vrf: "default"
>           - afi: "ipv6"
>             safi: "unicast"
>             vrf: "DEV"
>             check_tcp_queues: false
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minimum_established_time` | `PositiveInt \| None` | Minimum established time (seconds) for all the BGP sessions. | `None` |
| `address_families` | `list[BgpAddressFamily]` | List of BGP address families. | *\-* |

### VerifyBGPPeersHealthRibd

Verifies the health of all the BGP peers.

Compatible with EOS operating in `ribd` routing protocol model.

This test performs the following checks for all BGP IPv4 peers:

1. Verifies that the BGP session is in the `Established` state.
2. Checks that both input and output TCP message queues are empty. Can be disabled by setting `check_tcp_queues` input flag to `False`.

**Expected Results**

- Success: If all checks pass for all BGP IPv4 peers.
- Failure: If any of the following occur:

  - Any BGP session is not in the `Established` state.
  - Any TCP message queue (input or output) is not empty when `check_tcp_queues` is `True` (default).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPPeersHealthRibd:
>         check_tcp_queues: True
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `check_tcp_queues` | `bool` | Flag to check if the TCP session queues are empty for all BGP peers. Defaults to \`True\`. | `True` |

### VerifyBGPRedistribution

Verifies BGP redistribution.

This test performs the following checks for each specified VRF in the BGP instance:

1. Ensures that the expected address-family is configured on the device.
2. Confirms that the redistributed route protocol, include leaked and route map match the expected values.

**Expected Results**

- Success: If all of the following conditions are met:

  - The expected address-family is configured on the device.
  - The redistributed route protocol, include leaked and route map align with the expected values for the route.
- Failure: If any of the following occur:

  - The expected address-family is not configured on device.
  - The redistributed route protocol, include leaked or route map does not match the expected values.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPRedistribution:
>         vrfs:
>           - vrf: default
>             address_families:
>               - afi_safi: ipv4multicast
>                 redistributed_routes:
>                   - proto: Connected
>                     include_leaked: True
>                     route_map: RM-CONN-2-BGP
>                   - proto: IS-IS
>                     include_leaked: True
>                     route_map: RM-CONN-2-BGP
>               - afi_safi: IPv6 Unicast
>                 redistributed_routes:
>                   - proto: User # Converted to EOS SDK
>                     route_map: RM-CONN-2-BGP
>                   - proto: Static
>                     include_leaked: True
>                     route_map: RM-CONN-2-BGP
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrfs` | `list[BgpVrf]` | List of VRFs in the BGP instance. | *\-* |

### VerifyBGPRouteECMP

Verifies BGP IPv4 route ECMP paths.

This test performs the following checks for each specified BGP route entry:

1. Route exists in BGP table.
2. First path is a valid and active ECMP head.
3. Correct number of valid ECMP contributors follow the head path.
4. Route is installed in RIB with same amount of next-hops.

**Expected Results**

- Success: The test will pass if all specified routes exist in both BGP and RIB tables with correct amount of ECMP paths.
- Failure: The test will fail if:

  - A specified route is not found in BGP table.
  - A valid and active ECMP head is not found.
  - ECMP contributors count does not match the expected value.
  - Route is not installed in RIB table.
  - BGP and RIB nexthops count do not match.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPRouteECMP:
>         route_entries:
>             - prefix: 10.100.0.128/31
>               vrf: default
>               ecmp_count: 2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `route_entries` | `list[BgpRoute]` | List of BGP IPv4 route(s). | *\-* |

### VerifyBGPRoutePaths

Verifies BGP IPv4 route paths.

This test performs the following checks for each specified BGP route entry:

1. Verifies the specified BGP route exists in the routing table.
2. For each expected paths:

   - Verifies a path with matching next-hop exists.
   - Verifies the path’s origin attribute matches the expected value.

**Expected Results**

- Success: The test will pass if all specified routes exist with paths matching the expected next-hops and origin attributes.
- Failure: The test will fail if:

  - A specified BGP route is not found.
  - A path with specified next-hop is not found.
  - A path’s origin attribute doesn’t match the expected value.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPRoutePaths:
>         route_entries:
>             - prefix: 10.100.0.128/31
>               vrf: default
>               paths:
>                 - nexthop: 10.100.0.10
>                   origin: Igp
>                 - nexthop: 10.100.4.5
>                   origin: Incomplete
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `route_entries` | `list[BgpRoute]` | List of BGP IPv4 route(s). | *\-* |

### VerifyBGPSpecificPeers

Verifies the health of specific BGP peer(s) for given address families.

This test performs the following checks for each specified address family and peer:

1. Confirms that the specified VRF is configured.
2. For each specified peer:

   - Verifies that the peer is found in the BGP configuration.
   - Verifies that the BGP session is `Established` and, if specified, has remained established for at least the duration given by `minimum_established_time`.
   - Confirms that the AFI/SAFI state is `negotiated`.
   - Ensures that both input and output TCP message queues are empty. Can be disabled by setting `check_tcp_queues` to `False`.

**Expected Results**

- Success: If all checks pass for all specified peers in all address families.
- Failure: If any of the following occur:

  - The specified VRF is not configured.
  - A specified peer is not found in the BGP configuration.
  - A peer’s session state is not `Established` or if specified, has not remained established for at least the duration specified by the `minimum_established_time`.
  - The AFI/SAFI state is not `negotiated` for a peer.
  - Any TCP message queue (input or output) is not empty for a peer when `check_tcp_queues` is `True` (default).

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPSpecificPeers:
>         minimum_established_time: 10000
>         address_families:
>           - afi: "evpn"
>             peers:
>               - 10.1.0.1
>               - 10.1.0.2
>           - afi: "ipv4"
>             safi: "unicast"
>             peers:
>               - 10.1.254.1
>               - 10.1.255.0
>               - 10.1.255.2
>               - 10.1.255.4
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minimum_established_time` | `PositiveInt \| None` | Minimum established time (seconds) for all the BGP sessions. | `None` |
| `address_families` | `list[BgpAddressFamily]` | List of BGP address families. | *\-* |

### VerifyBGPTimers

Verifies the timers of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Confirms the BGP session hold time/keepalive timers match the expected value.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - The hold time/keepalive timers match the expected value for each peer.
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - The hold time/keepalive timers do not match the expected value for a peer.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBGPTimers:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             hold_time: 180
>             keep_alive_time: 60
>           - peer_address: 172.30.11.5
>             vrf: default
>             hold_time: 180
>             keep_alive_time: 60
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             hold_time: 180
>             keep_alive_time: 60
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             hold_time: 180
>             keep_alive_time: 60
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyBgpRouteMaps

Verifies BGP inbound and outbound route-maps of BGP peers.

This test performs the following checks for each specified peer:

1. Verifies that the peer is found in its VRF in the BGP configuration.
2. Validates the correct BGP route maps are applied in the correct direction (inbound or outbound).

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified peers are found in the BGP configuration.
  - All specified peers has correct BGP route maps are applied in the correct direction (inbound or outbound).
- Failure: If any of the following occur:

  - A specified peer is not found in the BGP configuration.
  - A incorrect or missing route map in either the inbound or outbound direction.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyBgpRouteMaps:
>         bgp_peers:
>           - peer_address: 172.30.11.1
>             vrf: default
>             inbound_route_map: RM-MLAG-PEER-IN
>             outbound_route_map: RM-MLAG-PEER-OUT
>           - peer_address: fd00:dc:1::1
>             vrf: default
>             inbound_route_map: RM-MLAG-PEER-IN
>             outbound_route_map: RM-MLAG-PEER-OUT
>           # RFC5549
>           - interface: Ethernet1
>             vrf: MGMT
>             inbound_route_map: RM-MLAG-PEER-IN
>             outbound_route_map: RM-MLAG-PEER-OUT
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bgp_peers` | `list[BgpPeer]` | List of BGP peers. | *\-* |

### VerifyEVPNType2Route

Verifies the EVPN Type-2 routes for a given IPv4 or MAC address and VNI.

This test performs the following checks for each specified VXLAN endpoint:

1. Verifies that the endpoint exists in the BGP EVPN table.
2. Confirms that at least one EVPN Type-2 route with a valid and active path exists.

**Expected Results**

- Success: If all of the following conditions are met:

  - All specified VXLAN endpoints are found in the BGP EVPN table.
  - Each endpoint has at least one EVPN Type-2 route with a valid and active path.
- Failure: If any of the following occur:

  - A VXLAN endpoint is not found in the BGP EVPN table.
  - No EVPN Type-2 route with a valid and active path exists for an endpoint.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   bgp:
>     - VerifyEVPNType2Route:
>         vxlan_endpoints:
>           - address: 192.168.20.102
>             vni: 10020
>           - address: aac1.ab5d.b41e
>             vni: 10010
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vxlan_endpoints` | `list[VxlanEndpoint]` | List of VXLAN endpoints to verify. | *\-* |

### Input models

### AFI\_SAFI\_MAPPINGS (module-attribute)

```
AFI_SAFI_MAPPINGS = {'v4u': 'IPv4 Unicast', 'v4m': 'IPv4 Multicast', 'v6u': 'IPv6 Unicast', 'v6m': 'IPv6 Multicast'}
```

Dictionary mapping AFI/SAFI to EOS key representation for BGP redistributed route protocol.

### IPV4\_MULTICAST\_SUPPORTED\_PROTO (module-attribute)

```
IPV4_MULTICAST_SUPPORTED_PROTO = ['AttachedHost', 'Connected', 'IS-IS', 'OSPF Internal', 'OSPF External', 'OSPF Nssa-External', 'OSPFv3 Internal', 'OSPFv3 External', 'OSPFv3 Nssa-External', 'Static']
```

List of BGP redistributed route protocol, supported for IPv4 multicast address family.

### IPV6\_MULTICAST\_SUPPORTED\_PROTO (module-attribute)

```
IPV6_MULTICAST_SUPPORTED_PROTO = [proto for proto in IPV4_MULTICAST_SUPPORTED_PROTO if proto != 'AttachedHost']
```

List of BGP redistributed route protocol, supported for IPv6 multicast address family.

### AddressFamilyConfig

Model representing a BGP address family configuration.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `afi_safi` | `RedistributedAfiSafi` | AFI/SAFI abbreviation per EOS. | *\-* |
| `redistributed_routes` | `list[RedistributedRouteConfig]` | List of redistributed route configuration. | *\-* |

#### validate\_afi\_safi\_supported\_routes

```
validate_afi_safi_supported_routes() -> Self
```

Validate each address family supported redistributed protocol.

Following table shows the supported redistributed routes for each address family.

| IPv4 Unicast | IPv6 Unicast | IPv4 Multicast | IPv6 Multicast |
| --- | --- | --- | --- |
| AttachedHost | AttachedHost | AttachedHost | Connected |
| Bgp | Bgp | Connected | IS-IS |
| Connected | Connected | IS-IS | OSPF Internal |
| Dynamic | DHCP | OSPF Internal | OSPF External |
| IS-IS | Dynamic | OSPF External | OSPF Nssa-External |
| OSPF Internal | IS-IS | OSPF Nssa-External | OSPFv3 Internal |
| OSPF External | OSPFv3 Internal | OSPFv3 Internal | OSPFv3 External |
| OSPF Nssa-External | OSPFv3 External | OSPFv3 External | OSPFv3 Nssa-External |
| OSPFv3 Internal | OSPFv3 Nssa-External | OSPFv3 Nssa-External | Static |
| OSPFv3 External | Static | Static |  |
| OSPFv3 Nssa-External | User |  |  |
| RIP |  |  |  |
| Static |  |  |  |
| User |  |  |  |

### BgpAddressFamily

Model for a BGP address family.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `afi` | `Afi` | BGP Address Family Identifier (AFI). | *\-* |
| `safi` | `Safi \| None` | BGP Subsequent Address Family Identifier (SAFI). Required when \`afi\` is \`ipv4\` or \`ipv6\`. | `None` |
| `vrf` | `str` | Optional VRF when \`afi\` is \`ipv4\` or \`ipv6\`. Defaults to \`default\`. If the input \`afi\` is NOT \`ipv4\` or \`ipv6\` (e.g. \`evpn\`, \`vpn-ipv4\`, etc.), the \`vrf\` must be \`default\`. These AFIs operate at a global level and do not use the VRF concept in the same way as IPv4/IPv6. | `'default'` |
| `num_peers` | `PositiveInt \| None` | Number of expected established BGP peers with negotiated AFI/SAFI. Required field in the \`VerifyBGPPeerCount\` test. | `None` |
| `peers` | `list[IPv4Address \| IPv6Address] \| None` | List of expected IPv4/IPv6 BGP peers supporting the AFI/SAFI. Required field in the \`VerifyBGPSpecificPeers\` test. | `None` |
| `check_tcp_queues` | `bool` | Flag to check if the TCP session queues are empty for a BGP peer. Defaults to \`True\`. Can be disabled in the \`VerifyBGPPeersHealth\` and \`VerifyBGPSpecificPeers\` tests. | `True` |
| `check_peer_state` | `bool` | Flag to check if the peers are established with negotiated AFI/SAFI. Defaults to \`False\`. Can be enabled in the \`VerifyBGPPeerCount\` tests. | `False` |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate the inputs provided to the BgpAddressFamily class.

If `afi` is either `ipv4` or `ipv6`, `safi` must be provided.

If `afi` is not `ipv4` or `ipv6`, `safi` must NOT be provided and `vrf` must be `default`.

### BgpNeighbor

Alias for the BgpPeer model to maintain backward compatibility.

When initialised, it will emit a deprecation warning and call the BgpPeer model.

TODO: Remove this class in ANTA v2.0.0.

### BgpPeer

Model for a BGP peer.

Supports IPv4, IPv6 and IPv6 link-local neighbors.

Also supports RFC5549 by providing the interface to be used for session establishment.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `peer_address` | `IPv4Address \| IPv6Address \| None` | IP address of the BGP peer. Optional only if using \`interface\` for BGP RFC5549. | `None` |
| `interface` | `Interface \| None` | Interface to be used for BGP RFC5549 session establishment. | `None` |
| `vrf` | `str` | VRF for the BGP peer. | `'default'` |
| `description` | `str \| None` | Optional metadata describing the BGP peer or RFC5549 interface. Used for reporting. | `None` |
| `peer_group` | `str \| None` | Peer group of the BGP peer. Required field in the \`VerifyBGPPeerGroup\` test. | `None` |
| `advertised_routes` | `list[IPv4Network \| IPv6Network] \| None` | List of advertised routes in CIDR format. Required field in the \`VerifyBGPExchangedRoutes\` test. | `None` |
| `received_routes` | `list[IPv4Network \| IPv6Network] \| None` | List of received routes in CIDR format. Required field in the \`VerifyBGPExchangedRoutes\` test. | `None` |
| `capabilities` | `list[MultiProtocolCaps] \| None` | List of BGP multiprotocol capabilities. Required field in the \`VerifyBGPPeerMPCaps\`, \`VerifyBGPNlriAcceptance\` tests. | `None` |
| `strict` | `bool` | If True, requires exact match of the provided BGP multiprotocol capabilities. Optional field in the \`VerifyBGPPeerMPCaps\` test. | `False` |
| `hold_time` | `int \| None` | BGP hold time in seconds. Required field in the \`VerifyBGPTimers\` test. | `Field(default=None, ge=3, le=7200)` |
| `keep_alive_time` | `int \| None` | BGP keepalive time in seconds. Required field in the \`VerifyBGPTimers\` test. | `Field(default=None, ge=0, le=3600)` |
| `drop_stats` | `list[BgpDropStats] \| None` | List of drop statistics to be verified. Optional field in the \`VerifyBGPPeerDropStats\` test. If not provided, the test will verifies all drop statistics. | `None` |
| `update_errors` | `list[BgpUpdateError] \| None` | List of update error counters to be verified. Optional field in the \`VerifyBGPPeerUpdateErrors\` test. If not provided, the test will verifies all the update error counters. | `None` |
| `inbound_route_map` | `str \| None` | Inbound route map applied to the peer. Optional field in the \`VerifyBgpRouteMaps\` test. If not provided, \`outbound\_route\_map\` must be provided. | `None` |
| `outbound_route_map` | `str \| None` | Outbound route map applied to the peer. Optional field in the \`VerifyBgpRouteMaps\` test. If not provided, \`inbound\_route\_map\` must be provided. | `None` |
| `maximum_routes` | `int \| None` | The maximum allowable number of BGP routes. \`0\` means unlimited. Required field in the \`VerifyBGPPeerRouteLimit\` test. | `Field(default=None, ge=0, le=4294967294)` |
| `warning_limit` | `int \| None` | The warning limit for the maximum routes. \`0\` means no warning. Optional field in the \`VerifyBGPPeerRouteLimit\` test. If not provided, the test will not verify the warning limit. | `Field(default=None, ge=0, le=4294967294)` |
| `ttl` | `int \| None` | The Time-To-Live (TTL). Required field in the \`VerifyBGPPeerTtlMultiHops\` test. | `Field(default=None, ge=1, le=255)` |
| `max_ttl_hops` | `int \| None` | The Max TTL hops. Required field in the \`VerifyBGPPeerTtlMultiHops\` test. | `Field(default=None, ge=1, le=255)` |
| `advertised_communities` | `list[BgpCommunity]` | List of advertised communities to be verified. Optional field in the \`VerifyBGPAdvCommunities\` test. If not provided, the test will verify that all communities are advertised. | `Field(default=['standard', 'extended', 'large'])` |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate the inputs provided to the BgpPeer class.

Either `peer_address` or `interface` must be provided, not both.

### BgpRoute

Model representing BGP routes.

Only IPv4 prefixes are supported for now.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `prefix` | `IPv4Network` | The IPv4 network address. | *\-* |
| `vrf` | `str` | Optional VRF for the BGP peer. Defaults to \`default\`. | `'default'` |
| `paths` | `list[BgpRoutePath] \| None` | A list of paths for the BGP route. Required field in the \`VerifyBGPRoutePaths\` test. | `None` |
| `ecmp_count` | `int \| None` | The expected number of ECMP paths for the BGP route. Required field in the \`VerifyBGPRouteECMP\` test. | `None` |

### BgpRoutePath

Model representing a BGP route path.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `nexthop` | `IPv4Address` | The next-hop IPv4 address for the path. | *\-* |
| `origin` | `Literal['Igp', 'Egp', 'Incomplete']` | The BGP origin attribute of the route. | *\-* |

### BgpVrf

Model representing a VRF in a BGP instance.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrf` | `str` | VRF context. | `'default'` |
| `address_families` | `list[AddressFamilyConfig]` | List of address family configuration. | *\-* |

### RedistributedRouteConfig

Model representing a BGP redistributed route configuration.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `proto` | `RedistributedProtocol` | The redistributed protocol. | *\-* |
| `include_leaked` | `bool` | Flag to include leaked routes of the redistributed protocol while redistributing. | `False` |
| `route_map` | `str \| None` | Optional route map applied to the redistribution. | `None` |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate that ‘include\_leaked’ is not set when the redistributed protocol is AttachedHost, User, Dynamic, or RIP.

### VxlanEndpoint

Model for a VXLAN endpoint.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `address` | `IPv4Address \| MacAddress` | IPv4 or MAC address of the VXLAN endpoint. | *\-* |
| `vni` | `Vni` | VNI of the VXLAN endpoint. | *\-* |
