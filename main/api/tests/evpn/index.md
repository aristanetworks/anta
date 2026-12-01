### Tests

### VerifyEVPNSanity

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies there are no EVPN sanity-check inconsistencies.

**Expected Results**

- Success: The test will pass if all EVPN sanity checks report `ok`. When `warning_as_failure: false` (default), checks reporting `warn` also pass, with their details included as messages.
- Failure: The test will fail if any EVPN sanity check reports a status other than `ok` or `warn`, or reports `warn` when `warning_as_failure: true`.
- Skipped: The test will be skipped if no EVPN sanity checks are detected.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.evpn:
>   - VerifyEVPNSanity:
>       warning_as_failure: true
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `warning_as_failure` | `bool` | Treat checks reporting \`warn\` as failures. By default, these checks pass with warning messages. | `False` |

### VerifyEVPNType5Routes

Verifies EVPN Type-5 routes for given IP prefixes and VNIs.

It supports multiple levels of verification based on the provided input:

1. **Prefix/VNI only:** Verifies there is at least one ‘active’ and ‘valid’ path across all Route Distinguishers (RDs) learning the given prefix and VNI.
2. **Specific Routes (RD/Domain):** Verifies that routes matching the specified RDs and domains exist for the prefix/VNI. For each specified route, it checks if at least one of its paths is ‘active’ and ‘valid’.
3. **Specific Paths (Nexthop/Route Targets):** Verifies that specific paths exist within a specified route (RD/Domain). For each specified path criteria (nexthop and optional route targets), it finds all matching paths received from the peer and checks if at least one of these matching paths is ‘active’ and ‘valid’. The route targets check ensures all specified RTs are present in the path’s extended communities (subset check).

**Expected Results**

- Success:

  - If only prefix/VNI is provided: The prefix/VNI exists in the EVPN table and has at least one active and valid path across all RDs.
  - If specific routes are provided: All specified routes (by RD/Domain) are found, and each has at least one active and valid path (if paths are not specified for the route).
  - If specific paths are provided: All specified routes are found, and for each specified path criteria (nexthop/RTs), at least one matching path exists and is active and valid.
- Failure:

  - No EVPN Type-5 routes are found for the given prefix/VNI.
  - A specified route (RD/Domain) is not found.
  - No active and valid path is found when required (either globally for the prefix, per specified route, or per specified path criteria).
  - A specified path criteria (nexthop/RTs) does not match any received paths for the route.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.evpn:
>   - VerifyEVPNType5Routes:
>       prefixes:
>         # At least one active/valid path across all RDs
>         - address: 192.168.10.0/24
>           vni: 10
>         # Specific routes each has at least one active/valid path
>         - address: 192.168.20.0/24
>           vni: 20
>           routes:
>             - rd: "10.0.0.1:20"
>               domain: local
>             - rd: "10.0.0.2:20"
>               domain: remote
>         # At least one active/valid path matching the nexthop
>         - address: 192.168.30.0/24
>           vni: 30
>           routes:
>             - rd: "10.0.0.1:30"
>               domain: local
>               paths:
>                 - nexthop: 10.1.1.1
>         # At least one active/valid path matching nexthop and specific RTs
>         - address: 192.168.40.0/24
>           vni: 40
>           routes:
>             - rd: "10.0.0.1:40"
>               domain: local
>               paths:
>                 - nexthop: 10.1.1.1
>                   route_targets:
>                     - "40:40"
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `prefixes` | `list[EVPNType5Prefix]` | List of EVPN Type-5 prefixes to verify. | *\-* |

### Input models

### EVPNPath

Model for an EVPN Type-5 path for a route.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `nexthop` | `str` | Expected next-hop IPv4 or IPv6 address. Can be an empty string for local paths. | *\-* |
| `route_targets` | `list[str] \| None` | List of expected RTs following the \`ASN(asplain):nn\` or \`ASN(asdot):nn\` or \`IP-address:nn\` format. | `None` |

### EVPNRoute

Model for an EVPN Type-5 route for a prefix.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `rd` | `str` | Expected route distinguisher \`\<admin\>:\<local assignment\>\` of the route. | *\-* |
| `domain` | `Literal['local', 'remote']` | EVPN domain. Can be remote on gateway nodes in a multi-domain EVPN VXLAN fabric. | `'local'` |
| `paths` | `list[EVPNPath] \| None` | Specific paths to verify for this route. | `None` |

### EVPNType5Prefix

Model for an EVPN Type-5 prefix.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `address` | `IPv4Interface \| IPv6Interface` | IPv4 or IPv6 prefix address to verify. | *\-* |
| `vni` | `Vni` | VNI associated with the prefix. | *\-* |
| `routes` | `list[EVPNRoute] \| None` | Specific EVPN routes to verify for this prefix. | `None` |
