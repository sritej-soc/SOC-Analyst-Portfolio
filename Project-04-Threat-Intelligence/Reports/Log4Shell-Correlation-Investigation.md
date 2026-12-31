# Log4Shell Multi-Source Correlation Investigation

## Executive Summary

This simulated investigation correlates application, network, endpoint, file and identity events across two fictional hosts.

**Disposition:** Suspicious activity requiring escalation in this training scenario. This is not confirmation of a real compromise.

## Evidence Summary

- Total simulated events: 12
- Hosts represented: 2
- Telemetry sources: 5

### Events by source

- Application: 1
- Endpoint: 6
- File: 1
- Identity: 2
- Network: 2

## Chronological Timeline

| Timestamp (UTC) | Host | Source | Event | Details |
|---|---|---|---|---|
| 2026-12-31T09:00:00Z | WEB-APP-01 | Application | HTTP_Request | Suspicious request containing a JNDI lookup pattern |
| 2026-12-31T09:00:04Z | WEB-APP-01 | Network | Outbound_Connection | Unexpected outbound LDAP connection to 192.0.2.80:389 |
| 2026-12-31T09:00:09Z | WEB-APP-01 | Endpoint | Process_Creation | java.exe spawned powershell.exe |
| 2026-12-31T09:00:15Z | WEB-APP-01 | Endpoint | PowerShell_Execution | PowerShell executed a simulated download command |
| 2026-12-31T09:00:22Z | WEB-APP-01 | File | File_Creation | update.tmp created in application temporary directory |
| 2026-12-31T09:01:10Z | WEB-APP-01 | Endpoint | Process_Creation | update.tmp launched as a simulated process |
| 2026-12-31T09:04:00Z | WEB-APP-01 | Identity | Authentication | Successful privileged logon from an unusual source |
| 2026-12-31T09:05:00Z | DC-01 | Identity | Authentication | Privileged account authenticated to domain controller |
| 2026-12-31T09:06:00Z | DC-01 | Endpoint | Account_Change | New privileged domain account created |
| 2026-12-31T09:08:00Z | WEB-APP-01 | Network | Outbound_Connection | Unexpected outbound HTTPS connection to 192.0.2.81:443 |
| 2026-12-31T09:10:00Z | WEB-APP-01 | Endpoint | Process_Creation | ngrok.exe execution observed |
| 2026-12-31T09:12:00Z | WEB-APP-01 | Endpoint | Resource_Activity | Unusual sustained CPU activity associated with an unknown process |

## Host-Level Analysis

### DC-01

Events observed: 2

- 2026-12-31T09:05:00Z: Identity — Privileged account authenticated to domain controller
- 2026-12-31T09:06:00Z: Endpoint — New privileged domain account created

### WEB-APP-01

Events observed: 10

- 2026-12-31T09:00:00Z: Application — Suspicious request containing a JNDI lookup pattern
- 2026-12-31T09:00:04Z: Network — Unexpected outbound LDAP connection to 192.0.2.80:389
- 2026-12-31T09:00:09Z: Endpoint — java.exe spawned powershell.exe
- 2026-12-31T09:00:15Z: Endpoint — PowerShell executed a simulated download command
- 2026-12-31T09:00:22Z: File — update.tmp created in application temporary directory
- 2026-12-31T09:01:10Z: Endpoint — update.tmp launched as a simulated process
- 2026-12-31T09:04:00Z: Identity — Successful privileged logon from an unusual source
- 2026-12-31T09:08:00Z: Network — Unexpected outbound HTTPS connection to 192.0.2.81:443
- 2026-12-31T09:10:00Z: Endpoint — ngrok.exe execution observed
- 2026-12-31T09:12:00Z: Endpoint — Unusual sustained CPU activity associated with an unknown process

## Correlation Findings

1. A suspicious application request is followed by an unexpected outbound LDAP connection.
2. The application server subsequently records Java spawning PowerShell.
3. A simulated file creation and execution sequence follows.
4. Privileged authentication and a domain-account creation event appear later in the timeline.
5. Unexpected outbound HTTPS and Ngrok execution are additional investigation leads.
6. Sustained CPU activity may warrant investigation for resource abuse.

The sequence is consistent with a possible exploitation and post-compromise scenario, but the synthetic records do not establish causality or prove that each event was malicious.

## SOC L1 Actions

- Preserve the original event records and timestamps.
- Confirm the application version and whether Log4j Core is affected.
- Validate the suspicious request in application logs.
- Review process ancestry, command lines and file hashes.
- Investigate outbound connections and their destinations.
- Validate the privileged account activity with the identity team.
- Check whether the new domain account was authorised.
- Escalate the correlated evidence to L2 for incident validation.

## Evidence Gaps

- No real packet capture or DNS resolution records.
- No actual process binary or file hash.
- No verified user or administrator confirmation.
- No real endpoint or identity-provider telemetry.
- No evidence proving that the first HTTP request caused later events.

## Final Assessment

The training scenario contains multiple related indicators across application, network, endpoint and identity sources. A SOC L1 analyst should escalate the case as suspicious activity for deeper validation. The scenario does not establish a confirmed real-world compromise.

## Training Disclaimer

All records are synthetic. This is a correlation exercise, not a reproduction of the CISA/FBI victim environment.
