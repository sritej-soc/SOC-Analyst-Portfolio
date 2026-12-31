# SOC Analyst Portfolio

Hands-on cybersecurity projects focused on Security Operations Center (SOC) monitoring, alert triage, endpoint and network investigation, incident response, and threat intelligence.

## About Me

I am a B.Tech Cybersecurity student (2027 graduate) building practical skills for an entry-level SOC Analyst role.

My learning focus includes security monitoring, Windows and Linux security, identity and authentication, log analysis, incident investigation, threat intelligence, and clear technical reporting.

This portfolio documents my lab work, investigation methodology, evidence, detection logic, and lessons learned. It is a learning portfolio; it does not claim professional SOC employment or production incident-response experience.

## Projects

### Project 01 — SOC Monitoring and Incident Investigation

**Status: Initial local simulation published**

A local SOC workflow simulation using synthetic Windows Security events. The project demonstrates how an L1 analyst can identify repeated authentication failures followed by a successful login, review the related evidence, create a simulated alert, and document investigation and escalation.

**Topics and deliverables**
- Synthetic Windows Security event dataset (including Event IDs 4625 and 4624).
- Microsoft Sentinel-compatible KQL detection and investigation queries.
- Local Python detection simulation and JSON alert output.
- Alert acknowledgement workflow.
- Incident report, L2 escalation report, and shift handover.
- SOC metrics and client reporting examples.
- Simulated log-source health checks and onboarding documentation.
- MITRE ATT&CK mapping for potential brute-force and valid-account activity.

[Open Project 01](./Project-01-SOC-Monitoring/)

**Scope note:** This project uses synthetic data. The KQL files are authored for Microsoft Sentinel but have not been executed in a live Sentinel workspace. The Python detection and health-check scripts run locally; they are not a production SIEM or real log-ingestion service.

### Project 02 — Windows Endpoint Security Investigation

**Planned**

A controlled endpoint investigation covering Windows security telemetry, process execution, PowerShell activity, suspicious behaviour indicators, event correlation, investigation timelines, and reporting.

### Project 03 — Phishing Email Investigation and Response

**Planned**

A defensive email investigation covering message-header review, sender and domain analysis, URL and attachment triage, indicators of compromise, user impact assessment, and response recommendations.

### Project 04 — Threat Intelligence and Vulnerability Advisory

**Planned**

A threat-intelligence workflow covering vulnerability research, CVE and CISA KEV review, threat-actor and campaign research, IOC analysis, MITRE ATT&CK mapping, detection guidance, and mitigation recommendations.

## Investigation Approach

For each lab, I aim to:

1. Understand the alert or reported activity.
2. Identify the relevant evidence sources.
3. Collect and validate available telemetry.
4. Build an event timeline and correlate related activity.
5. Assess impact and distinguish confirmed facts from hypotheses.
6. Document findings, limitations, and confidence.
7. Recommend containment, escalation, or further investigation as appropriate.

## Tools and Technologies

Tools used or explored across the portfolio include Python, Windows Event Logs, Sysmon, PowerShell, Linux authentication logs, KQL, MITRE ATT&CK, CSV, JSON, Git, and GitHub. Additional tools will be listed in each project only when actually used.

## Evidence and Accuracy

- Lab data is synthetic or generated in a controlled environment and is labelled accordingly.
- Reserved documentation IP addresses are not represented as real attacker infrastructure.
- Queries are distinguished from queries that have actually been executed.
- Simulated workflows are not represented as production integrations.
- Investigation conclusions are limited to the evidence available.

## Portfolio Goal

To demonstrate foundational SOC Analyst L1 capabilities through repeatable labs, structured alert triage, evidence-based investigation, accurate documentation, and clear communication.
