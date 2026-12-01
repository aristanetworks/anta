### Tests

### VerifyAPIHttpStatus

Verifies if eAPI HTTP server is disabled globally.

**Expected Results**

- Success: The test will pass if eAPI HTTP server is disabled globally.
- Failure: The test will fail if eAPI HTTP server is NOT disabled globally.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyAPIHttpStatus:
> ```

### VerifyAPIHttpsSSL

Verifies if the eAPI has a valid SSL profile.

**Expected Results**

- Success: The test will pass if the eAPI HTTPS server SSL profile is configured and valid.
- Failure: The test will fail if the eAPI HTTPS server SSL profile is NOT configured, misconfigured or invalid.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyAPIHttpsSSL:
>       profile: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `profile` | `str` | SSL profile to verify. | *\-* |

### VerifyAPIIPv4Acl

Verifies if eAPI has the right number IPv4 ACL(s) configured for a specified VRF.

**Expected Results**

- Success: The test will pass if eAPI has the provided number of IPv4 ACL(s) in the specified VRF.
- Failure: The test will fail if eAPI has not the right number of IPv4 ACL(s) in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyAPIIPv4Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv4 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for eAPI. Defaults to \`default\` VRF. | `'default'` |

### VerifyAPIIPv6Acl

Verifies if eAPI has the right number IPv6 ACL(s) configured for a specified VRF.

**Expected Results**

- Success: The test will pass if eAPI has the provided number of IPv6 ACL(s) in the specified VRF.
- Failure: The test will fail if eAPI has not the right number of IPv6 ACL(s) in the specified VRF.
- Skipped: The test will be skipped if the number of IPv6 ACL(s) or VRF parameter is not provided.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyAPIIPv6Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv6 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for eAPI. Defaults to \`default\` VRF. | `'default'` |

### VerifyAPISSLCertificate

Verifies the eAPI SSL certificate expiry, common subject name, encryption algorithm and key size.

This test performs the following checks for each certificate:

1. Validates that the certificate is not expired and meets the configured expiry threshold.
2. Validates that the certificate Common Name matches the expected one.
3. Ensures the certificate uses the specified encryption algorithm.
4. Verifies the certificate key matches the expected key size.

**Expected Results**

- Success: If all of the following occur:

  - The certificate’s expiry date exceeds the configured threshold.
  - The certificate’s Common Name matches the input configuration.
  - The encryption algorithm used by the certificate is as expected.
  - The key size of the certificate matches the input configuration.
- Failure: If any of the following occur:

  - The certificate is expired or set to expire within the defined threshold.
  - The certificate’s common name does not match the expected input.
  - The encryption algorithm is incorrect.
  - The key size does not match the expected input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyAPISSLCertificate:
>       certificates:
>         - certificate_name: ARISTA_SIGNING_CA.crt
>           expiry_threshold: 30
>           common_name: AristaIT-ICA ECDSA Issuing Cert Authority
>           encryption_algorithm: ECDSA
>           key_size: 256
>         - certificate_name: ARISTA_ROOT_CA.crt
>           expiry_threshold: 30
>           common_name: Arista Networks Internal IT Root Cert Authority
>           encryption_algorithm: RSA
>           key_size: 4096
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `certificates` | `list[APISSLCertificate]` | List of API SSL certificates. | *\-* |

### VerifyBannerLogin

Verifies the login banner of a device.

PyYAML does not preserve leading spaces so the recommendation is to use the following syntax: `|2+` to indicate where the banner starts and to preserve any new line at the end.

**Expected Results**

- Success: The test will pass if the login banner matches the provided input.
- Failure: The test will fail if the login banner does not match the provided input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyBannerLogin:
>       login_banner: |2+
>         # Copyright (c) 2023-2024 Arista Networks, Inc.
>         # Use of this source code is governed by the Apache License 2.0
>         # that can be found in the LICENSE file.
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `login_banner` | `str` | Expected login banner of the device. | *\-* |

### VerifyBannerMotd

Verifies the motd banner of a device.

PyYAML does not preserve leading spaces so the recommendation is to use the following syntax: `|2+` to indicate where the banner starts and to preserve any new line at the end.

**Expected Results**

- Success: The test will pass if the motd banner matches the provided input.
- Failure: The test will fail if the motd banner does not match the provided input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyBannerMotd:
>       motd_banner: |2+
>         # Copyright (c) 2023-2024 Arista Networks, Inc.
>         # Use of this source code is governed by the Apache License 2.0
>         # that can be found in the LICENSE file.
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `motd_banner` | `str` | Expected motd banner of the device. | *\-* |

### VerifyHardwareEntropy

Verifies hardware entropy generation is enabled on device.

**Expected Results**

- Success: The test will pass if hardware entropy generation is enabled.
- Failure: The test will fail if hardware entropy generation is not enabled.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyHardwareEntropy:
> ```

