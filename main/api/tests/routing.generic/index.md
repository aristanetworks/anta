### Tests

### VerifyIPv4RouteNextHops

Verifies the next-hops of the IPv4 prefixes.

This test performs the following checks for each IPv4 prefix:

1. Verifies the specified IPv4 route exists in the routing table.
2. For each specified next-hop:

   - Verifies a path with matching next-hop exists.
   - Supports `strict: True` to verify that routes must be learned exclusively via the exact next-hops specified.

**Expected Results**

- Success: The test will pass if routes exist with paths matching the expected next-hops.
- Failure: The test will fail if:

  - A route entry is not found for given IPv4 prefixes.
  - A path with specified next-hop is not found.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyIPv4RouteNextHops:
>         route_entries:
>             - prefix: 10.10.0.1/32
>               vrf: default
>               strict: false
>               nexthops:
>                 - 10.100.0.8
>                 - 10.100.0.10
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `route_entries` | `list[IPv4RouteEntry]` | List of IPv4 route(s). | *\-* |

### VerifyIPv4RoutePresencePerPrefix

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&logoSize=auto>)

Verifies that the provided IPv4 prefixes are present in the routing table.

> [!NOTE]
>
> This test performs the same verifications as `VerifyIPv4RoutePresencePerVRF` but is more efficient for devices with large routing tables.

> [!TIP]
>
> The optimal test depends on the routing table size and number of prefixes to verify. Benchmark both to find the best fit.

**Expected Results**

- Success: If all the specified IPv4 prefixes are found.
- Failure: If any specified IPv4 prefix is not found in the routing table.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyIPv4RoutePresencePerPrefix:
>         route_entries:
>           - prefix: 10.10.0.1/32
>             vrf: default
>           - prefix: 10.100.0.12/31
>             vrf: MGMT
>           - prefix: 10.100.1.5/32
>             vrf: data
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `route_entries` | `list[IPv4RouteEntry]` | List of IPv4 route entries to verify. | *\-* |

### VerifyIPv4RoutePresencePerVRF

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&logoSize=auto>)

Verifies that the provided IPv4 prefixes are present in the routing table.

> [!NOTE]
>
> This test performs the same verifications as `VerifyIPv4RoutePresencePerPrefix` but is more efficient for devices with small routing tables.

> [!TIP]
>
> The optimal test depends on the routing table size and number of prefixes to verify. Benchmark both to find the best fit.

**Expected Results**

- Success: If all the specified IPv4 prefixes are found.
- Failure: If any specified IPv4 prefixes is not found in the routing table.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyIPv4RoutePresencePerVRF:
>         route_entries:
>           - prefix: 10.10.0.1/32
>             vrf: default
>           - prefix: 10.100.0.12/31
>             vrf: MGMT
>           - prefix: 10.100.1.5/32
>             vrf: data
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `route_entries` | `list[IPv4RouteEntry]` | List of IPv4 route entries to verify. | *\-* |

### VerifyIPv4RouteType

Verifies the route-type of the IPv4 prefixes.

This test performs the following checks for each IPv4 route:

1. Verifies that the specified VRF is configured.
2. Verifies that the specified IPv4 route exists in the configuration.
3. Verifies that the specified IPv4 route is of the expected type.

**Expected Results**

- Success: If all of the following conditions are met:

  - All the specified VRFs are configured.
  - All the specified IPv4 routes are found.
  - All the specified IPv4 routes are of the expected type.
- Failure: If any of the following occur:

  - A specified VRF is not configured.
  - A specified IPv4 route is not found.
  - Any specified IPv4 route is not of the expected type.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyIPv4RouteType:
>         routes_entries:
>           - prefix: 10.10.0.1/32
>             vrf: default
>             route_type: eBGP
>           - prefix: 10.100.0.12/31
>             vrf: default
>             route_type: connected
>           - prefix: 10.100.1.5/32
>             vrf: default
>             route_type: iBGP
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `routes_entries` | `list[IPv4RouteEntry]` | List of IPv4 route(s). | *\-* |

### VerifyRouteMapSanity

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&logoSize=auto>)

Verifies there are no route-map config-sanity inconsistencies.

**Expected Results**

- Success: The test will pass if the command reports no route-map configuration sanity issues.
- Failure: The test will fail if any route-map is included in the configuration sanity output.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyRouteMapSanity:
> ```

### VerifyRoutingProtocolModel

Verifies the configured routing protocol model.

**Expected Results**

- Success: The test will pass if the configured routing protocol model is the one we expect.
- Failure: The test will fail if the configured routing protocol model is not the one we expect.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyRoutingProtocolModel:
>         model: multi-agent
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `model` | `Literal['multi-agent', 'ribd']` | Expected routing protocol model. Defaults to \`multi-agent\`. | `'multi-agent'` |

### VerifyRoutingStatus

Verifies the routing status for IPv4/IPv6 unicast, multicast, and IPv6 interfaces (RFC5549).

**Expected Results**

- Success: The test will pass if the routing status is correct.
- Failure: The test will fail if the routing status doesn’t match the expected configuration.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyRoutingStatus:
>        ipv4_unicast: True
>        ipv6_unicast: True
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ipv4_unicast` | `bool` | IPv4 unicast routing status. | `False` |
| `ipv6_unicast` | `bool` | IPv6 unicast routing status. | `False` |
| `ipv4_multicast` | `bool` | IPv4 multicast routing status. | `False` |
| `ipv6_multicast` | `bool` | IPv6 multicast routing status. | `False` |
| `ipv6_interfaces` | `bool` | IPv6 interface forwarding status. | `False` |

