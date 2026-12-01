## anta.custom\_types

Module that provides predefined types for AntaTest.Input instances.

### AAAAuthMethod (module-attribute)

```
AAAAuthMethod = Annotated[str, AfterValidator(aaa_group_prefix)]
```

### Afi (module-attribute)

```
Afi = Literal['ipv4', 'ipv6', 'vpn-ipv4', 'vpn-ipv6', 'evpn', 'rt-membership', 'path-selection', 'link-state']
```

### BfdInterval (module-attribute)

```
BfdInterval = Annotated[int, Field(ge=50, le=60000)]
```

### BfdMultiplier (module-attribute)

```
BfdMultiplier = Annotated[int, Field(ge=3, le=50)]
```

### BfdProtocol (module-attribute)

```
BfdProtocol = Literal['bgp', 'isis', 'lag', 'ospf', 'ospfv3', 'pim', 'route-input', 'static-bfd', 'static-route', 'vrrp', 'vxlan']
```

### BgpCommunity (module-attribute)

```
BgpCommunity = Literal['standard', 'extended', 'large']
```

### BgpDropStats (module-attribute)

```
BgpDropStats = Literal['inDropAsloop', 'inDropClusterIdLoop', 'inDropMalformedMpbgp', 'inDropOrigId', 'inDropNhLocal', 'inDropNhAfV6', 'prefixDroppedMartianV4', 'prefixDroppedMaxRouteLimitViolatedV4', 'prefixDroppedMartianV6', 'prefixDroppedMaxRouteLimitViolatedV6', 'prefixLuDroppedV4', 'prefixLuDroppedMartianV4', 'prefixLuDroppedMaxRouteLimitViolatedV4', 'prefixLuDroppedV6', 'prefixLuDroppedMartianV6', 'prefixLuDroppedMaxRouteLimitViolatedV6', 'prefixEvpnDroppedUnsupportedRouteType', 'prefixBgpLsDroppedReceptionUnsupported', 'outDropV4LocalAddr', 'outDropV6LocalAddr', 'prefixVpnIpv4DroppedImportMatchFailure', 'prefixVpnIpv4DroppedMaxRouteLimitViolated', 'prefixVpnIpv6DroppedImportMatchFailure', 'prefixVpnIpv6DroppedMaxRouteLimitViolated', 'prefixEvpnDroppedImportMatchFailure', 'prefixEvpnDroppedMaxRouteLimitViolated', 'prefixRtMembershipDroppedLocalAsReject', 'prefixRtMembershipDroppedMaxRouteLimitViolated']
```

### BgpUpdateError (module-attribute)

```
BgpUpdateError = Literal['inUpdErrWithdraw', 'inUpdErrIgnore', 'inUpdErrDisableAfiSafi', 'disabledAfiSafi', 'lastUpdErrTime']
```

### DropPrecedence (module-attribute)

```
DropPrecedence = Literal['DP0', 'DP1', 'DP2']
```

### DynamicVlanSource (module-attribute)

```
DynamicVlanSource = Literal['dmf', 'dot1x', 'dynvtep', 'evpn', 'mlag', 'mlagsync', 'mvpn', 'swfwd', 'vccbfd']
```

### EcdsaKeySize (module-attribute)

```
EcdsaKeySize = Literal[256, 384, 512]
```

### EncryptionAlgorithm (module-attribute)

```
EncryptionAlgorithm = Literal['RSA', 'ECDSA']
```

### ErrDisableInterval (module-attribute)

```
ErrDisableInterval = Annotated[int, Field(ge=30, le=86400)]
```

### ErrDisableReasons (module-attribute)