### VerifyIPSecConnHealth

Verifies all IPv4 security connections.

**Expected Results**

- Success: The test will pass if all the IPv4 security connections are established in all vrf.
- Failure: The test will fail if IPv4 security is not configured or any of IPv4 security connections are not established in any vrf.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyIPSecConnHealth:
> ```

### VerifyIPv4ACL

Verifies the configuration of IPv4 ACLs.

This test performs the following checks for each IPv4 ACL:

1. Validates that the IPv4 ACL is properly configured.
2. Validates that the sequence entries in the ACL are correctly ordered.

**Expected Results**

- Success: If all of the following occur:

  - Any IPv4 ACL entry is not configured.
  - The sequency entries are correctly configured.
- Failure: If any of the following occur:

  - The IPv4 ACL is not configured.
  - The any IPv4 ACL entry is not configured.
  - The action for any entry does not match the expected input.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyIPv4ACL:
>       ipv4_access_lists:
>         - name: default-control-plane-acl
>           entries:
>             - sequence: 10
>               action: permit icmp any any
>             - sequence: 20
>               action: permit ip any any tracked
>             - sequence: 30
>               action: permit udp any any eq bfd ttl eq 255
>         - name: LabTest
>           entries:
>             - sequence: 10
>               action: permit icmp any any
>             - sequence: 20
>               action: permit tcp any any range 5900 5910
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ipv4_access_lists` | `list[ACL]` | List of IPv4 ACLs to verify. | *\-* |
| `IPv4ACL` | `type[ACL]` | To maintain backward compatibility. | `ACL` |

### VerifySSHFIPSRestrictions

Verifies that FIPS restrictions are enabled in management SSH.

**Expected Results**

- Success: The test will pass if FIPS restrictions are enabled.
- Failure: The test will fail if FIPS restrictions are not enabled.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifySSHFIPSRestrictions:
> ```

### VerifySSHIPv4Acl

Verifies if the SSHD agent has the right number IPv4 ACL(s) configured for a specified VRF.

**Expected Results**

- Success: The test will pass if the SSHD agent has the provided number of IPv4 ACL(s) in the specified VRF.
- Failure: The test will fail if the SSHD agent has not the right number of IPv4 ACL(s) in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifySSHIPv4Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv4 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for the SSHD agent. Defaults to \`default\` VRF. | `'default'` |

### VerifySSHIPv6Acl

Verifies if the SSHD agent has the right number IPv6 ACL(s) configured for a specified VRF.

**Expected Results**

- Success: The test will pass if the SSHD agent has the provided number of IPv6 ACL(s) in the specified VRF.
- Failure: The test will fail if the SSHD agent has not the right number of IPv6 ACL(s) in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifySSHIPv6Acl:
>       number: 3
>       vrf: default
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `number` | `PositiveInteger` | The number of expected IPv6 ACL(s). | *\-* |
| `vrf` | `str` | The name of the VRF in which to check for the SSHD agent. Defaults to \`default\` VRF. | `'default'` |

### VerifySSHStatus

Verifies if the SSHD agent is disabled in the default VRF.

**Expected Results**

- Success: The test will pass if the SSHD agent is disabled in the default VRF.
- Failure: The test will fail if the SSHD agent is NOT disabled in the default VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifySSHStatus:
> ```

### VerifySpecificIPSecConn

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>)

