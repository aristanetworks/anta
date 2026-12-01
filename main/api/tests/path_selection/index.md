### Tests

### VerifyPathsHealth

Verifies the path and telemetry state of all paths under router path-selection.

The expected states are ‘IPsec established’, ‘Resolved’ for path and ‘active’ for telemetry.

**Expected Results**

- Success: The test will pass if all path states under router path-selection are either ‘IPsec established’ or ‘Resolved’ and their telemetry state as ‘active’.
- Failure: The test will fail if router path-selection is not configured or if any path state is not ‘IPsec established’ or ‘Resolved’, or the telemetry state is ‘inactive’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.path_selection:
>   - VerifyPathsHealth:
> ```

### VerifySpecificPath

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the DPS path and telemetry state of an IPv4 peer.

This test performs the following checks:

1. Verifies that the specified peer is configured.
2. Verifies that the specified path group is found.
3. For each specified DPS path:

   - Verifies that the expected source and destination address matches the expected.
   - Verifies that the state is `ipsecEstablished` or `routeResolved`.
   - Verifies that the telemetry state is `active`.

**Expected Results**

- Success: The test will pass if the path state under router path-selection is either ‘IPsecEstablished’ or ‘Resolved’ and telemetry state as ‘active’.
- Failure: The test will fail if router path selection or the peer is not configured or if the path state is not ‘IPsec established’ or ‘Resolved’, or the telemetry state is ‘inactive’.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.path_selection:
>   - VerifySpecificPath:
>       paths:
>         - peer: 10.255.0.1
>           path_group: internet
>           source_address: 100.64.3.2
>           destination_address: 100.64.1.2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `paths` | `list[DpsPath]` | List of router paths to verify. | *\-* |
| `RouterPath` | `type[DpsPath]` | To maintain backward compatibility. | `DpsPath` |

### Input models

### DpsPath

Model for a list of DPS path entries.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `peer` | `IPv4Address` | Static peer IPv4 address. | *\-* |
| `description` | `str \| None` | Optional metadata describing the DPS path. Used for reporting. | `None` |
| `path_group` | `str` | Router path group name. | *\-* |
| `source_address` | `IPv4Address` | Source IPv4 address of path. | *\-* |
| `destination_address` | `IPv4Address` | Destination IPv4 address of path. | *\-* |