### VerifyRoutingTableEntry

![Static Badge](<https://img.shields.io/badge/DEPRECATED-yellow?style=flat&logoSize=auto>) ![Static Badge](<https://img.shields.io/badge/REMOVAL-v2.0.0-grey?style=flat&logoSize=auto&labelColor=red>)  
**Replaced with:** `VerifyIPv4RoutePresencePerPrefix`, `VerifyIPv4RoutePresencePerVRF`

(Deprecated) Verifies that the provided routes are present in the routing table of a specified VRF.

**Expected Results**

- Success: The test will pass if the provided routes are present in the routing table.
- Failure: The test will fail if one or many provided routes are missing from the routing table.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyRoutingTableEntry:
>         vrf: default
>         routes:
>           - 10.1.0.1
>           - 10.1.0.2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrf` | `str` | VRF context. Defaults to \`default\` VRF. | `'default'` |
| `routes` | `list[IPv4Address]` | List of routes to verify. | *\-* |
| `collect` | `Literal['one', 'all']` | Route collect behavior: one=one route per command, all=all routes in vrf per command. Defaults to \`one\` | `'one'` |

### VerifyRoutingTableSize

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&logoSize=auto>)

Verifies the size of the IP routing table.

By default, verifies the total number of routes in the default VRF is between `minimum` and `maximum`. Additional VRFs and specific route sources (e.g. `bgp`, `ospf`) can be provided, with optional per-route source `minimum` and `maximum` overrides.

**Expected Results**

- Success: The test will pass if the routing table size of all route sources is between the provided minimum and maximum values.
- Failure: The test will fail if the routing table size of a route source is not between the provided minimum and maximum values, or a specified VRF is not configured on the device.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.routing:
>   generic:
>     - VerifyRoutingTableSize:
>         minimum: 2
>         maximum: 20
>     - VerifyRoutingTableSize:
>         minimum: 1
>         maximum: 100
>         vrfs:
>           - vrf: default
>           - vrf: MGMT
>             route_sources:
>               - source: static
>                 maximum: 10
>           - vrf: EVPN_TENANT_A
>             route_sources:
>               - source: bgp
>                 minimum: 200
>                 maximum: 1000
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `minimum` | `PositiveInteger` | Expected minimum number of routes. Inherited by \`vrfs\` entries that do not override it. | *\-* |
| `maximum` | `PositiveInteger` | Expected maximum number of routes. Inherited by \`vrfs\` entries that do not override it. | *\-* |
| `vrfs` | `list[RoutingTableSizeVRF] \| None` | List of VRFs to verify. If not provided, total routes in VRF \`default\` are verified. | `None` |

### Input models

### IPv4RouteEntry

Model for an IPv4 route entry.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `prefix` | `IPv4Network` | IPv4 prefix in CIDR notation. | *\-* |
| `vrf` | `str` | VRF context. | `'default'` |
| `description` | `str \| None` | Optional metadata describing the IPv4 route entry. Used for reporting. | `None` |
| `route_type` | `IPv4RouteType \| None` | Expected route type. Required field in the \`VerifyIPv4RouteType\` test. | `None` |
| `nexthops` | `list[IPv4Address] \| None` | A list of the next-hop IP addresses for the route. Required field in the \`VerifyIPv4RouteNextHops\` test. | `None` |
| `strict` | `bool` | If True, requires exact matching of provided nexthop(s). Can be enabled in \`VerifyIPv4RouteNextHops\` test. | `False` |

### IPv4Routes

Alias for the IPv4RouteEntry model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the IPv4RouteEntry model.

TODO: Remove this class in ANTA v2.0.0.

#### \_\_init\_\_

```
__init__(**data: Any) -> None
```

### RoutingTableSizeRouteSource

Model for a route source entry used in the `VerifyRoutingTableSize` test.

When used through `VerifyRoutingTableSize`, `minimum` and `maximum` are inherited from the test-level global values if not explicitly provided.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source` | `Literal['total_routes', 'bgp', 'ospf', 'ospfv3', 'isis', 'static', 'connected']` | Route source to verify. | `'total_routes'` |
| `minimum` | `PositiveInteger` | Expected minimum number of routes. | *\-* |
| `maximum` | `PositiveInteger` | Expected maximum number of routes. | *\-* |

#### check\_min\_max

```
check_min_max() -> Self
```

Validate that minimum is not greater than maximum.

### RoutingTableSizeVRF

Model for a VRF entry used in the `VerifyRoutingTableSize` test.

When used through `VerifyRoutingTableSize`, `route_sources` defaults to a single `total_routes` check if not explicitly provided.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrf` | `str` | VRF name. | `'default'` |
| `route_sources` | `list[RoutingTableSizeRouteSource]` | List of route sources to verify. | *\-* |

#### validate\_unique\_route\_sources

```
validate_unique_route_sources() -> Self
```

Validate that no duplicate route sources are defined within the same VRF.
