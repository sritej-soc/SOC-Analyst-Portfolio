# Endpoint Security Incident Investigation Report

## 1. Incident Overview

| Field | Details |
|---|---|
| Incident ID | EP-2026-001 |
| Host | WIN-CLIENT-02 |
| User | john.doe |
| Classification | Suspicious endpoint activity |
| Investigation level | SOC L1 |
| Status | Under investigation |
| Data source | Synthetic endpoint telemetry |
| Severity | Medium — provisional |

## 2. Executive Summary

A review of simulated Windows endpoint telemetry identified PowerShell execution containing an encoded-command indicator, file creation in a user-writable temporary directory, a registry Run-key modification, and an outbound network connection.

These events warrant further investigation. The available evidence does not establish that the activity was malicious or that the endpoint was compromised.

## 3. Evidence Reviewed

| Source | Event ID | Evidence |
|---|---|---|
| Sysmon | 1 | Process creation |
| PowerShell | 4104 | Script-block logging |
| Sysmon | 11 | File creation |
| Sysmon | 13 | Registry value modification |
| Sysmon | 3 | Network connection |
| Windows Security | 4688 | Process creation |

## 4. Key Observations

### PowerShell execution
- PowerShell activity was recorded.
- A simulated encoded-command indicator was present.
- The actual decoded command content is unavailable.

### File creation
- File: update.tmp
- Location: User's temporary directory.
- File hash and signature are unavailable.

### Registry modification
- Location: HKCU\Software\Microsoft\Windows\CurrentVersion\Run\Updater
- The registry value data is unavailable.
- Potential autorun behaviour requires validation.

### Network activity
- An outbound connection was recorded.
- Destination: 198.51.100.25:443
- This is a documentation-only IP address, not a verified malicious destination.

## 5. MITRE ATT&CK

- T1059.001 — PowerShell
- T1547.001 — Registry Run Keys / Startup Folder

These mappings describe relevant behaviours, not confirmed attacker activity.

## 6. Assessment

The combination of PowerShell activity, file creation, registry modification and network activity is suspicious enough to warrant further examination.

The current evidence is insufficient to confirm compromise.

## 7. Recommended Actions

1. Obtain the actual PowerShell command and script-block content.
2. Collect the file hash and examine file contents.
3. Retrieve registry value data.
4. Validate process ancestry and process identifiers.
5. Investigate the destination using approved threat-intelligence sources.
6. Review additional endpoint and identity events.
7. Follow the organization's incident-response procedure before containment.

## 8. Conclusion

Classification: Suspicious endpoint activity — further investigation required.

This report is based on synthetic data created for a SOC portfolio project.
