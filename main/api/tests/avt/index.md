### Tests

### VerifyAVTPathHealth

Verifies the status of all Adaptive Virtual Topology (AVT) paths for all VRFs.

**Expected Results**

- Success: The test will pass if all AVT paths for all VRFs are active and valid.
- Failure: The test will fail if the AVT path is not configured or if any AVT path under any VRF is either inactive or invalid.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.avt:
>   - VerifyAVTPathHealth:
> ```

### VerifyAVTRole

Verifies the Adaptive Virtual Topology (AVT) role of a device.

**Expected Results**

- Success: The test will pass if the AVT role of the device matches the expected role.
- Failure: The test will fail if the AVT is not configured or if the AVT role does not match the expected role.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.avt:
>   - VerifyAVTRole:
>       role: edge
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `str` | Expected AVT role of the device. | *\-* |

### VerifyAVTSpecificPath

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the Adaptive Virtual Topology (AVT) path.

This test performs the following checks for each specified AVT path:

1. Confirming that the AVT paths are associated with the specified VRF.
2. Verifying that each AVT path is active and valid.
3. Ensuring that the AVT path matches the specified type (direct/multihop) if provided.

**Expected Results**

- Success: The test will pass if all of the following conditions are met:

  - All AVT paths for the specified VRF are active, valid, and match the specified path type (direct/multihop), if provided.
  - If multiple paths are configured, the test will pass only if all paths meet these criteria.
- Failure: The test will fail if any of the following conditions are met:

  - No AVT paths are configured for the specified VRF.
  - Any configured path is inactive, invalid, or does not match the specified type.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.avt:
>   - VerifyAVTSpecificPath:
>       avt_paths:
>         - avt_name: CONTROL-PLANE-PROFILE
>           vrf: default
>           destination: 10.101.255.2
>           next_hop: 10.101.255.1
>           path_type: direct
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `avt_paths` | `list[AVTPath]` | List of AVT paths to verify. | *\-* |
| `AVTPaths` | `type[AVTPath]` | To maintain backward compatibility. | `AVTPath` |

### Input models

### AVTPath

AVT (Adaptive Virtual Topology) model representing path details and associated information.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vrf` | `str` | VRF context. Defaults to \`default\`. | `'default'` |
| `avt_name` | `str` | The name of the Adaptive Virtual Topology (AVT). | *\-* |
| `description` | `str \| None` | Optional metadata describing the AVT path. Used for reporting. | `None` |
| `destination` | `IPv4Address` | The IPv4 address of the destination peer in the AVT. | *\-* |
| `next_hop` | `IPv4Address` | The IPv4 address of the next hop used to reach the AVT peer. | *\-* |
| `path_type` | `str \| None` | Specifies the type of path for the AVT. If not specified, both types 'direct' and 'multihop' are considered. | `None` |
