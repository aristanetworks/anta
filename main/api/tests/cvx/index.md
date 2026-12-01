### Tests

### VerifyActiveCVXConnections

Verifies the number of active CVX Connections.

**Expected Results**

- Success: The test will pass if number of connections is equal to the expected number of connections.
- Failure: The test will fail otherwise.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.cvx:
>   - VerifyActiveCVXConnections:
>       connections_count: 100
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `connections_count` | `PositiveInteger` | The expected number of active CVX Connections. | *\-* |

### VerifyCVXClusterStatus

Verifies the CVX Server Cluster status.

**Expected Results**

- Success: The test will pass if all of the following conditions is met:

  - CVX Enabled state is true
  - Cluster Mode is true
  - Role is either Master or Standby.
  - peer\_status matches defined state
- Failure: The test will fail if any of the success conditions is not met.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.cvx:
>   - VerifyCVXClusterStatus:
>       role: Master
>       peer_status:
>         - peer_name : cvx-red-2
>           registration_state: Registration complete
>         - peer_name: cvx-red-3
>           registration_state: Registration error
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `Literal['Master', 'Standby', 'Disconnected']` | Expected role of the CVX server in the cluster. | `'Master'` |
| `peer_status` | `list[CVXPeers]` | CVX peers and their expected registration states. | *\-* |

### VerifyManagementCVX

Verifies the management CVX global status.

**Expected Results**

- Success: The test will pass if the management CVX global status matches the expected status.
- Failure: The test will fail if the management CVX global status does not match the expected status.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.cvx:
>   - VerifyManagementCVX:
>       enabled: true
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `enabled` | `bool` | Whether management CVX must be enabled (True) or disabled (False). | *\-* |

### VerifyMcsClientMounts

Verify if all MCS client mounts are in mountStateMountComplete.

**Expected Results**

- Success: The test will pass if the MCS mount status on MCS Clients are mountStateMountComplete.
- Failure: The test will fail even if one switch’s MCS client mount status is not mountStateMountComplete.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.cvx:
> - VerifyMcsClientMounts:
> ```

### VerifyMcsServerMounts

Verify if all MCS server mounts are in a MountComplete state.

**Expected Results**

- Success: The test will pass if all the MCS mount status on MCS server are mountStateMountComplete.
- Failure: The test will fail even if any MCS server mount status is not mountStateMountComplete.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.cvx:
>
> - VerifyMcsServerMounts:
>     connections_count: 100
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `connections_count` | `int` | The expected number of active CVX Connections with mountStateMountComplete | *\-* |

#### validate\_mount\_states

```
validate_mount_states(mount: dict[str, Any], hostname: str) -> None
```

Validate the mount states of a given mount.

### Input models

### CVXPeers

Model for a CVX Cluster Peer.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `peer_name` | `Hostname` | The CVX Peer used communicate with a CVX server. | *\-* |
| `registration_state` | `Literal['Connecting', 'Connected', 'Registration error', 'Registration complete', 'Unexpected peer state']` | The CVX registration state. | `'Registration complete'` |
