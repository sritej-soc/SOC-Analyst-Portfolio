# Project 02 — Windows Endpoint Security Investigation

## Overview

This project demonstrates a simulated SOC Level 1 endpoint investigation using synthetic Windows security telemetry.

The investigation examines suspicious PowerShell activity, process creation, file creation, registry modification and outbound network activity.

## Objectives

- Understand Windows endpoint security evidence.
- Analyse process execution and PowerShell activity.
- Investigate file creation and registry modifications.
- Correlate endpoint events into a chronological timeline.
- Develop endpoint hunting queries.
- Map relevant behaviours to MITRE ATT&CK.
- Produce an incident report and L2 escalation report.

## Investigation Scenario

A simulated endpoint, WIN-CLIENT-02, produces telemetry containing:

1. PowerShell execution.
2. A simulated encoded-command indicator.
3. Child process execution.
4. File creation in a user-writable temporary directory.
5. A registry Run-key modification.
6. An outbound network connection.

The investigation evaluates these observations without assuming that they prove compromise.

## Evidence Sources Represented

| Source | Event ID | Purpose |
|---|---|---|
| Sysmon | 1 | Process creation |
| Sysmon | 3 | Network connection |
| Sysmon | 11 | File creation |
| Sysmon | 13 | Registry value modification |
| PowerShell | 4104 | Script-block logging |
| Windows Security | 4688 | Process creation |

These are simulated records, not logs collected from a live Windows endpoint.

## Project Structure

- `Data/` — Synthetic endpoint event dataset.
- `Scripts/` — Dataset generation, investigation and validation scripts.
- `Detection-Rules/` — KQL hunting queries.
- `Queries/` — Investigation queries.
- `Documentation/` — Technical notes and MITRE ATT&CK mapping.
- `Evidence/` — Generated timeline and screenshot evidence.
- `Reports/` — Incident investigation and escalation reports.

## Detection and Investigation

The project includes KQL examples for:

- Encoded PowerShell indicators.
- Suspicious temporary-directory file creation.
- Registry Run-key modifications.
- PowerShell network activity.

The queries use Microsoft Defender XDR Advanced Hunting table names. They have not been executed in a live Microsoft Sentinel or Defender XDR workspace.

## MITRE ATT&CK

Relevant behaviour mappings:

- T1059.001 — PowerShell.
- T1547.001 — Registry Run Keys / Startup Folder.

These mappings describe observed or potentially relevant behaviours; they do not establish malicious activity.

## Reports

- Endpoint incident investigation report.
- PowerShell investigation.
- File and registry investigation.
- Endpoint correlation analysis.
- L2 escalation report.

## Tools and Technologies

- Python 3
- CSV
- KQL
- Microsoft Defender XDR Advanced Hunting schema
- Sysmon event concepts
- Windows Security event concepts
- MITRE ATT&CK

## Limitations

This is a local educational simulation using synthetic telemetry.

- No real Windows endpoint was monitored.
- No live Sysmon or EDR telemetry was collected.
- No production SIEM was connected.
- KQL queries are examples and have not been tested in a live workspace.
- Documentation-only IP addresses are used in the dataset.
- Suspicious activity is not equivalent to confirmed compromise.

## Learning Outcomes

This project demonstrates familiarity with endpoint telemetry concepts, investigation workflows, event correlation, detection logic, MITRE ATT&CK mapping and SOC incident documentation.
