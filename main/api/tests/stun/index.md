### Tests

### VerifyStunClient

![Static Badge](<https://img.shields.io/badge/DEPRECATED-yellow?style=flat&amp;logoSize=auto>) ![Static Badge](<https://img.shields.io/badge/REMOVAL-v2.0.0-grey?style=flat&amp;logoSize=auto&amp;labelColor=red>)  
**Replaced with:** `VerifyStunClientTranslation`

(Deprecated) Verifies the translation for a source address on a STUN client.

Alias for the VerifyStunClientTranslation test to maintain backward compatibility. When initialized, it will emit a deprecation warning and call the VerifyStunClientTranslation test.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stun:
>   - VerifyStunClient:
>       stun_clients:
>         - source_address: 172.18.3.2
>           public_address: 172.18.3.21
>           source_port: 4500
>           public_port: 6006
> ```

### VerifyStunClientTranslation

Verifies the translation for a source address on a STUN client.

This test performs the following checks for each specified address family:

1. Validates that there is a translation for the source address on the STUN client.
2. If public IP and port details are provided, validates their correctness against the configuration.

**Expected Results**

- Success: If all of the following conditions are met:

  - The test will pass if the source address translation is present.
  - If public IP and port details are provided, they must also match the translation information.
- Failure: If any of the following occur:

  - There is no translation for the source address on the STUN client.
  - The public IP or port details, if specified, are incorrect.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stun:
>   - VerifyStunClientTranslation:
>       stun_clients:
>         - source_address: 172.18.3.2
>           public_address: 172.18.3.21
>           source_port: 4500
>           public_port: 6006
>         - source_address: 100.64.3.2
>           public_address: 100.64.3.21
>           source_port: 4500
>           public_port: 6006
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `stun_clients` | `list[StunClientTranslation]` | List of STUN clients. | *\-* |

### VerifyStunServer

Verifies the STUN server status is enabled and running.

**Expected Results**

- Success: The test will pass if the STUN server status is enabled and running.
- Failure: The test will fail if the STUN server is disabled or not running.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.stun:
>   - VerifyStunServer:
> ```

### Input models

### StunClientTranslation

STUN (Session Traversal Utilities for NAT) model represents the configuration of an IPv4-based client translations.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_address` | `IPv4Address` | The IPv4 address of the STUN client | *\-* |
| `source_port` | `Port` | The port number used by the STUN client for communication. Defaults to 4500. | `4500` |
| `public_address` | `IPv4Address \| None` | The public-facing IPv4 address of the STUN client, discovered via the STUN server. | `None` |
| `public_port` | `Port \| None` | The public-facing port number of the STUN client, discovered via the STUN server. | `None` |