```
ErrDisableReasons = Literal['acl', 'arp-inspection', 'bgp-session-tracking', 'bpduguard', 'dot1x', 'dot1x-coa', 'dot1x-session-replace', 'evpn-sa-mh', 'fabric-link-failure', 'fabric-link-flap', 'hitless-reload-down', 'lacp-no-portid', 'lacp-rate-limit', 'license-enforce', 'link-flap', 'mlagasu', 'mlagdualprimary', 'mlagissu', 'mlagmaintdown', 'no-internal-vlan', 'out-of-voqs', 'portchannelguard', 'portgroup-disabled', 'portsec', 'speed-misconfigured', 'storm-control', 'stp-no-portid', 'stuck-queue', 'tapagg', 'uplink-failure-detection', 'xcvr-misconfigured', 'xcvr-overheat', 'xcvr-power-unsupported', 'xcvr-unsupported']
```

### EthernetInterface (module-attribute)

```
EthernetInterface = Annotated[str, Field(pattern=REGEXP_ETHERNET_INTERFACE), BeforeValidator(interface_autocomplete), BeforeValidator(interface_case_sensitivity)]
```

### Hostname (module-attribute)

```
Hostname = Annotated[str, Field(pattern=REGEXP_TYPE_HOSTNAME)]
```

### IPv4RouteType (module-attribute)

```
IPv4RouteType = Annotated[Literal['connected', 'static', 'kernel', 'OSPF', 'OSPF inter area', 'OSPF external type 1', 'OSPF external type 2', 'OSPF NSSA external type 1', 'OSPF NSSA external type2', 'Other BGP Routes', 'iBGP', 'eBGP', 'RIP', 'IS-IS level 1', 'IS-IS level 2', 'OSPFv3', 'BGP Aggregate', 'OSPF Summary', 'Nexthop Group Static Route', 'VXLAN Control Service', 'Martian', 'DHCP client installed default route', 'Dynamic Policy Route', 'gRIBI', 'Route Cache Route', 'CBF Leaked Route', 'dropRoute'], AfterValidator(update_ipv4_route_type)]
```

### Interface (module-attribute)

```
Interface = Annotated[str, Field(pattern=REGEXP_TYPE_EOS_INTERFACE), BeforeValidator(interface_autocomplete), BeforeValidator(interface_case_sensitivity)]
```

### InterfaceType (module-attribute)

```
InterfaceType = Annotated[str, Field(pattern=REGEXP_EOS_INTERFACE_TYPE), BeforeValidator(interface_case_sensitivity)]
```

### LogSeverityLevel (module-attribute)

```
LogSeverityLevel = Literal['alerts', 'critical', 'debugging', 'emergencies', 'errors', 'informational', 'notifications', 'warnings']
```

### ManagementInterface (module-attribute)

```
ManagementInterface = Annotated[str, Field(pattern='^Management\\d+(?:/\\d+){0,2}$'), BeforeValidator(interface_case_sensitivity)]
```

### MlagPriority (module-attribute)

```
MlagPriority = Annotated[int, Field(ge=1, le=32767)]
```

### ModuleStatus (module-attribute)

```
ModuleStatus = Literal['failed', 'disabledUntilSystemUpgrade', 'ok', 'poweredOff', 'active', 'disabled', 'upgradingFpga', 'poweringOn', 'unknown', 'standby']
```

### MultiProtocolCaps (module-attribute)

```
MultiProtocolCaps = Annotated[Literal['dps', 'ipv4Unicast', 'ipv6Unicast', 'ipv4Multicast', 'ipv6Multicast', 'ipv4MplsLabels', 'ipv6MplsLabels', 'ipv4SrTe', 'ipv6SrTe', 'ipv4MplsVpn', 'ipv6MplsVpn', 'ipv4FlowSpec', 'ipv6FlowSpec', 'ipv4FlowSpecVpn', 'ipv6FlowSpecVpn', 'l2VpnVpls', 'l2VpnEvpn', 'linkState', 'rtMembership', 'ipv4Mvpn'], BeforeValidator(bgp_multiprotocol_capabilities_abbreviations)]
```

### NTPStratumLevel (module-attribute)

```
NTPStratumLevel = Annotated[int, Field(ge=0, le=16)]
```

### Percent (module-attribute)

```
Percent = Annotated[float, Field(ge=0.0, le=100.0)]
```

