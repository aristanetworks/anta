## VerifyIGMPSnoopingGlobal

Verifies the IGMP snooping global status.

**Expected Results**

- Success: The test will pass if the IGMP snooping global status matches the expected status.
- Failure: The test will fail if the IGMP snooping global status does not match the expected status.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.multicast:
>   - VerifyIGMPSnoopingGlobal:
>       enabled: True
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `enabled` | `bool` | Whether global IGMP snopping must be enabled (True) or disabled (False). | *\-* |

## VerifyIGMPSnoopingVlans

Verifies the IGMP snooping status for the provided VLANs.

**Expected Results**

- Success: The test will pass if the IGMP snooping status matches the expected status for the provided VLANs.
- Failure: The test will fail if the IGMP snooping status does not match the expected status for the provided VLANs.

> [!NOTE]
>
> **Examples**
>
> ```
> anta.tests.multicast:
>   - VerifyIGMPSnoopingVlans:
>       vlans:
>         10: False
>         12: False
> ```

### Inputs

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vlans` | `dict[VlanId, bool]` | Dictionary with VLAN ID and whether IGMP snooping must be enabled (True) or disabled (False). | *\-* |
