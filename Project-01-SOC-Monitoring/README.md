# Project 01 — SOC Monitoring and Incident Investigation

## 1. Project Overview

This project is a local SOC workflow simulation built to practise selected L1 monitoring and investigation tasks. It uses a synthetic Windows Security event dataset, Microsoft Sentinel-compatible KQL query files, and Python scripts that simulate detection and basic alert handling.

It demonstrates an investigation workflow; it is not a live Microsoft Sentinel deployment or a production SOC environment.

## 2. Objectives

- Review Windows authentication event data.
- Identify repeated failed logons followed by a successful logon.
- Write KQL queries for investigation and detection.
- Generate a local simulated alert using Python.
- Acknowledge and document an alert.
- Prepare incident, escalation, and shift-handover reports.
- Demonstrate example SOC metrics and log-source health checks.
- Map potential behaviours to MITRE ATT&CK.

## 3. Scenario

The synthetic dataset contains eight failed logon events (Event ID 4625) for the account `john.doe`, followed by a successful logon (Event ID 4624) from the same simulated source IP and host within the detection window.

The source address `203.0.113.50` belongs to a documentation-only IP range. It is not evidence of a real attacker or a real external host.

## 4. Detection Logic

The local Python simulation groups events by account, source IP, and computer. It looks for at least five failed logons and a subsequent successful logon within 30 minutes for the same group.

Relevant Windows event IDs in the sample:
- **4625** — An account failed to log on.
- **4624** — An account was successfully logged on.
- **4648** — A logon was attempted using explicit credentials.
- **4672** — Special privileges were assigned to a new logon.
- **4634** — An account was logged off.

Event 4648 does not, by itself, prove credential theft or successful authentication.

## 5. MITRE ATT&CK Context

- **T1110 — Brute Force:** potential mapping for repeated failed authentication attempts.
- **T1078 — Valid Accounts:** potential mapping for the subsequent successful logon.

These are investigative hypotheses, not confirmed attacker techniques. The event sequence alone does not establish malicious intent or account compromise.

## 6. Workflow and Deliverables

1. Generate the synthetic event dataset.
2. Review the CSV event records.
3. Author KQL investigation and detection queries.
4. Run the local Python detection simulation.
5. Review the generated JSON alert.
6. Acknowledge the simulated alert.
7. Record findings and unresolved questions.
8. Prepare L2 escalation and shift-handover documentation.
9. Generate example SOC metrics and a client-facing report.
10. Run a simulated log-source health check.

Key files are organised in:
- `Data/` — synthetic event data and source-status input.
- `Queries/` — KQL investigation queries.
- `Detection-Rules/` — detection-rule query.
- `Reports/` — incident, escalation, handover, metrics, and health-check reports.
- `Documentation/` — architecture and onboarding notes.
- `Evidence/` — generated alert evidence and screenshots, where present.

## 7. Tools

- Python 3 for local simulation scripts.
- CSV and JSON for sample telemetry and alert output.
- KQL query files written for Microsoft Sentinel-style investigation.
- MITRE ATT&CK for behavioural mapping.
- Git and GitHub for version control and portfolio publication.

## 8. Limitations

- All event records are synthetic.
- No Windows endpoint or production log source is connected.
- No Azure or Microsoft Sentinel workspace is used in this lab.
- KQL queries are authored but have not been executed or validated in Sentinel.
- Detection and health-check logic are local Python simulations.
- The simulated source-status values are illustrative and do not represent real connector telemetry.
- The generated alert is not a confirmed security incident.

## 9. Learning Outcomes

This lab provides practice in authentication-event analysis, basic correlation logic, alert triage, investigation documentation, escalation writing, shift handover, and monitoring-health concepts. It does not substitute for hands-on experience operating a production SIEM.