Verifies the IPv4 security connections.

This test performs the following checks for each peer:

1. Validates that the VRF is configured.
2. Checks for the presence of IPv4 security connections for the specified peer.
3. For each relevant peer:

   - If source and destination addresses are provided, verifies the security connection for the specific path exists and is `Established`.
   - If no addresses are provided, verifies that all security connections associated with the peer are `Established`.

**Expected Results**

- Success: If all checks pass for all specified IPv4 security connections.
- Failure: If any of the following occur:

  - No IPv4 security connections are found for the peer
  - The security connection is not established for the specified path or any of the peer connections is not established when no path is specified.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifySpecificIPSecConn:
>       ip_security_connections:
>         - peer: 10.255.0.1
>         - peer: 10.255.0.2
>           vrf: default
>           connections:
>             - source_address: 100.64.3.2
>               destination_address: 100.64.2.2
>             - source_address: 172.18.3.2
>               destination_address: 172.18.2.2
> ```

#### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ip_security_connections` | `list[IPSecPeer]` | List of IP4v security peers. | *\-* |
| `IPSecPeers` | `type[IPSecPeers]` | To maintain backward compatibility. | `IPSecPeers` |

### VerifyTelnetStatus

Verifies if Telnet is disabled in the default VRF.

**Expected Results**

- Success: The test will pass if Telnet is disabled in the default VRF.
- Failure: The test will fail if Telnet is NOT disabled in the default VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.security:
>   - VerifyTelnetStatus:
> ```

### Input models

### ACL

Model for an Access Control List (ACL).

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Name of the ACL. | *\-* |
| `entries` | `list[ACLEntry]` | List of the ACL entries. | *\-* |
| `IPv4ACLEntry` | `type[ACLEntry]` | To maintain backward compatibility. | `ACLEntry` |

### ACLEntry

Model for an Access Control List (ACL) entry.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `sequence` | `int` | Sequence number of the ACL entry, used to define the order of processing. Must be between 1 and 4294967295. | `Field(ge=1, le=4294967295)` |
| `action` | `str` | Action of the ACL entry. Example: \`deny ip any any\`. | *\-* |

### APISSLCertificate

Model for an API SSL certificate.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `certificate_name` | `str` | The name of the certificate to be verified. | *\-* |
| `expiry_threshold` | `int` | The expiry threshold of the certificate in days. | *\-* |
| `common_name` | `str` | The Common Name of the certificate. | *\-* |
| `encryption_algorithm` | `EncryptionAlgorithm` | The encryption algorithm used by the certificate. | *\-* |
| `key_size` | `RsaKeySize \| EcdsaKeySize` | The key size (in bits) of the encryption algorithm. | *\-* |

#### validate\_inputs

```
validate_inputs() -> Self
```

Validate the key size provided to the APISSLCertificates class.

If encryption\_algorithm is RSA then key\_size should be in {2048, 3072, 4096}.

If encryption\_algorithm is ECDSA then key\_size should be in {256, 384, 521}.

### IPSecConn

Details of an IPv4 security connection for a peer.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_address` | `IPv4Address` | The IPv4 address of the source in the security connection. | *\-* |
| `destination_address` | `IPv4Address` | The IPv4 address of the destination in the security connection. | *\-* |

### IPSecPeer

IPSec (Internet Protocol Security) model represents the details of an IPv4 security peer.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `peer` | `IPv4Address` | The IPv4 address of the security peer. | *\-* |
| `description` | `str \| None` | Optional metadata describing the IPSec peer. Used for reporting. | `None` |
| `vrf` | `str` | VRF context. Defaults to \`default\`. | `'default'` |
| `connections` | `list[IPSecConn] \| None` | A list of IPv4 security connections associated with the peer. Defaults to None. | `None` |

### IPSecPeers

Alias for the IPSecPeers model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the IPSecPeer model.

TODO: Remove this class in ANTA v2.0.0.

### IPv4ACL

Alias for the ACL model to maintain backward compatibility.

When initialized, it will emit a deprecation warning and call the ACL model.

TODO: Remove this class in ANTA v2.0.0.
