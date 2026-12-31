
# SOC Monitoring and Incident Investigation Lab

## Project Overview

A practical Security Operations Center (SOC) laboratory
designed to simulate security monitoring, detection,
alert triage, incident investigation and reporting.

The project uses synthetic Windows security telemetry
and Microsoft Sentinel-compatible KQL detection queries.

## Objectives

- Analyze Windows Security Event Logs.
- Detect suspicious authentication activity.
- Identify repeated failed login attempts.
- Correlate failed and successful authentication.
- Develop detection queries using KQL.
- Generate and investigate simulated SOC alerts.
- Map suspicious activity to MITRE ATT&CK.
- Prepare incident and escalation reports.
- Perform simulated security log ingestion health checks.

## Technologies

- Python 3
- Microsoft Sentinel KQL
- Windows Security Event IDs
- MITRE ATT&CK
- CSV and JSON
- Git and GitHub

## Investigation Scenario

Eight failed authentication attempts against
john.doe were followed by successful authentication
from the same simulated source IP.

The activity was identified for further investigation.

## Detection Logic

- Event ID 4625: Failed authentication.
- Event ID 4624: Successful authentication.
- Minimum five failed attempts.
- Successful login within 30 minutes.
- Same account, IP and computer.

## Investigation Findings

- Target account: john.doe
- Source IP: 203.0.113.50
- Host: WIN-CLIENT-01
- Failed attempts: 8
- Successful login: Yes

## MITRE ATT&CK

- T1110: Brute Force (potential)
- T1078: Valid Accounts (potential)

## Project Deliverables

- Windows security event dataset.
- KQL investigation queries.
- Detection rule.
- Simulated SOC alert.
- Incident investigation report.
- L2 escalation report.
- Shift handover report.
- SOC metrics report.
- Weekly client security report.
- Client onboarding checklist.
- Log ingestion health-check report.

## Limitations

This project uses synthetic security events.
It does not connect to a production SIEM.

KQL queries are authored for Microsoft Sentinel
but have not been executed in a live Sentinel workspace.

The detection engine is a local Python simulation.

## Learning Outcomes

Practical understanding of L1 SOC workflows,
authentication investigations, detection logic,
security reporting and monitoring health checks.

