## VerifyAcctConsoleMethods

Verifies the AAA accounting console method lists for different accounting types (system, exec, commands, dot1x).

**Expected Results**

- Success: The test will pass if the provided AAA accounting console method list is matching in the configured accounting types.
- Failure: The test will fail if the provided AAA accounting console method list is NOT matching in the configured accounting types.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyAcctConsoleMethods:
>       methods:
>         - local
>         - none
>         - logging
>       types:
>         - system
>         - exec
>         - commands
>         - dot1x
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `methods` | `list[AAAAuthMethod]` | List of expected AAA accounting console methods. | *\-* |
| `types` | `set[Literal['commands', 'exec', 'system', 'dot1x']]` | List of accounting console types to verify. | *\-* |

## VerifyAcctDefaultMethods

Verifies the AAA accounting default method lists for different accounting types (system, exec, commands, dot1x).

**Expected Results**

- Success: The test will pass if the provided AAA accounting default method list is matching in the configured accounting types.
- Failure: The test will fail if the provided AAA accounting default method list is NOT matching in the configured accounting types.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyAcctDefaultMethods:
>       methods:
>         - local
>         - none
>         - logging
>       types:
>         - system
>         - exec
>         - commands
>         - dot1x
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `methods` | `list[AAAAuthMethod]` | List of expected AAA accounting methods. | *\-* |
| `types` | `set[Literal['commands', 'exec', 'system', 'dot1x']]` | List of accounting types to verify. | *\-* |

## VerifyAuthenMethods

Verifies the AAA authentication method lists for different authentication types (login, enable, dot1x).

> [!WARNING]
>
> This test expects all method lists for a selected authentication type to use the same configured methods. For example, when `login` is selected, every method list under `loginAuthenMethods` must match the expected methods. This means the test cannot validate different expected methods per method-list name.

**Expected Results**

- Success: The test will pass if the provided AAA authentication method list is matching in the configured authentication types.
- Failure: The test will fail if the provided AAA authentication method list is NOT matching in the configured authentication types. It will also fail if `login` is selected and its console method list is absent while `require_console_method` is `True`.

> [!NOTE]
>
> **Notes**
>
> - For backward compatibility, `require_console_method` defaults to `True`: the test fails when `login` is selected and no explicit console method list is returned. This list is named `login` before EOS 4.36 and `console` starting with EOS 4.36. Set `require_console_method: false` to allow EOS to use the default login method list without an explicit console list. All returned method lists are still checked.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyAuthenMethods:
>       methods:
>         - local
>         - none
>         - logging
>       types:
>         - login
>         - enable
>         - dot1x
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `methods` | `list[AAAAuthMethod]` | List of expected AAA authentication methods. | *\-* |
| `types` | `set[Literal['login', 'enable', 'dot1x']]` | List of authentication types to verify. | *\-* |
| `require_console_method` | `bool` | Require an explicit console method list when verifying login authentication. Defaults to \`True\` for backward compatibility. Set to \`False\` to allow EOS to use the default login method list without an explicit \`login\` (before EOS 4.36) or \`console\` (EOS 4.36 and later) list. All returned method lists are still checked. | `True` |

## VerifyAuthzMethods

Verifies the AAA authorization method lists for different authorization types (commands, exec).

**Expected Results**

- Success: The test will pass if the provided AAA authorization method list is matching in the configured authorization types.
- Failure: The test will fail if the provided AAA authorization method list is NOT matching in the configured authorization types.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyAuthzMethods:
>       methods:
>         - local
>         - none
>         - logging
>       types:
>         - commands
>         - exec
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `methods` | `list[AAAAuthMethod]` | List of expected AAA authorization methods. | *\-* |
| `types` | `set[Literal['commands', 'exec']]` | List of authorization types to verify. | *\-* |

## VerifyTacacsServerGroups

Verifies if the provided TACACS server group(s) are configured.

**Expected Results**

- Success: The test will pass if the provided TACACS server group(s) are configured.
- Failure: The test will fail if one or all the provided TACACS server group(s) are NOT configured.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyTacacsServerGroups:
>       groups:
>         - TACACS-GROUP1
>         - TACACS-GROUP2
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `groups` | `list[str]` | List of TACACS server groups. | *\-* |

## VerifyTacacsServers

Verifies TACACS servers are configured for a specified VRF.

**Expected Results**

- Success: The test will pass if the provided TACACS servers are configured in the specified VRF.
- Failure: The test will fail if the provided TACACS servers are NOT configured in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyTacacsServers:
>       servers:
>         - 10.10.10.21
>         - 10.10.10.22
>       vrf: MGMT
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `servers` | `list[IPv4Address]` | List of TACACS servers. | *\-* |
| `vrf` | `str` | The name of the VRF to transport TACACS messages. Defaults to \`default\`. | `'default'` |

## VerifyTacacsSourceIntf

Verifies TACACS source-interface for a specified VRF.

**Expected Results**

- Success: The test will pass if the provided TACACS source-interface is configured in the specified VRF.
- Failure: The test will fail if the provided TACACS source-interface is NOT configured in the specified VRF.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.aaa:
>   - VerifyTacacsSourceIntf:
>       intf: Management0
>       vrf: MGMT
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `intf` | `str` | Source-interface to use as source IP of TACACS messages. | *\-* |
| `vrf` | `str` | The name of the VRF to transport TACACS messages. Defaults to \`default\`. | `'default'` |