### Port (module-attribute)

```
Port = Annotated[int, Field(ge=1, le=65535)]
```

### PortChannelInterface (module-attribute)

```
PortChannelInterface = Annotated[str, Field(pattern=REGEXP_PORT_CHANNEL_INTERFACE), BeforeValidator(interface_autocomplete), BeforeValidator(interface_case_sensitivity)]
```

### PositiveInteger (module-attribute)

```
PositiveInteger = Annotated[int, Field(ge=0)]
```

### PowerSupplyFanStatus (module-attribute)

```
PowerSupplyFanStatus = Literal['failed', 'ok', 'unknownHwStatus', 'powerLoss', 'unsupported']
```

### PowerSupplyStatus (module-attribute)

```
PowerSupplyStatus = Literal['ok', 'unknown', 'powerLoss', 'failed']
```

### REGEXP\_EOS\_INTERFACE\_TYPE (module-attribute)

```
REGEXP_EOS_INTERFACE_TYPE = '^(Dps|Ethernet|Fabric|Loopback|Management|Port-Channel|Recirc-Channel|Tunnel|Vlan|Vxlan)$'
```

Match an EOS interface type like Ethernet or Loopback.

### REGEXP\_ETHERNET\_INTERFACE (module-attribute)

```
REGEXP_ETHERNET_INTERFACE = '^Ethernet\\d+(?:/\\d+){0,2}(?:\\.\\d+)?$'
```

Match Ethernet interfaces and subinterfaces like `Ethernet5` or `Ethernet1/1/5.100`.

### REGEXP\_INTERFACE\_ID (module-attribute)

```
REGEXP_INTERFACE_ID = '\\d+(\\/\\d+)*(\\.\\d+)?'
```

Match Interface ID lilke 1/1.1.

### REGEXP\_PATH\_MARKERS (module-attribute)

```
REGEXP_PATH_MARKERS = '[\\\\\\/\\s]'
```

Match directory path from string.

### REGEXP\_PORT\_CHANNEL\_INTERFACE (module-attribute)

```
REGEXP_PORT_CHANNEL_INTERFACE = '^Port-Channel\\d{1,6}(?:\\.\\d+)?$'
```

Match Port Channel interfaces and subinterfaces like `Port-Channel5` or `Port-Channel5.100`.

### REGEXP\_TYPE\_EOS\_INTERFACE (module-attribute)

```
REGEXP_TYPE_EOS_INTERFACE = '^(Dps|Ethernet|Fabric|Loopback|Management|Port-Channel|Recirc-Channel|Tunnel|Vlan|Vxlan)[0-9]+(\\/[0-9]+)*(\\.[0-9]+)?$'
```

Match EOS interface types like Ethernet1/1, Vlan1, Loopback1, etc.

### REGEXP\_TYPE\_HOSTNAME (module-attribute)

```
REGEXP_TYPE_HOSTNAME = '^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\\-]*[a-zA-Z0-9])\\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0-9\\-]*[A-Za-z0-9])$'
```

Match hostname like `my-hostname`, `my-hostname-1`, `my-hostname-1-2`.

### REGEXP\_TYPE\_VXLAN\_SRC\_INTERFACE (module-attribute)

```
REGEXP_TYPE_VXLAN_SRC_INTERFACE = '^(Dps1|Loopback(0|[1-9]\\d{0,2}|[1-7]\\d{3}|80[0-9]{2}|81[0-8]\\d|819[01]))$'
```

Match Vxlan source interface like Loopback10/Dps1.

### REGEX\_IPV4\_MULTICAST (module-attribute)

```
REGEX_IPV4_MULTICAST = 'ipv4[-_ ]?multicast$'
```

### REGEX\_IPV4\_UNICAST (module-attribute)

```
REGEX_IPV4_UNICAST = 'ipv4[-_ ]?unicast$'
```

### REGEX\_IPV6\_MULTICAST (module-attribute)

