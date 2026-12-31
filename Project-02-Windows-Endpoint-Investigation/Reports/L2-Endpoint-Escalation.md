# SOC L1 to L2 Escalation Report

## 1. Escalation Details

| Field | Details |
|---|---|
| Incident ID | EP-2026-001 |
| Source | Windows endpoint investigation |
| Host | WIN-CLIENT-02 |
| User | john.doe |
| Escalating team | SOC L1 |
| Receiving team | SOC L2 |
| Classification | Suspicious endpoint activity |
| Status | Escalation recommended |
| Data type | Synthetic telemetry |

## 2. Reason for Escalation

The investigation identified multiple endpoint behaviours requiring deeper analysis:

- PowerShell execution with an encoded-command indicator.
- File creation in a user-writable temporary directory.
- Modification of a registry Run-key value.
- An outbound network connection.

The relationship and malicious intent of these events have not been conclusively established.

## 3. Evidence Available

- Synthetic endpoint event dataset.
- Process and PowerShell event records.
- File creation event.
- Registry modification event.
- Network connection event.
- Correlation timeline.
- MITRE ATT&CK mapping.

## 4. Evidence Gaps

- Decoded PowerShell command.
- Original script-block content.
- File hash and file contents.
- Registry value data.
- Verified process ancestry.
- Network destination ownership and reputation.
- Corroborating endpoint or identity telemetry.

## 5. Requested L2 Investigation

1. Validate the PowerShell command and its purpose.
2. Determine whether the file is legitimate or malicious.
3. Examine the registry value and its execution target.
4. Confirm process relationships using process IDs.
5. Investigate the network destination and connection context.
6. Determine whether containment or remediation is warranted.

## 6. L1 Assessment

Suspicious activity requiring further investigation.

No confirmed compromise or successful persistence has been established.

## 7. Handover Note

All observations and limitations have been documented. Further conclusions should be made only after validating the missing evidence.

This is a simulated SOC escalation exercise, not a real production incident.
