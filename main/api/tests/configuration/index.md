### Tests

## VerifyRunningConfig

![Atomic support badge](<https://img.shields.io/badge/Atomic result support-brightgreen?style=flat&amp;logoSize=auto>) ![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&amp;logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verifies the running-config against a set of rules.

This test supports exact, substring, and regex matching with optional numeric threshold comparisons. See the examples below for the full range of supported use cases.

**Expected Results**

- Success: The test will pass if all rules pass validation.
- Failure: The test will fail if any rule does not pass validation.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.configuration:
>   - VerifyRunningConfig:
>       rules:
>
>         # ━━━ TOP-LEVEL COMMANDS ━━━
>         # When section is omitted, entries are checked against top-level
>         # commands of the running-config.
>
>         # exact (default mode) — command must exist verbatim
>         - entries:
>             - match: "aaa authorization exec default local"
>               description: "AAA authorization"
>
>         # exact + absent — command must NOT exist
>         - entries:
>             - match: "enable password"
>               absent: true
>               description: "No static enable password"
>
>         # contains — at least one command must contain this substring
>         - entries:
>             - match: "ntp server"
>               mode: contains
>               description: "NTP server configured"
>
>         # contains + absent — no command may contain this substring
>         - entries:
>             - match: "snmp-server community"
>               mode: contains
>               absent: true
>               description: "No SNMP community strings"
>
>         # regex — at least one command must match this pattern
>         - entries:
>             - match: "logging host \\S+"
>               mode: regex
>               description: "Remote syslog configured"
>
>         # regex + absent — no command may match this pattern
>         - entries:
>             - match: "username .* secret 0 "
>               mode: regex
>               absent: true
>               description: "No plaintext secrets"
>
>         # ━━━ SINGLE SECTION ━━━
>         # Target a specific running-config section. Each element uses exact key
>         # lookup first, falling back to a regex fullmatch.
>
>         # Multiple entries validated within the same section
>         - section: ["management api http-commands"]
>           entries:
>             - match: "no shutdown"
>               description: "eAPI enabled"
>             - match: "protocol http"
>               mode: contains
>               absent: true
>               description: "No plaintext HTTP"
>
>         # ━━━ THRESHOLD CHECKS ━━━
>         # Compare a captured numeric value against a bound.
>         # Requires mode: regex with a capture group.
>
>         # ge — captured value must be >= threshold
>         - section: ["interface Ethernet1"]
>           entries:
>             - match: "mtu (\\d+)"
>               mode: regex
>               description: "Uplink MTU"
>               threshold:
>                 value: 1500
>                 operator: ge
>
>         # eq — captured value must equal threshold (default operator)
>         - section: ["router bgp \\d+"]
>           entries:
>             - match: "graceful-restart restart-time (\\d+)"
>               mode: regex
>               description: "BGP graceful-restart timer"
>               threshold:
>                 value: 300
>                 operator: eq
>
>         # le — captured value must be <= threshold
>         - section: ["router bgp \\d+"]
>           entries:
>             - match: "maximum-paths (\\d+)"
>               mode: regex
>               description: "BGP ECMP paths"
>               threshold:
>                 value: 4
>                 operator: le
>
>         # ━━━ NESTED SECTIONS ━━━
>         # Navigate multiple nested sections of the running-config.
>
>         - section: ["management api http-commands", "vrf MGMT"]
>           entries:
>             - match: "no shutdown"
>               description: "eAPI enabled in MGMT VRF"
>
>         - section: ["router bgp \\d+", "address-family evpn"]
>           entries:
>             - match: "neighbor EVPN-OVERLAY-PEERS activate"
>
>         # ━━━ WILDCARD SECTIONS ━━━
>         # Regex patterns matching multiple sections. Each match
>         # produces its own independent atomic result.
>
>         # All Ethernet interfaces must have a description
>         - section: ["interface Ethernet\\d+"]
>           entries:
>             - match: "description"
>               mode: contains
>               description: "Ethernet description"
>
>         # All BGP VRFs must have a router-id
>         - section: ["router bgp \\d+", "vrf .*"]
>           entries:
>             - match: "router-id"
>               mode: contains
>               description: "BGP VRF router-id"
>
>         # Wildcard + threshold — fleet-wide MTU check
>         - section: ["interface Ethernet\\d+$"]
>           entries:
>             - match: "mtu (\\d+)"
>               mode: regex
>               description: "Global MTU policy"
>               threshold:
>                 value: 1500
>                 operator: ge
>
>         # ━━━ SECTION EXISTENCE CHECK ━━━
>         # Use entries: [] to verify a section exists without checking commands.
>
>         - section: ["router bgp \\d+"]
>           entries: []
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `rules` | `list[ConfigRule]` | List of rules to validate. Each rule defines an optional section scope and the entries to verify. | *\-* |

## VerifyRunningConfigDiffs

Verifies there is no difference between the running-config and the startup-config.

**Expected Results**

- Success: The test will pass if there is no difference between the running-config and the startup-config.
- Failure: The test will fail if there is a difference between the running-config and the startup-config.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.configuration:
>   - VerifyRunningConfigDiffs:
> ```

## VerifyRunningConfigLines

![Static Badge](<https://img.shields.io/badge/DEPRECATED-yellow?style=flat&amp;logoSize=auto>) ![Static Badge](<https://img.shields.io/badge/REMOVAL-v2.0.0-grey?style=flat&amp;logoSize=auto&amp;labelColor=red>)  
**Replaced with:** `VerifyRunningConfig`

Verifies the given regular expression patterns are present in the running-config.

> [!WARNING]
>
> Since this uses regular expression searches on the whole running-config, it can drastically impact performance and should only be used if no other test is available.
>
> If possible, try using another ANTA test that is more specific.

**Expected Results**

- Success: The test will pass if all the patterns are found in the running-config.
- Failure: The test will fail if any of the patterns are NOT found in the running-config.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.configuration:
>   - VerifyRunningConfigLines:
>       regex_patterns:
>         - "^enable password.*$"
>         - "bla bla"
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `regex_patterns` | `list[RegexString]` | List of regular expressions. | *\-* |

## VerifyZeroTouch

Verifies ZeroTouch is disabled.

**Expected Results**

- Success: The test will pass if ZeroTouch is disabled.
- Failure: The test will fail if ZeroTouch is enabled.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.configuration:
>   - VerifyZeroTouch:
> ```

### Input models

## ConfigEntry

A single check to validate within a resolved section or across top-level commands.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `description` | `str \| None` | Optional metadata describing the configuration entry. Used for reporting. | `None` |
| `match` | `str` | String or pattern to match against commands. For regex mode, standard regex syntax applies. | *\-* |
| `mode` | `Literal['exact', 'contains', 'regex']` | Match mode: \`exact\` (verbatim), \`contains\` (substring), or \`regex\` (pattern). | `'exact'` |
| `absent` | `bool` | When \`True\`, the match must NOT be found. | `False` |
| `threshold` | `Threshold \| None` | Optional numeric threshold for regex mode. The first capture group is compared against this bound. | `None` |

## ConfigRule

A rule targeting a scope in the running-config and the entries to validate within it.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `section` | `Annotated[list[Annotated[RegexString, Field(min_length=1)]], Field(min_length=1)] \| None` | Optional section path to scope into before validating. Each element matches by exact key, then \`re.fullmatch\` fallback. | `None` |
| `entries` | `list[ConfigEntry]` | Entries to validate within the resolved scope. | *\-* |

## Threshold

Numeric threshold for a regex-mode rule entry.

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `int` | The bound to compare the captured value against. | *\-* |
| `operator` | `Literal['le', 'ge', 'eq']` | Comparison operator. | `'eq'` |