```
REGEX_IPV6_MULTICAST = 'ipv6[-_ ]?multicast$'
```

### REGEX\_IPV6\_UNICAST (module-attribute)

```
REGEX_IPV6_UNICAST = 'ipv6[-_ ]?unicast$'
```

### RedistributedAfiSafi (module-attribute)

```
RedistributedAfiSafi = Annotated[Literal['v4u', 'v4m', 'v6u', 'v6m'], BeforeValidator(bgp_redistributed_route_proto_abbreviations)]
```

### RedistributedProtocol (module-attribute)

```
RedistributedProtocol = Annotated[Literal['AttachedHost', 'Bgp', 'Connected', 'DHCP', 'Dynamic', 'IS-IS', 'OSPF Internal', 'OSPF External', 'OSPF Nssa-External', 'OSPFv3 Internal', 'OSPFv3 External', 'OSPFv3 Nssa-External', 'RIP', 'Static', 'User'], AfterValidator(update_bgp_redistributed_proto_user)]
```

### RegexString (module-attribute)

```
RegexString = Annotated[str, AfterValidator(validate_regex)]
```

### ReloadCause (module-attribute)

```
ReloadCause = Annotated[Literal['System reloaded due to Zero Touch Provisioning', 'Reload requested by the user.', 'Reload requested after FPGA upgrade', 'Hitless reload requested by the user.', 'USER', 'FPGA', 'ZTP', 'USER_HITLESS'], BeforeValidator(convert_reload_cause)]
```

### Revision (module-attribute)

```
Revision = Annotated[int, Field(ge=1, le=99)]
```

### RsaKeySize (module-attribute)

```
RsaKeySize = Literal[2048, 3072, 4096]
```

### Safi (module-attribute)

```
Safi = Literal['unicast', 'multicast', 'labeled-unicast', 'sr-te']
```

### SnmpEncryptionAlgorithm (module-attribute)

```
SnmpEncryptionAlgorithm = Literal['AES-128', 'AES-192', 'AES-256', 'DES']
```

### SnmpErrorCounter (module-attribute)

```
SnmpErrorCounter = Literal['inVersionErrs', 'inBadCommunityNames', 'inBadCommunityUses', 'inParseErrs', 'outTooBigErrs', 'outNoSuchNameErrs', 'outBadValueErrs', 'outGeneralErrs']
```

### SnmpHashingAlgorithm (module-attribute)

```
SnmpHashingAlgorithm = Literal['MD5', 'SHA', 'SHA-224', 'SHA-256', 'SHA-384', 'SHA-512']
```

### SnmpPdu (module-attribute)

```
SnmpPdu = Literal['inGetPdus', 'inGetNextPdus', 'inSetPdus', 'outGetResponsePdus', 'outTrapPdus']
```

### SnmpVersion (module-attribute)

```
SnmpVersion = Literal['v1', 'v2c', 'v3']
```

### SnmpVersionV3AuthType (module-attribute)

```
SnmpVersionV3AuthType = Annotated[Literal['auth', 'priv', 'noauth'], AfterValidator(snmp_v3_prefix)]
```

### VlanId (module-attribute)

```
VlanId = Annotated[int, Field(ge=0, le=4094)]
```

### Vni (module-attribute)

```
Vni = Annotated[int, Field(ge=1, le=16777215)]
```

### VxlanSrcIntf (module-attribute)

```
VxlanSrcIntf = Annotated[str, Field(pattern=REGEXP_TYPE_VXLAN_SRC_INTERFACE), BeforeValidator(interface_autocomplete), BeforeValidator(interface_case_sensitivity)]
```

### aaa\_group\_prefix

```
aaa_group_prefix(v: str) -> str
```

Prefix the AAA method with ‘group’ if it is known.

### bgp\_multiprotocol\_capabilities\_abbreviations

```
bgp_multiprotocol_capabilities_abbreviations(value: str) -> str
```

Abbreviations for different BGP multiprotocol capabilities.

Handles different separators (hyphen, underscore, space) and case sensitivity.

