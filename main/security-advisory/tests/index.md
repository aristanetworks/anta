This page documents each security advisory test currently implemented in ANTA. See the [Security Advisory Tests Overview](<../tests-overview/index.md>) for the support matrix.

Each test’s expected results use the advisory assessment states described in [Security Advisory Reports](<../reports/index.md#interpret-results>). Standard ANTA test statuses map these states as follows: Not Affected and Mitigated are success, Affected and Inconclusive are failure, and Error is error.

## SA231

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0231.

**Expected Results**

- Not Affected: EOS is outside an issue’s scope or a necessary HTTP/HTTPS/TLS prerequisite is absent.
- Affected: Affected EOS satisfies an issue’s feature conditions without a verified applicable persistent hotfix.
- Mitigated: An applicable SA231 hotfix is installed without errors, present in storage, and enabled for boot.
- Error: Required EOS metadata, HTTP state, or applicable hotfix evidence cannot be determined reliably.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope, including CloudEOS, AWE, cEOS-lab, and vEOS-lab. Other products in the advisory are outside this test’s scope. Each of CVE-2026-123007, CVE-2026-123633, and CVE-2026-118899 receives its own atomic result.
>
> The HTTP/2 issues require an HTTP or HTTPS network listener and at least one service in the same VRF. Services are not limited to eAPI. The TLS issue requires a network HTTPS listener allowing TLSv1.3; it does not depend on the service name. Both checks use the observed running state, as specified by the advisory. Loopback-only HTTP and Unix sockets do not establish network exposure. An empty native VRF mapping proves no listeners, while missing or malformed required fields produce Error. TLS support is read from the explicit allowed protocol list; defaults are never guessed from omitted output.
>
> ACL restrictions and external reachability are not assessed and cannot soften Affected to Inconclusive or Mitigated. Collection is limited to structured show commands; no configuration, Bash, exploit traffic, or package installation is performed.
>
> Revision 1.1 publishes no fixed EOS release. Affected trains remain open-ended under the advisory version policy, preserving 4.33.2F for the HTTP/2 issues and 4.32 for the TLS issue. This does not establish that every later patch contains the vulnerability. Hotfix applicability is separately limited by both the SA’s release maxima and the verified SWIX manifest. The manifest starts at 4.33.3 despite the SA naming 4.33.2; hotfix presence is not credited on 4.32, 4.33.0 through 4.33.2, or beyond its supported releases.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0231](<https://www.arista.com/en/support/advisories-notices/security-advisory/25277-security-advisory-0231>)**

## SA229

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0229 (NoisyTCP).

**Expected Results**

- Not Affected: EOS or the platform is outside scope, including EOS before 4.21.3F and CloudEOS or AWE platforms.
- Affected: EOS and the platform are in scope, regardless of workaround application.
- Error: Required EOS or platform metadata cannot be determined reliably.

> [!NOTE]
>
> **Notes**
>
> EOS exposure requires no configurable feature prerequisite. Assessment uses software and platform identity; idle services, down interfaces, TCP reachability, and absence of crash indicators do not establish safety. The test assesses exposure and does not detect exploitation. Non-EOS products covered by the advisory are outside its scope.
>
> The 7010, 7150, 7160, 7050X, 7050X2, 7250X, 7280E/7280SE, 7289R3A, 7500E, and 7720R4 families are conservatively included as presumed omissions from the advisory’s affected-platform list. They remain subject to the affected EOS version range; their inclusion does not establish independently verified hardware impact.
>
> The event-handler workaround and effective receive-queue settings are not assessed. An in-scope device is reported as Affected regardless of workaround application. This conservative coverage limit does not imply that the workaround is ineffective. Assessment uses refreshed device metadata and collects no additional commands. Consult the advisory to apply and verify the workaround.
>
> Revision 1.4 publishes no fixed EOS releases or hotfix. Following the advisory software-version policy, affected trains from 4.21 through 4.37 remain open-ended until fixed releases are published, while preserving the 4.21.3F introduction boundary. Later patches and hotfixes in those trains are conservatively reported as Affected even when they exceed the listed maxima. This policy does not establish that every later release contains the vulnerability. Remediation recommends a fixed release when one is published; consult the advisory for the current workaround and its management-interface disruption warning.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0229](<https://www.arista.com/en/support/advisories-notices/security-advisory/25220-security-advisory-0229>)**

## SA225

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0225.

**Expected Results**

- Not Affected: EOS or platform is excluded, no affected linecard is installed, or all affected-card interfaces have explicit speed constraints.
- Affected: Affected EOS and an affected linecard have at least one interface configured with `no speed` or unbounded `speed auto`.
- Error: Required EOS, linecard identity, slot correlation, or speed configuration cannot be determined reliably.

> [!NOTE]
>
> **Notes**
>
> The affected 750X linecards are CCS-750XM-48TX-LC, CCS-750XPM-48NH-LC, and CCS-750XPM-48TXH-LC. Assessment uses persistent speed configuration, including defaults. Powered-off cards and down interfaces remain in scope; operational bandwidth and link state do not establish safety.
>
> Explicit speed constraints, such as `speed auto 1g`, remove the exposure prerequisite and produce Not Affected. One validated exposed interface is sufficient despite unrelated incomplete observations; otherwise, relevant inventory and speed evidence must be complete to establish safety.
>
> Remediation recommends a fixed software release rather than assuming the illustrative 1g workaround is suitable for every port. The test assesses exposure, not exploitation or resource-utilization indicators.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0225](<https://www.arista.com/en/support/advisories-notices/security-advisory/25047-security-advisory-0225>)**

## SA224

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0224.

**Expected Results**

- Not Affected: EOS or the platform is outside scope, or global PTP is disabled.
- Affected: An affected 750X platform and EOS release have PTP globally enabled, including when no PTP interfaces are configured.
- Error: Required EOS, platform, or global PTP state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> The test does not check whether PTP is enabled on individual interfaces. Global PTP enablement determines the PTP exposure condition; port state, master/slave counts, and traffic counters do not gate the assessment. The test does not detect exploitation.
>
> The operational PTP CPU-queue bandwidth-limiting workaround is not assessed. An in-scope device with global PTP enabled is reported as Affected regardless of workaround application. This conservative coverage limit does not imply that the workaround is ineffective or unobservable. Software remediation lists the fixed releases.
>
> PTP state is read from `show ptp` revision 2. Explicit disabled mode and the disabled variant containing only an empty interface-summary mapping both establish disabled PTP. Every nonempty mode other than `ptpDisabled` establishes enabled PTP, including new modes. Missing or malformed required output and empty explicit modes produce Error when required; unsupported or failed PTP collection also produces Error on an otherwise in-scope device. Disabled PTP, excluded software, or an excluded platform can independently establish Not Affected without unrelated unavailable inputs. All required unavailable inputs are retained when no decisive exclusion applies.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0224](<https://www.arista.com/en/support/advisories-notices/security-advisory/25046-security-advisory-0224>)**

## SA223

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0223.

**Expected Results**

- Not Affected: For each vulnerability, the EOS version or platform is outside its scope, or its S-BFD setting is not configured.
- Affected: An affected release on an affected platform has an S-BFD reflector proxy (CVE-2026-121294) or S-BFD initiator round-trip delay measurement (CVE-2026-121295) configured.
- Error: Required EOS, platform, or S-BFD configuration evidence is missing, cannot be collected, or cannot be interpreted.

> [!NOTE]
>
> **Notes**
>
> Each vulnerability is assessed and reported separately. CVE-2026-121294 requires a reflector local discriminator with the `proxy` keyword; a reflector without `proxy` is not exposed to it. CVE-2026-121295 requires `initiator measurement delay round-trip`. Either, both, or neither may apply to one device. A configuration line that cannot be interpreted for one setting does not hide established exposure through the other.
>
> Exposure is assessed from the persistent `router bfd` S-BFD configuration, not from operational state. A configured S-BFD setting is exposed even when no S-BFD session exists or every session is down, because sessions can come up without a configuration change. BFD administrative shutdown is not treated as removing exposure because the advisory does not state that it does.
>
> Platform scope is the advisory’s affected platform list. Platforms outside it, including the listed unaffected AWE 5000, AWE 7200R, 7300X/X3, 7320X, 7358X4, 7368X4, 7388X5, 7130, 7170, 7050X3/X4, 7060X/X2/X4/X5/X6/XE7, and 7260X/X3 families, are Not Affected. Unrecognized or incomplete platform identity produces Error rather than assuming exclusion. An absent S-BFD setting, an out-of-scope release, or an excluded platform independently establishes Not Affected even when other inputs are unavailable.
>
> EOS 4.29 through 4.32 remain in software scope for both vulnerabilities because the advisory lists them as affected without a fixed release; CVE-2026-121294 additionally covers 4.28.2F and later 4.28 releases. The advisory provides no mitigation, so established exposure is Affected and remediation is a software upgrade. The test does not detect exploitation.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0223](<https://www.arista.com/en/support/advisories-notices/security-advisory/25045-security-advisory-0223>)**

## SA222

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0222.

**Expected Results**

- Not Affected: The EOS version is outside the affected releases of a vulnerability, or no RPKI cache under `router bgp` has a configured host.
- Affected: On an EOS release affected by a vulnerability, at least one RPKI cache under `router bgp` has a configured host.
- Error: The EOS version is missing or invalid, the RPKI cache configuration cannot be collected or parsed, or no cache has a validated host while the host configuration of another cache is missing, invalid, or contradictory.

> [!NOTE]
>
> **Notes**
>
> The two vulnerabilities have different affected releases and are reported separately. Both require one or more configured RPKI caches and an RPKI-to-Router session to the cache.
>
> Exposure is assessed from persistent configuration rather than RPKI session state. A configured cache whose session is down, idle, or not yet established is still affected because the session can be established later without a configuration change. Each cache counts when it has a host, whatever its address family, VRF, port, or transport, including a host name that does not resolve, a VRF that is not configured yet, or a TLS transport without an SSL profile. A cache without a host cannot open a session and does not count. A BGP `shutdown` does not stop RPKI cache sessions, so it does not make the device safe.
>
> One cache with a validated host is sufficient despite incomplete host evidence for other caches; otherwise, every cache must be interpreted to establish that none has a host. A cache with contradictory host statements is never used as that witness.
>
> The advisory provides no mitigation. Clearing an RPKI cache or restarting the RPKI agent may recover a stuck synchronization state but does not prevent recurrence, so the remediation is a software upgrade. The test does not inspect RPKI counters or logs and does not detect exploitation.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0222](<https://www.arista.com/en/support/advisories-notices/security-advisory/25044-security-advisory-0222>)**

## SA221

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0221.

**Expected Results**

- Not Affected: The EOS version is outside the affected releases, no RIP instance is enabled, or no interface with RIP MD5 authentication has an address within a network of an enabled RIP instance in its VRF and none in such a VRF uses DHCP.
- Affected: On an affected EOS release, an enabled RIP instance has a network that contains the address of an interface with RIP MD5 authentication in the same VRF, or an interface with RIP MD5 authentication uses DHCP in the VRF of an enabled RIP instance.
- Error: The required EOS version, RIP configuration, RIP authentication configuration, or interface addressing cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Both vulnerabilities share the same exposure: RIP running with MD5 authentication on an interface. Each is reported separately.
>
> Exposure is assessed from persistent configuration rather than RIP neighbor state, so an interface that is down or currently has no RIP neighbor is still assessed. Every RIP MD5 authentication statement counts, including a key definition without a transmit key and a transmit key with `rx-disabled`.
>
> An interface with RIP MD5 authentication that uses DHCP in the VRF of an enabled RIP instance is affected regardless of its current lease. The lease can change without a configuration change, so a missing lease or a lease outside the RIP networks does not make the device safe.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0221](<https://www.arista.com/en/support/advisories-notices/security-advisory/25043-security-advisory-0221>)**

## SA220

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0220.

**Expected Results**

- Not Affected: The EOS version is outside the affected releases, no RIP instance is enabled, or no enabled RIP instance has a network that contains the address of a management interface in its VRF and no management interface in such a VRF uses DHCP.
- Affected: On an affected EOS release, an enabled RIP instance has a network that contains the address of a management interface in the same VRF, or a management interface uses DHCP in the VRF of an enabled RIP instance.
- Error: The required EOS version, RIP configuration, or interface addressing cannot be determined.

> [!NOTE]
>
> **Notes**
>
> RIP processing on a management interface does not appear in the configuration, so the test correlates the networks of each enabled RIP instance with the primary and secondary addresses of interfaces whose names start with `Management`. A network matches when it contains the interface address, including a supernet or a narrower prefix.
>
> A management interface that uses DHCP in the VRF of an enabled RIP instance is affected regardless of its current lease. The lease can change without a configuration change, so a missing lease or a lease outside the RIP networks does not make the device safe.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0220](<https://www.arista.com/en/support/advisories-notices/security-advisory/25042-security-advisory-0220>)**

## SA219

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0219.

**Expected Results**

- Not Affected: EOS or platform is excluded, no local key controller is configured, or no SA policy enables anti-replay detection.
- Affected: An affected EOS release and platform have a configured key controller and any SA policy enabling anti-replay detection.
- Error: Required EOS, platform, controller, or SA policy evidence cannot be determined.

> [!NOTE]
>
> **Notes**
>
> This test deliberately approximates AutoVPN exposure using a configured key controller and any SA policy with a positive replay window. It favors false positives: an enabled anti-replay policy can trigger an affected result even when it is unused by the controller. No profile binding, dynamic path group, live tunnel, generated keys, or known crypto suite is required. An empty controller JSON root means unconfigured; unknown controller algorithms do not establish absence. Anti-replay configuration is a prerequisite for this issue, not a verified mitigation. A zero replay window excludes that policy without asserting general replay safety; every policy must be disabled to establish absence.
>
> A narrower check would follow the key controller’s configured profile to `show ip security profile`’s `securityAssociation`, then inspect that named SA policy’s `replayWindowSize`. The controller JSON omits its selected profile, so that link would require scoped running configuration. The approximation intentionally avoids collecting running configuration and does not claim to prove that the enabled SA policy is selected.
>
> Bare `vEOS` model identity is conservatively included because CloudEOS and CVX can share that model string. Explicit `vEOS-lab` and `cEOS-lab` identities remain excluded. No live-session state is used to establish that a configured device is not affected.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0219](<https://www.arista.com/en/support/advisories-notices/security-advisory/25041-security-advisory-0219>)**

## SA218

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0218.

**Expected Results**

- Not Affected: EOS is outside the affected releases, eAPI is disabled, or management HTTP default services are disabled.
- Affected: An affected EOS release has eAPI and management HTTP default services enabled.
- Error: Required software or service-setting evidence is unavailable, incomplete, malformed, or contradictory.

> [!NOTE]
>
> **Notes**
>
> The test checks configured eAPI and default-service enablement. It does not use listener type, remote reachability, current requests, or transient running state to establish safety. HTTP, HTTPS, local HTTP and Unix-socket choices receive no transport exclusion; this conservative assessment does not claim that exploitation has been verified over every transport.
>
> Disabled eAPI removes an explicit advisory prerequisite even if another management HTTP service remains active. Disabling default services also removes a necessary feature and is Not Affected rather than Mitigated. The default-services setting is read from full-default configuration across both supported carrier contexts; an omitted directive is not treated as disabled.
>
> All EOS platforms are in scope. Exact four-component fixes are honored; earlier 4.x trains without a published fix remain in scope. The test assesses the EOS device itself, including an EOS switch managed by DMF. It does not inspect a DMF controller’s bundled images, read files or logs, send exploit requests, or determine whether exploitation occurred. Remediation recommends fixed software.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0218](<https://www.arista.com/en/support/advisories-notices/security-advisory/25040-security-advisory-0218>)**

## SA217

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0217.

**Expected Results**

- Not Affected: EOS or platform is outside scope, 802.1X system authentication control is disabled or unsupported, no interface is configured as an 802.1X authenticator, no DHCP profiling option is configured, or 802.1X accounting does not use RADIUS.
- Affected: An affected EOS release on an affected platform has 802.1X system authentication control, at least one authenticator interface, at least one DHCP profiling option, and 802.1X RADIUS accounting configured.
- Error: Required EOS, platform, 802.1X, DHCP profiling, or accounting evidence is missing, invalid, unsupported, or cannot be collected.

> [!NOTE]
>
> **Notes**
>
> An interface counts as an authenticator when it is configured with `dot1x pae authenticator`, whatever its configured port-control mode. The advisory sample also configures `dot1x port-control auto`, but its required conditions only require an authenticator interface, so a force-authorized or force-unauthorized authenticator is conservatively treated as exposed.
>
> Any one of the `radius av-pair dhcp hostname`, `parameter-request-list`, or `vendor-class-id` statements under `dot1x` satisfies the DHCP profiling condition. The advisory does not require DHCP snooping, so explicit DHCP snooping configuration is not assessed and `no ip dhcp snooping` does not establish safety.
>
> The default 802.1X accounting list satisfies the RADIUS accounting condition when it contains the built-in `radius` group or a named group that the device reports as a RADIUS server group, with either a start-stop or a stop-only action. Accounting that only uses logging or a group that is not a configured RADIUS server group does not satisfy it.
>
> Exposure is assessed from persistent configuration. Configured RADIUS servers, server reachability, link state, current supplicants, and authenticated sessions are not required, so an idle or disconnected authenticator does not establish safety.
>
> One valid authenticator interface, recognized DHCP profiling option, or referenced RADIUS group is sufficient despite unrelated incomplete records; otherwise, incomplete evidence produces Error. A command that fails to collect only produces Error when its evidence is needed, so a fixed release, an excluded platform, or an absent condition still produces Not Affected.
>
> The advisory provides no workaround, so established exposure is Affected and remediation is a software upgrade. Platform scope is limited to the listed physical families; virtual EOS, CloudEOS, CloudVision eXchange, 7130, 7170, AWE, and ZTX platforms are not affected. Unrecognized or incomplete platform identity produces Error. The test assesses configuration exposure, not exploitation or the advisory’s RADIUS accounting indicators of compromise.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0217](<https://www.arista.com/en/support/advisories-notices/security-advisory/25039-security-advisory-0217>)**

## SA216

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0216.

**Expected Results**

- Not Affected: EOS or hardware is excluded, or no interface has both configured 802.1X (authenticator or supplicant) and an attached MACsec profile using dot1x keys.
- Affected: Affected EOS and hardware have both configurations on at least one same interface.
- Error: Required software, hardware, or relevant configuration evidence is unavailable, malformed, or contradictory.

> [!NOTE]
>
> **Notes**
>
> Assessment uses persistent configuration rather than a currently authenticated session, link state, SSU history, or proof of leaked diagnostic data. Configured authenticators and supplicants are both included. Authenticators require global system authentication control and port-control auto. Supplicants are assessed independently of those authenticator controls and do not require an active session or SSL profile. The test assesses configured exposure rather than exploitation or whether an SSU has occurred.
>
> Profile key sources and interface attachments come from `show mac security profile` revision 1; authenticators come from `show dot1x all` revision 1 and supplicants from `show dot1x supplicant` revision 1. Both role inventories must establish absence before the test concludes that no 802.1X role is configured. An omitted key-source field is the observed unconfigured default, whereas an explicit null or malformed value is an error when relevant. Profiles without interface attachments and configurations on different interfaces do not combine to establish exposure. Cryptographic keys and hashes are not retained as facts.
>
> A complete same-interface match survives unrelated parsing errors; without a match, incomplete relevant evidence prevents a safe result.
>
> The 7388 entry is assessed through the 7388X5 family, and the 7289R3 entry through the 7289R3A family. Existing platform identity groups 720XPM/722XPM separately from excluded 720XP and includes R3A linecards in the 7800R3 family. Virtual EOS platforms remain excluded. Unfixed 4.22 through 4.32 trains are kept open-ended; the named fixed release bounds each later affected train. There is no verified mitigation branch; remediation recommends a fixed software release.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0216](<https://www.arista.com/en/support/advisories-notices/security-advisory/25038-security-advisory-0216>)**

## SA215

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0215.

**Expected Results**

- Not Affected: EOS or hardware is outside scope, global system authentication control is disabled, or no auto authenticator is configured.
- Affected: Affected EOS and hardware have global system authentication control enabled and at least one authenticator in auto mode.
- Error: Required software, hardware, or controlled-authenticator evidence cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Requires global `system-auth-control` and an authenticator port in `auto` mode. Host mode, VLAN assignment, PBR, and active authentication sessions are not required. Supplicant-only ports do not qualify.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0215](<https://www.arista.com/en/support/advisories-notices/security-advisory/25037-security-advisory-0215>)**

## SA214

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0214.

**Expected Results**

- Not Affected: BGP is disabled, no VPLS signaling instance is reported, EOS is outside scope, or the platform is outside the R3 scope.
- Affected: An affected EOS release and R3 platform has BGP enabled and a reported VPLS signaling instance.
- Error: Required EOS, complete platform identity, BGP state, or VPLS signaling evidence cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Each CVE is assessed independently. Local signaling instances count even when BGP peers are down or absent. This is a point-in-time operational assessment: successful empty signaling output establishes absence for that observation, including during convergence. Persistent configuration is not checked. Peer state and negotiated labels are not required. Releases before EOS 4.33 are outside both vulnerabilities’ scope. Modular R3 membership is determined from discovered line cards; incomplete chassis identity cannot prove platform exclusion. This test assesses exposure, not exploitation.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0214](<https://www.arista.com/en/support/advisories-notices/security-advisory/25036-security-advisory-0214>)**

## SA213

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0213.

**Expected Results**

- Not Affected: EOS is outside scope, no neighbor or peer group is activated in the BGP IPv4 or IPv6 SR-TE address family, or both the configured and operating routing protocol models are ribd.
- Affected: An affected EOS release has a neighbor or peer group activated in the BGP IPv4 or IPv6 SR-TE address family, and the multi-agent routing protocol model configured or operating.
- Error: Required software, BGP configuration, or routing-model evidence is unavailable or inconsistent.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope. Either SR-TE address family is sufficient; ordinary unicast and other address families do not count. The advisory requires an established neighbor in an SR-TE address family. The test instead checks the BGP running configuration for any `neighbor <name> activate` under `address-family ipv4 sr-te` or `address-family ipv6 sr-te`, globally or in a VRF, because a configured neighbor that is down or not yet negotiated can establish the address family at any time. Neighbor and session state, peer-group membership, and neighbor, VRF, or BGP shutdown are not evaluated.
>
> The routing-model prerequisite is satisfied when either the configured or the operating model is multi-agent, so a model change that awaits a reload does not establish safety in either direction. Without a multi-agent model, an unrecognized or missing value produces Error. The advisory only directs customers to contact support for mitigation guidance, so remediation recommends fixed software.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0213](<https://www.arista.com/en/support/advisories-notices/security-advisory/25035-security-advisory-0213>)**

## SA212

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0212.

**Expected Results**

- Not Affected: EOS or platform is outside scope, no BGP-LS peering is configured, or the device reports a non-Pathfinder role.
- Affected: An affected release on AWE 5000, AWE 7200R, CloudEOS, CVX, or vEOS has enabled BGP-LS activation and the Pathfinder role.
- Error: Required EOS, platform, configured BGP-LS peering, or role evidence is missing, invalid, unsupported, or cannot be collected.

> [!NOTE]
>
> **Notes**
>
> BGP-LS exposure is assessed from persistent Link-State address-family presence and neighbor or peer-group activation. A current neighbor, usable dynamic listener, peer ASN, router ID, negotiated capability, or established session is not required. Idle or disconnected sessions do not establish safety. An activated dynamic peer-group remains exposed with zero current neighbors, and an unused activated peer-group is conservatively treated as exposed because the test does not require proof of current group membership or a usable listener.
>
> Verified persistent BGP process, VRF, Link-State address-family, or neighbor shutdown establishes absence of the disabled exposure. Peer-group shutdown is inherited unless an explicit neighbor no-shutdown overrides it. An enabled member inheriting activation keeps its group exposed; explicit AF deactivation closes that member path. Whole-process, VRF, and AF shutdown still disable their entire scope. Unresolved inheritance cycles are conservatively treated as enabled rather than proving safety. At least one enabled activation in any configured instance and VRF is sufficient; shutdown settings and other address families do not leak across sibling scopes. Global peer-group shutdown is considered for VRF members. A locally redeclared group is conservatively treated as independent of its namesake.
>
> The reported AVT role is device-wide and does not require live paths or a working BGP session. The test does not add a BGP-LS DPS consumer-role prerequisite. Operational summaries are not collected, so unrelated incomplete peer or VRF records cannot veto established configuration exposure. Missing, malformed, unsupported, or failed persistent configuration evidence produces Error when needed.
>
> Successfully reported edge, zone transit, region transit, and unknown roles establish that the Pathfinder prerequisite is absent. A missing role, unrecognized role, or AVT command error (including an unconfigured AVT agent) is unavailable evidence and produces Error when role evidence is needed; it is never replaced with the valid unknown role. No configured BGP-LS peering, an excluded platform, or a fixed release independently establishes Not Affected even when other inputs are unavailable. Otherwise all required unavailable inputs are reported together.
>
> Platform scope includes AWE 5000, AWE 7200R, CloudEOS, CVX, and vEOS identities. CVX and vEOS identities are included conservatively because the raw vEOS model can represent CloudEOS. Ordinary cEOS-lab and vEOS-lab are excluded even if they accept the commands. Unrecognized or incomplete platform identity produces Error rather than assuming exclusion. All 4.32 and older EOS 4 trains remain in software scope because the advisory lists them as affected without a fixed release; later trains use the named fixed boundaries.
>
> The advisory provides no complete configuration mitigation, so established exposure is Affected and remediation is a software upgrade. The test assesses configuration exposure, not exploitation or the advisory’s path-change indicators of compromise.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0212](<https://www.arista.com/en/support/advisories-notices/security-advisory/25034-security-advisory-0212>)**

## SA211

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0211.

**Expected Results**

- Not Affected: EOS is outside scope, or configured Link-State peering with the DPS consumer role is absent.
- Affected: An affected EOS release has persistent Link-State activation and the DPS consumer role in the same BGP instance and VRF.
- Error: Required software, configured peering, processing role, or scope identity evidence is unavailable or inconsistent.

> [!NOTE]
>
> **Notes**
>
> Persistent Link-State activation remains exposure while sessions are idle, down, or disconnected. Activated unused peer groups and dynamic listeners without instantiated peers are conservatively included. Confirmed persistent administrative shutdown of the BGP instance, VRF, Link-State address family, or every activated neighbor/group establishes absence of exposure. Session establishment, negotiated capabilities, route counts, and observed attack traffic do not establish configured absence. Pathfinder and transport authentication are not additional prerequisites for this assessment.
>
> Link-State activation and the DPS consumer role are correlated by configured BGP instance and VRF. Numeric and asdot local-AS forms are compared by their ASN value; missing, malformed, or mismatched instance evidence produces Error. Operational router IDs, runtime peer inventories, and remote peer ASNs are not required. A consumer role in one instance or VRF is not combined with activation from another. The processing-role command uses structured role and protocol values; other consumer protocols and a propagator-only role do not satisfy the DPS consumer requirement. Valid empty role lists or an empty Link-State family object establish that the role is absent, while missing or malformed required role evidence produces Error.
>
> Persistent BGP configuration supplies the activation and administrative-state evidence. Absence of administratively enabled Link-State activation establishes Not Affected independently of failed role collection. An activated scope missing from structured role output, or an explicit configured consumer contradicted by that output, produces Error. The test does not collect a runtime peer summary.
>
> A fixed release or decisive feature absence independently establishes Not Affected even if unrelated inputs are unavailable. Otherwise all required unavailable facts are retained. All EOS platforms are in scope without a platform allowlist. EOS 4.32 and earlier EOS 4 trains remain in software scope without a named fix; subsequent trains use their named fixed release boundaries.
>
> No complete configuration mitigation is available. Established exposure is Affected with fixed software as remediation. The test assesses configured exposure and does not determine whether exploitation has occurred.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0211](<https://www.arista.com/en/support/advisories-notices/security-advisory/25033-security-advisory-0211>)**

## SA210

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0210.

**Expected Results**

- Not Affected: EOS is outside scope, or no neighbor or peer group is activated in the BGP path-selection address family.
- Affected: An affected EOS release has a neighbor or peer group activated in the BGP path-selection address family.
- Error: Required software or BGP configuration evidence is unavailable.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope. The advisory describes exposure through an established session with the path-selection address family negotiated. The test instead checks the BGP running configuration for any `neighbor <name> activate` under `address-family path-selection`, because a configured peer that is down or not yet negotiated can establish the address family at any time. Neighbor and session state, peer-group membership, and neighbor, VRF, or BGP shutdown are not evaluated. The routing protocol model is not a prerequisite. The advisory provides no mitigation, so remediation recommends fixed software.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0210](<https://www.arista.com/en/support/advisories-notices/security-advisory/25032-security-advisory-0210>)**

## SA209

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0209.

**Expected Results**

- Not Affected: EOS is outside scope, BGP is not running or every running VRF reports TCP 179 as its IPv4 and IPv6 listen port, or both the configured and operating routing protocol models are ribd.
- Affected: An affected EOS release reports a BGP listen port other than TCP 179 in any VRF, and the multi-agent routing protocol model is configured or operating.
- Error: Required software, BGP listen port, or routing-model evidence is unavailable or inconsistent.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope. Listen ports are read from the `bgpIpv4ListenPort` and `bgpIpv6ListenPort` values of every VRF in `show bgp instance vrf all`. Any valid non-default port establishes exposure even when another VRF or address family is unreadable; without one, a missing or malformed value produces Error rather than Not Affected. EOS reports only VRFs where BGP is running: the `BGP inactive` response, or an empty VRF list such as with a missing router ID, establishes that no listen port exists. A global BGP `shutdown` removes only the default VRF from the output, so a non-default port in a named VRF remains Affected.
>
> The routing-model prerequisite is satisfied when either the configured or the operating model is multi-agent, so a model change that awaits a reload does not establish safety in either direction. Without a multi-agent model, an unrecognized or missing value produces Error.
>
> The advisory’s custom control-plane ACL alternative depends on operator-specific expected peers and TTL values that the device cannot validate, so ACL configuration never produces Mitigated or Inconclusive. Remediation recommends fixed software or, where operationally feasible, removing the non-default listen port from each VRF that reports one. When another VRF or address family is unreadable, the listed VRFs may be incomplete, so the removal applies to every VRF using a non-default port; fixed software remains complete.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0209](<https://www.arista.com/en/support/advisories-notices/security-advisory/25031-security-advisory-0209>)**

## SA208

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0208.

**Expected Results**

- Not Affected: EOS is outside scope, no BGP instance is present, or both the configured and operating routing protocol models are ribd.
- Affected: An affected EOS release has a BGP instance and either routing protocol model is multi-agent.
- Error: Required software, BGP instance, or routing-model evidence is unavailable or inconsistent.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope. The advisory describes the vulnerable code as active with an established BGP session. The test instead counts any reported BGP instance, including one with zero or idle peers, because a configured peer can establish a session at any time. Empty output, only disabled VRFs, or the exact EOS `BGP inactive` response establishes no active BGP instance. This includes BGP shutdown or missing-router-ID states.
>
> The routing-model prerequisite is satisfied when either the configured or the operating model is multi-agent, so a model change that awaits a reload does not establish safety in either direction. Without a multi-agent model, an unrecognized or missing value produces Error.
>
> The test does not verify that attribute discard is effective on every existing session or that TCP-AO covers every exposure. These controls therefore do not change its Affected result. Configured attribute discard alone cannot prove enforcement because it requires a session restart. Remediation recommends fixed software.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0208](<https://www.arista.com/en/support/advisories-notices/security-advisory/25030-security-advisory-0208>)**

## SA207

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0207.

**Expected Results**

- Not Affected: EOS is outside scope, no BGP instance is present, or both configured and operating routing models are ribd.
- Affected: An affected EOS release has a BGP instance and either routing model is multi-agent.
- Error: Required software, BGP instance, or routing-model evidence is unavailable or inconsistent.

> [!NOTE]
>
> **Notes**
>
> All EOS platforms are in scope. Any reported BGP instance counts, including one with zero peers. Empty output, only disabled VRFs, or the exact EOS `BGP inactive` response establishes no active BGP instance. This includes BGP shutdown or missing-router-ID states. Routing-model changes require a reload: either configured or operating multi-agent retains exposure until both are ribd.
>
> Attribute discard requires a session restart; configured discard lists cannot prove enforcement on existing sessions. Discard 22 therefore does not change Affected to Mitigated or Inconclusive. TCP-AO alone also does not establish complete mitigation. Remediation recommends fixed software.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0207](<https://www.arista.com/en/support/advisories-notices/security-advisory/25029-security-advisory-0207>)**

## SA206

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0206.

**Expected Results**

- Not Affected: EOS is outside scope, BFD is shut down, or no MD5/SHA1 authentication is configured.
- Affected: Affected EOS has MD5/SHA1 BFD authentication, optionally meticulous.
- Error: Required software or configuration evidence cannot be interpreted.

> [!NOTE]
>
> **Notes**
>
> Configured global, peer or interface authentication is assessed without requiring live peers or working keys. BFD administrative shutdown excludes exposure. Conservatively, interface overrides do not cancel a configured global MD5/SHA1 mode. Simple authentication alone is outside scope. All EOS platforms are included.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0206](<https://www.arista.com/en/support/advisories-notices/security-advisory/25028-security-advisory-0206>)**

## SA205

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0205.

**Expected Results**

- Not Affected: EOS is outside the affected releases, no EST protocol is configured, or CA auto-update is disabled on every EST protocol.
- Affected: An affected EOS release has CA auto-update enabled on at least one EST protocol.
- Error: Required EOS version or CA auto-update evidence is unavailable, incomplete, malformed, or invalid.

> [!NOTE]
>
> **Notes**
>
> The EST detail command reports configured CA auto-update. The test does not require a referencing certificate profile, enrollment, successful retrieval, or a currently valid protocol configuration; those operational states do not establish safety.
>
> One enabled protocol establishes exposure even if another protocol’s setting is incomplete or malformed. Without an enabled protocol, unresolved settings prevent a Not Affected conclusion. Empty inventory or explicitly disabled retrieval removes the necessary feature and is Not Affected rather than Mitigated.
>
> The advisory applies across EOS platforms; no hardware-family gate is used. Software scope is the 4.36.1 release, including its hotfixes, up to the fixed 4.36.2F release. Exploitation and AutoCertMgmt crash indicators are not assessed.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0205](<https://www.arista.com/en/support/advisories-notices/security-advisory/25027-security-advisory-0205>)**

## SA201

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Assess EOS and TerminAttr software versions against Security Advisory 0201.

**Expected Results**

- Not Affected: Both EOS and TerminAttr versions are outside the affected releases.
- Affected: Either EOS or TerminAttr is an affected version.
- Error: A version needed to determine the result is unavailable or invalid.

> [!NOTE]
>
> **Notes**
>
> EOS and TerminAttr are assessed independently. Either affected version is sufficient for Affected, even if the other version cannot be collected. Both versions must be established as outside the affected releases for Not Affected. Unknown custom-program behavior does not soften an affected EOS result.
>
> This test assesses software versions and recommends upgrading affected software. Revision 1.3 removes the explicit-CA “non impacted” examples and recommends a fixed TerminAttr release. The advisory retains a CA condition in its exposure discussion; this version-based assessment does not use client configuration to exempt affected software. Explicit CA paths, disabled clients, destinations, and runtime sessions do not change the result. No trust-store workaround is assessed or recommended by this test.
>
> Revision 1.7 lists EOS `4.37.0F`, `4.36.3.1M`, `4.35.7.1M`, `4.34.9.1M`, and `4.33.11.1M` as fixed releases.
>
> TerminAttr package versions with underscore build labels retain their original spelling in findings. Numeric release components determine the affected train and patch. The exact documented builds `v1.46.1_sa201fix`, `v1.43.9_sa201fix`, `v1.40.14_sa201fix`, and `v1.37.14_sa201fix` are fixed exceptions. Other labelled builds at the first fixed patch remain conservatively affected until the final release; for example, `v1.46.3_devel` does not establish the fix published in final `v1.46.3`.
>
> EOS and TerminAttr upgrades must be compatible. When EOS must also change, select TerminAttr for the target EOS release rather than the currently installed EOS. TerminAttr recommendations use the advisory’s exact EOS compatibility bounds. Hotfix builds above a published upper bound require compatibility confirmation. Revision 1.7 documents TerminAttr `v1.47.0`, supported from EOS `4.30.0F` through `4.37.0F`. This does not change whether either installed version is affected.
>
> All EOS platforms, including CVX, are assessed without platform-family exclusions. Other Arista products covered by the advisory are outside this test.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0201](<https://www.arista.com/en/support/advisories-notices/security-advisory/24847-security-advisory-0201>)**

## SA178

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0178.

**Expected Results**

- Not Affected: No local or remote SNMPv3 user has an authentication key, or every key uses encrypted syntax on a fixed EOS release.
- Affected: A local or remote SNMPv3 authentication key uses legacy syntax, or an authentication key is configured on an affected EOS release without an effective applicable hotfix.
- Mitigated: Every authentication key uses encrypted syntax on an affected EOS release with its applicable hotfix installed and boot-persistent.
- Error: The required EOS version, authentication-key state, or credential syntax cannot be determined, or encrypted credentials on a hotfix-eligible affected release require hotfix evidence that cannot be determined.

> [!NOTE]
>
> **Notes**
>
> SNMPv3 users are read from the running configuration because `show snmp user` does not list remote users. Neither upgrading EOS nor installing the hotfix rewrites existing credentials. With legacy credentials, fixed releases and releases with an effective persistent hotfix require only credential conversion. When legacy or mixed credentials are known but hotfix evidence is unavailable, the device remains Affected with upgrade followed by conversion as the fallback remediation. Mitigated devices also receive upgrade followed by conversion guidance.
>
> Advisory revision 1.3 describes malformed encrypted credentials on affected software. Encrypted syntax alone therefore does not establish that an affected release is protected: the assessment also requires an effective applicable hotfix to classify it as Mitigated. The assessment does not validate cryptographic correctness, establish whether conversion occurred before or after hotfix installation or upgrade, or validate the origin of encrypted credentials copied between releases.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0178](<https://www.arista.com/en/support/advisories-notices/security-advisory/24734-security-advisory-0178>)**

## SA177

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0177.

**Expected Results**

- Not Affected: EOS or the platform is outside scope, PIM Sparse Mode is absent, or the complete MLAG configuration is absent.
- Affected: An affected EOS release and platform have both PIM Sparse Mode and the complete MLAG configuration.
- Error: Required EOS, platform, PIM Sparse Mode, or MLAG configuration cannot be determined.

> [!NOTE]
>
> **Notes**
>
> The advisory describes the exposure as requiring active MLAG. This test deliberately uses the complete persistent MLAG configuration instead: a configured domain ID, local interface, peer address, and peer link are treated as exposed regardless of the currently reported operational state. An inactive peer or domain can become active immediately after evidence collection, so transient inactivity does not establish that the device is not affected.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0177](<https://www.arista.com/en/support/advisories-notices/security-advisory/24733-security-advisory-0177>)**

## SA176

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0176.

**Expected Results**

- Not Affected: EOS or the platform is outside scope, or loose uRPF is not configured.
- Affected: An affected EOS release and platform have loose IPv4 or IPv6 uRPF configured.
- Error: Required EOS, platform, loose-uRPF, or any needed switch-card state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0176](<https://www.arista.com/en/support/advisories-notices/security-advisory/24732-security-advisory-0176>)**

## SA175

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0175.

**Expected Results**

- Not Affected: The EOS version is outside scope or no PIM sparse-mode interface is configured.
- Affected: An affected EOS version has an IPv4 or IPv6 PIM sparse-mode interface.
- Error: Required EOS version or PIM sparse-mode state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0175](<https://www.arista.com/en/support/advisories-notices/security-advisory/24731-security-advisory-0175>)**

## SA174

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0174.

**Expected Results**

- Not Affected: EOS is outside scope, P4Runtime is disabled, or mTLS is used without request accounting or gNSI Acctz.
- Affected: P4Runtime lacks mTLS, or accounting is active while gNSI Authz is disabled or unsupported.
- Inconclusive: Accounting and gNSI Authz are enabled, but the installed Authz policy cannot be verified.
- Error: Required EOS, P4Runtime, TLS, accounting, or gNSI Authz state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0174](<https://www.arista.com/en/support/advisories-notices/security-advisory/24730-security-advisory-0174>)**

## SA173

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0173.

**Expected Results**

- Not Affected: The EOS version is outside scope or both supported observations prove OSPFv3 is absent.
- Affected: Affected EOS has OSPFv3 configured without complete IPsec coverage or an applicable hotfix.
- Mitigated: IPsec covers every configured OSPFv3 scope or an applicable persistent hotfix is installed.
- Error: Required EOS version, OSPFv3 configuration, IPsec coverage, or applicable hotfix state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Active-neighbor absence is not accepted as a safe state because adjacency state is transient. IPsec mitigation is evaluated against persistent interface, VRF, area, and address-family configuration instead of the neighbors present when the test runs.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0173](<https://www.arista.com/en/support/advisories-notices/security-advisory/24729-security-advisory-0173>)**

## SA172

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0172.

**Expected Results**

- Not Affected: EOS is outside scope or both supported observations prove OSPFv3 is absent.
- Affected: An affected EOS release has OSPFv3 configured without complete IPsec authentication coverage.
- Mitigated: IPsec authentication covers every configured OSPFv3 interface scope on an affected release.
- Error: Required EOS, OSPFv3 configuration, or IPsec authentication state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0172](<https://www.arista.com/en/support/advisories-notices/security-advisory/24728-security-advisory-0172>)**

## SA171

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0171.

**Expected Results**

- Not Affected: An issue’s EOS version is outside scope; or, for CVE-2026-73435, no OSPFv2 process is configured; or, for CVE-2026-73436, OSPF segment routing is not enabled.
- Affected: On an affected EOS release, an active OSPFv2 broadcast interface reports cryptographic authentication for CVE-2026-73435, or OSPF segment routing is enabled for CVE-2026-73436.
- Mitigated: For CVE-2026-73435, the SWIX is installed and boot-persistent on an explicitly supported release.
- Inconclusive: For CVE-2026-73435, an affected EOS release has an OSPFv2 process configured, but no active broadcast interface reporting cryptographic authentication is currently observable.
- Error: Required EOS, OSPFv2, or applicable SWIX state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> The two vulnerabilities have independent version boundaries and prerequisites. In particular, 4.34.7.1M fixes CVE-2026-73435 but remains affected by CVE-2026-73436.
>
> CVE-2026-73435 follows this decision pattern:
>
> - An active OSPFv2 broadcast interface reporting cryptographic authentication confirms an affected condition, regardless of its current neighbor count.
> - No configured OSPFv2 process closes the exposure path and produces a not-affected result.
> - A configured OSPFv2 process without a currently observable qualifying active interface is inconclusive. Interface state can change without an OSPF configuration change, and authentication may be inherited from area, process, or interface configuration.
> - An applicable effective SWIX resolves that uncertainty and produces a mitigated result, even when no qualifying broadcast interface is currently active.
>
> The test deliberately does not reconstruct effective OSPF behavior from static network, passive-interface, or authentication configuration. Process configuration is used only to distinguish an absent exposure path from an unresolved inactive one.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0171](<https://www.arista.com/en/support/advisories-notices/security-advisory/24727-security-advisory-0171>)**

## SA170

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0170.

**Expected Results**

- Not Affected: EOS is outside scope or no enabled gNMI transport uses request authorization.
- Affected: An affected EOS release has an enabled gNMI transport using request authorization.
- Error: Required EOS or gNMI authorization state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0170](<https://www.arista.com/en/support/advisories-notices/security-advisory/24726-security-advisory-0170>)**

## SA169

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0169.

**Expected Results**

- Not Affected: EOS is outside scope, gNSI has no enabled transport, or Authz is disabled.
- Affected: Affected EOS has gNSI Authz and multiple transports enabled.
- Inconclusive: Affected EOS has gNSI Authz and one transport enabled, but a removed secondary transport may have left stale policy state.
- Error: Required EOS or gNSI state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0169](<https://www.arista.com/en/support/advisories-notices/security-advisory/24725-security-advisory-0169>)**

## SA168

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0168.

**Expected Results**

- Not Affected: EOS is outside scope or gNMI, RESTCONF, and NETCONF are all disabled or unsupported.
- Affected: An affected EOS release has at least one of those OpenConfig services enabled.
- Error: No service proves exposure and required EOS or service state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0168](<https://www.arista.com/en/support/advisories-notices/security-advisory/24724-security-advisory-0168>)**

## SA167

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0167.

**Expected Results**

- Not Affected: The EOS version is outside the affected releases, no gNSI transport is enabled, or Authz is disabled.
- Affected: Affected EOS has an enabled gNSI transport and Authz service.
- Error: Required EOS version, transport, or Authz state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0167](<https://www.arista.com/en/support/advisories-notices/security-advisory/24723-security-advisory-0167>)**

## SA166

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0166.

**Expected Results**

- Not Affected: EOS is outside scope or no gNMI transport is enabled.
- Affected: An affected EOS release has an enabled gNMI transport.
- Error: Required EOS or gNMI state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0166](<https://www.arista.com/en/support/advisories-notices/security-advisory/24722-security-advisory-0166>)**

## SA165

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0165.

**Expected Results**

- Not Affected: EOS is outside scope or gNSI Credentialz is disabled or unsupported.
- Affected: An affected EOS release has gNSI Credentialz enabled.
- Error: Required EOS or Credentialz state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0165](<https://www.arista.com/en/support/advisories-notices/security-advisory/24721-security-advisory-0165>)**

## SA164

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0164.

**Expected Results**

- Not Affected: EOS is outside scope, gNMI or Pathz is disabled, or the Pathz policy has no user/group path overlap.
- Affected: Affected EOS has gNMI and Pathz enabled with user and group rules for the same path.
- Error: Required EOS, gNMI, Pathz, or persisted policy state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0164](<https://www.arista.com/en/support/advisories-notices/security-advisory/24720-security-advisory-0164>)**

## SA163

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0163.

**Expected Results**

- Not Affected: EOS is outside scope or no enabled gNMI transport combines mutual TLS with request authorization.
- Affected: An affected release has an exposed transport without the documented AAA mitigation.
- Mitigated: The exposed transport is covered by explicit privilege-level-zero AAA authorization.
- Error: Required EOS, transport, SSL-profile, or AAA state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0163](<https://www.arista.com/en/support/advisories-notices/security-advisory/24719-security-advisory-0163>)**

## SA162

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0162.

**Expected Results**

- Not Affected: The EOS version is outside the affected releases, or an affected release older than 4.33.2F has the current Certz path disabled or unsupported.
- Affected: An affected EOS version has an enabled gNSI transport and Certz service.
- Inconclusive: EOS 4.33.2F or later has the Certz path closed, but Bootz certificate use during initial provisioning is unknown.
- Error: EOS or current Certz-path state needed for the assessment cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0162](<https://www.arista.com/en/support/advisories-notices/security-advisory/24718-security-advisory-0162>)**

## SA161

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0161.

**Expected Results**

- Not Affected: EOS is outside scope or the local vulnerable MLAG dual-primary configuration is absent.
- Affected: An affected EOS release has MLAG dual-primary heartbeat configured with the errdisable-all action.
- Error: Required EOS or local MLAG state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Transient MLAG, peer-link, heartbeat, and dual-primary operational states do not remove exposure from a device with the vulnerable configuration.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0161](<https://www.arista.com/en/support/advisories-notices/security-advisory/24717-security-advisory-0161>)**

## SA160

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0160.

**Expected Results**

- Not Affected: An issue’s EOS version is outside scope; no IS-IS instance is enabled; or the issue-specific prerequisite is absent.
- Affected: An affected EOS release reports the issue-specific IS-IS prerequisite.
- Inconclusive: For CVE-2026-73446, an affected EOS release has IS-IS enabled, but no qualifying active interface is currently observable.
- Error: Required EOS or IS-IS state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Each vulnerability has an independent version matrix and prerequisite: a reported non-passive broadcast interface, any enabled IS-IS instance, or graceful restart.
>
> A reported non-passive broadcast interface confirms CVE-2026-73446 exposure regardless of its current adjacency count. When IS-IS is enabled but no qualifying interface is reported, the result is inconclusive because a configured interface may be temporarily down and omitted from operational output. The test deliberately does not reconstruct effective interface type, passive state, or shutdown behavior from static EOS configuration.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0160](<https://www.arista.com/en/support/advisories-notices/security-advisory/24716-security-advisory-0160>)**

## SA159

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0159.

**Expected Results**

- Not Affected: EOS is outside the affected releases.
- Affected: EOS is within the affected releases.
- Error: The EOS version cannot be determined.

> [!NOTE]
>
> **Notes**
>
> IGMP snooping is enabled by default, so the EOS version alone determines exposure.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0159](<https://www.arista.com/en/support/advisories-notices/security-advisory/24715-security-advisory-0159>)**

## SA158

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0158.

**Expected Results**

- Not Affected: EOS is outside scope, gNPSI is disabled, or the CVE-2026-73456 authentication prerequisite is absent.
- Affected: An affected EOS release has an effective gNPSI transport with an exposed authentication mode (CVE-2026-73456) or without the mitigation (CVE-2026-73457).
- Mitigated: For CVE-2026-73457, every effective transport uses mutual TLS with only x509-spiffe authentication.
- Error: Required EOS, gNPSI transport, or authentication state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> CVE-2026-73456 evaluates TLS or mTLS authentication combinations. CVE-2026-73457 evaluates the source-defined mutual-TLS/x509-spiffe mitigation across every effective transport.
>
> CVE-2026-73457 does not use EosRpcAuth trace state. An operator can enable the trace at any time with `start trace`, which leaves no running-config record and disappears from `show trace Gnpsi` once the timer expires, so trace state cannot rule out exposure.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0158](<https://www.arista.com/en/support/advisories-notices/security-advisory/24714-security-advisory-0158>)**

## SA157

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0157.

**Expected Results**

- Not Affected: EOS is outside scope, the configuration prerequisite for an issue is absent, or a conditionally fixed release has anti-replay enabled for the replay issue.
- Affected: An affected release has the issue’s VRRP prerequisite, or a conditionally fixed release lacks anti-replay for the replay issue.
- Error: Required EOS or VRRP state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Replay protection is disabled by default after updating, so CVE-2026-73443 requires both fixed software and the global anti-replay setting. Assessment uses persistent VRRP configuration rather than transient operational state. CVE-2026-73444 and CVE-2026-73443 require VRRPv2 with IP-AH authentication, while CVE-2026-73442 applies when either VRRPv2 or VRRPv3 is configured.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0157](<https://www.arista.com/en/support/advisories-notices/security-advisory/24713-security-advisory-0157>)**

## SA156

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0156.

**Expected Results**

- Not Affected: DHCP relay is inactive, EOS is outside scope, or a conditionally fixed release has reply validation enabled.
- Affected: Active DHCP relay is neither fully resolved nor covered by operational enforcement-disabled IP locking.
- Mitigated: Enforcement-disabled IP locking operationally covers every active relay interface and address family.
- Error: Required EOS, DHCP relay, reply-validation, or IP-locking scope cannot be determined.

> [!NOTE]
>
> **Notes**
>
> A software update alone is insufficient. The advisory requires reply source-address validation on every fixed release. Its alternative IP-locking mitigation is accepted only from operational state whose interface or VLAN and IPv4/IPv6 coverage can be correlated with every active DHCP relay path. Unsupported IP locking proves that mitigation is absent.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0156](<https://www.arista.com/en/support/advisories-notices/security-advisory/24712-security-advisory-0156>)**

## SA155

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0155.

**Expected Results**

- Not Affected: EOS is outside scope or none of the DHCP Option 82 exposure paths is configured.
- Affected: An affected EOS release has a DHCP relay, snooping, or server Option 82 exposure path.
- Error: Required EOS or DHCP configuration state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0155](<https://www.arista.com/en/support/advisories-notices/security-advisory/24711-security-advisory-0155>)**

## SA154

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0154.

**Expected Results**

- Not Affected: EOS is outside scope, BFD is shut down, or BFD authentication is not configured.
- Affected: An affected EOS release has BFD enabled with authentication configured.
- Error: Required EOS or BFD state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> BFD is exposed when it is enabled and authentication is configured. Active peers are not required because peer state is transient and a configured interface or peer may establish a session after the test runs.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0154](<https://www.arista.com/en/support/advisories-notices/security-advisory/24710-security-advisory-0154>)**

## SA153

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0153.

**Expected Results**

- Not Affected: EOS is outside the affected releases.
- Affected: EOS is within the affected releases.
- Error: The EOS version cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Each issue requires an advisory-identified agent trace level, which this test does not use. An operator can enable the trace at any time with `start trace`, which leaves no running-config record and disappears from `show trace` once the timer expires, so trace state cannot rule out exposure.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0153](<https://www.arista.com/en/support/advisories-notices/security-advisory/24709-security-advisory-0153>)**

## SA152

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0152.

**Expected Results**

- Not Affected: EOS is outside scope, login authentication is disabled, or no password-capable management service is enabled.
- Affected: Affected EOS has login authentication and password-capable SSH or Telnet enabled.
- Error: Required EOS, AAA, or management-service configuration cannot be determined.

> [!NOTE]
>
> **Notes**
>
> SSH and Telnet exposure is determined from configuration, including configured VRF scope. Current VRF operational state is transient and does not prove safety because a down VRF can return without any management-service configuration change.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0152](<https://www.arista.com/en/support/advisories-notices/security-advisory/24708-security-advisory-0152>)**

## SA151

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0151.

**Expected Results**

- Not Affected: EOS or platform is outside scope, or no shared SVI ingress ACL is configured.
- Affected: Affected EOS and platform have a shared SVI ingress ACL configured.
- Error: Required EOS, platform, or shared SVI ingress ACL state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0151](<https://www.arista.com/en/support/advisories-notices/security-advisory/24707-security-advisory-0151>)**

## SA150

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0150.

**Expected Results**

- Not Affected: EOS or platform is outside an issue’s scope, or no controlled 802.1X authenticator is active.
- Inconclusive: An issue applies, but static or dynamic ACL assignment cannot be ruled out from device state.
- Error: Required EOS, platform, or 802.1X state for an issue cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Whether an operator previously ran `clear dot1x host all` does not change exposure assessment. For CVE-2026-75945, rerunning that command is presented only as conditional mitigation advice when a supplicant remains authenticated.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0150](<https://www.arista.com/en/support/advisories-notices/security-advisory/24706-security-advisory-0150>)**

## SA149

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0149.

**Expected Results**

- Not Affected: EOS or platform is outside scope, or either required dynamic-authorization feature is absent.
- Affected: An affected physical platform and EOS release has both required features configured.
- Error: Required EOS, platform, 802.1X, or RADIUS proxy state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0149](<https://www.arista.com/en/support/advisories-notices/security-advisory/24705-security-advisory-0149>)**

## SA147

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0147.

**Expected Results**

- Not Affected: EOS is outside a vulnerability’s scope or the relevant OpenSSH package is 10.4 or later; for CVE-2026-60001, a disabled SSH server is also sufficient.
- Affected: An affected EOS release ships an OpenSSH package older than 10.4; for CVE-2026-60001, the SSH server is not disabled; for CVE-2026-60002, strict host-key checking is not effective.
- Inconclusive: For CVE-2026-60002, EOS is within the affected scope and OpenSSH is older than 10.4; strict host-key checking is effective, but whether operators connect only to trusted servers cannot be determined.
- Error: Required EOS, OpenSSH package, SSH server, or strict host-key checking state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Revision 1.4 documents EOS 4.28.15M and later in the 4.28 train as fixed for CVE-2026-60001 and CVE-2026-60002. These EOS fixes take precedence over the reported OpenSSH package version. No 4.28 fix is listed for CVE-2026-59995 or CVE-2026-59996, so that train remains in scope for those two issues.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0147](<https://www.arista.com/en/support/advisories-notices/security-advisory/24515-security-advisory-0147>)**

## SA146

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0146.

**Expected Results**

- Not Affected: No affected gRPC service is enabled.
- Affected: An affected gRPC service is enabled without mTLS.
- Mitigated: All affected services are protected with mTLS.
- Error: A required service, EOS release, component version, or mTLS state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> TerminAttr validates its configured certificate, private key, and client CA files when it starts. A running TerminAttr process configured with the complete mTLS arguments therefore has valid files and enforces mTLS. If file validation prevents TerminAttr from starting, its gRPC service is not exposed. The TerminAttr mTLS path is therefore safely classified as mitigated.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0146](<https://www.arista.com/en/support/advisories-notices/security-advisory/24500-security-advisory-0146>)**

## SA142

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0142.

**Expected Results**

- Not Affected: No affected redirect path is active or a conditional fix is complete.
- Affected: A vulnerable redirect path is active or a conditional fix is incomplete.
- Inconclusive: A conservatively matched chassis cannot be confirmed as an affected switch generation from its installed modules.
- Error: A required redirect, platform, EOS release, or MTU control state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0142](<https://www.arista.com/en/support/advisories-notices/security-advisory/24111-security-advisory-0142>)**

## SA140

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0140.

**Expected Results**

- Not Affected: EOS is outside scope or Secure Boot is not enabled.
- Affected: An affected EOS release has Secure Boot supported and enabled.
- Error: The EOS version or Secure Boot state cannot be determined.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0140](<https://www.arista.com/en/support/advisories-notices/security-advisory/24074-security-advisory-0140>)**

## SA117

![Preview badge](<https://img.shields.io/badge/PREVIEW-blue?style=flat&logoSize=auto>)

> [!WARNING]
>
> **Preview**
>
> Input models and behavior may change between minor releases without a deprecation notice.

Verify whether the device is impacted by Security Advisory 0117.

**Expected Results**

- Not Affected: EOS is outside scope or no gNMI transport is enabled.
- Inconclusive: An affected EOS release has gNMI enabled, but the gNOI File service and effective gNSI Authz controls cannot be evaluated.
- Error: Required EOS or gNMI state cannot be determined.

> [!NOTE]
>
> **Notes**
>
> Exposure remains inconclusive because disabling the gNOI File service and an effective gNSI Authz policy that blocks TransferToRemote cannot currently be evaluated with trusted narrow EOS evidence.
>
> The advisory requires gNMI accounting or an advisory-identified OpenConfig trace selector. This test does not use OpenConfig trace state: an operator can enable the trace at any time with `start trace`, which leaves no running-config record and disappears from `show trace OpenConfig` once the timer expires, so trace state cannot rule out exposure. Because the trace branch cannot be excluded, accounting state cannot change the result either.

> [!NOTE]
>
> **Security advisory: [Security Advisory 0117](<https://www.arista.com/en/support/advisories-notices/security-advisory/21394-security-advisory-0117>)**