> [!NOTE]
>
> **Examples**
>
> ```
> >>> bgp_multiprotocol_capabilities_abbreviations("IPv4 Unicast")
> 'ipv4Unicast'
> >>> bgp_multiprotocol_capabilities_abbreviations("ipv4-Flow_Spec Vpn")
> 'ipv4FlowSpecVpn'
>  >>> bgp_multiprotocol_capabilities_abbreviations("ipv6_labeled-unicast")
> 'ipv6MplsLabels'
>  >>> bgp_multiprotocol_capabilities_abbreviations("ipv4_mpls_vpn")
> 'ipv4MplsVpn'
>  >>> bgp_multiprotocol_capabilities_abbreviations("ipv4 mpls labels")
> 'ipv4MplsLabels'
> >>> bgp_multiprotocol_capabilities_abbreviations("rt-membership")
> 'rtMembership'
>  >>> bgp_multiprotocol_capabilities_abbreviations("dynamic-path-selection")
> 'dps'
> ```

### bgp\_redistributed\_route\_proto\_abbreviations

```
bgp_redistributed_route_proto_abbreviations(value: str) -> str
```

Abbreviations for different BGP redistributed route protocols.

Handles different separators (hyphen, underscore, space) and case sensitivity.

> [!NOTE]
>
> **Examples**
>
> ```
> >>> bgp_redistributed_route_proto_abbreviations("IPv4 Unicast")
> 'v4u'
> >>> bgp_redistributed_route_proto_abbreviations("IPv4-multicast")
> 'v4m'
> >>> bgp_redistributed_route_proto_abbreviations("IPv6_multicast")
> 'v6m'
> >>> bgp_redistributed_route_proto_abbreviations("ipv6unicast")
> 'v6u'
> ```

### convert\_reload\_cause

```
convert_reload_cause(value: str) -> str
```

Convert a reload cause abbreviation into its full descriptive string.

> [!NOTE]
>
> **Examples**
>
> ```
> >>> convert_reload_cause("ZTP")
> 'System reloaded due to Zero Touch Provisioning'
> ```

### interface\_autocomplete

```
interface_autocomplete(v: str) -> str
```

Allow the user to only provide the beginning of an interface name.

Supported alias: - `et`, `eth` will be changed to `Ethernet` - `po` will be changed to `Port-Channel` - `lo` will be changed to `Loopback`

### interface\_case\_sensitivity

```
interface_case_sensitivity(v: str) -> str
```

Reformat interface name to match expected case sensitivity.

> [!NOTE]
>
> **Examples**
>
> - ethernet -\> Ethernet
> - vlan -\> Vlan
> - loopback -\> Loopback

### snmp\_v3\_prefix

```
snmp_v3_prefix(auth_type: Literal['auth', 'priv', 'noauth']) -> str
```

Prefix the SNMP authentication type with ‘v3’.

### update\_bgp\_redistributed\_proto\_user

```
update_bgp_redistributed_proto_user(value: str) -> str
```

Update BGP redistributed route `User` proto with EOS SDK.

> [!NOTE]
>
> **Examples**
>
> ```
> >>> update_bgp_redistributed_proto_user("User")
> 'EOS SDK'
> >>> update_bgp_redistributed_proto_user("Bgp")
> 'Bgp'
> >>> update_bgp_redistributed_proto_user("RIP")
> 'RIP'
> ```

### update\_ipv4\_route\_type

```
update_ipv4_route_type(value: str) -> str
```

Update an IPv4 route type CLI description into the eAPI JSON schema key.

> [!NOTE]
>
> **Examples**
>
> ```
> >>> update_ipv4_route_type("OSPF inter area"")
> 'ospfInterArea'
> >>> update_ipv4_route_type("BGP Aggregate")
> 'bgpAggregate'
> >>> update_ipv4_route_type("connected")
> 'connected'
> ```

### validate\_regex

```
validate_regex(value: str) -> str
```

Validate that the input value is a valid regex format.
