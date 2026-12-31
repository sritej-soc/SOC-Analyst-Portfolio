# SOC Analyst Portfolio

Hands-on cybersecurity projects focused on Security Operations Center (SOC) monitoring, alert triage, endpoint and network investigation, incident response, and threat intelligence.

## About Me

I am a B.Tech Cybersecurity student (2027 graduate) building practical skills for an entry-level SOC Analyst role.

My learning focus includes security monitoring, Windows and Linux security, identity and authentication, log analysis, incident investigation, threat intelligence, and clear technical reporting.

This portfolio documents my lab work, investigation methodology, evidence, detection logic, and lessons learned. It is a learning portfolio; it does not claim professional SOC employment or production incident-response experience.

## Projects

### Project 01 — SOC Monitoring and Incident Investigation

**Status: Published**

A local SOC workflow simulation using synthetic Windows Security events. Demonstrates authentication-failure analysis, alert creation, investigation, escalation and reporting.

**Topics and deliverables**
- Synthetic Windows Security event dataset.
- Microsoft Sentinel-compatible KQL queries.
- Python detection simulation and JSON alert.
- Alert acknowledgement workflow.
- Incident and L2 escalation reports.
- Shift handover and SOC metrics.
- Simulated health checks and onboarding documentation.

[Open Project 01](./Project-01-SOC-Monitoring/)

### Project 02 — Windows Endpoint Security Investigation

**Status: Published**

A simulated endpoint investigation covering suspicious PowerShell execution, process relationships, file creation, registry persistence, network activity and evidence correlation.

**Topics and deliverables**
- Synthetic Windows and Sysmon-style telemetry.
- Process tree and timeline analysis.
- PowerShell investigation.
- Persistence investigation.
- MITRE ATT&CK mapping.
- Defender XDR hunting queries.
- Incident and L2 escalation reports.

[Open Project 02](./Project-02-Windows-Endpoint-Investigation/)

### Project 03 — Phishing Email Investigation and Response

**Status: Published**

A simulated phishing investigation covering email headers, sender identity, suspicious URLs, attachment metadata, social engineering, IOC assessment and response planning.

**Topics and deliverables**
- Email-header analysis.
- Sender and Reply-To investigation.
- URL and domain triage.
- Attachment metadata assessment.
- IOC register.
- Email detection queries.
- Evidence correlation and incident reporting.
- L2 escalation and response playbook.

[Open Project 03](./Project-03-Phishing-Investigation/)

### Project 04 — Threat Intelligence and Vulnerability Advisory

**Status: Prepared for publication**

A Log4Shell (CVE-2021-44228) case study demonstrating vulnerability research, CISA KEV assessment, asset prioritisation, threat campaign research, IOC analysis, ATT&CK mapping and detection engineering.

**Topics and deliverables**
- CVE, CVSS, CWE and CPE research.
- CISA Known Exploited Vulnerabilities assessment.
- Fictional enterprise asset inventory.
- Automated vulnerability assessment using Python.
- IOC assessment and threat campaign profile.
- MITRE ATT&CK mapping.
- Five Microsoft Defender XDR KQL hunting queries.
- Multi-source synthetic evidence correlation.
- SOC L1 investigation and L2 escalation.
- Remediation tracker and verification plan.
- Threat intelligence brief and vulnerability advisory.
- Executive management summary.

[Open Project 04](./Project-04-Threat-Intelligence/)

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

Tools used or explored across the portfolio include Python, Windows Event Logs, Sysmon, PowerShell, Linux authentication logs, KQL, MITRE ATT&CK, CSV, JSON, Git and GitHub.

Additional tools are listed in individual projects only when actually used.

## Evidence and Accuracy

- Lab data is synthetic or generated in a controlled environment and labelled accordingly.
- Reserved documentation IP addresses are not represented as real attacker infrastructure.
- Authored queries are distinguished from queries executed in live environments.
- Simulated workflows are not represented as production integrations.
- Investigation conclusions are limited to the evidence available.

## Portfolio Goal

To demonstrate foundational SOC Analyst L1 capabilities through repeatable labs, structured alert triage, evidence-based investigation, accurate documentation and clear communication.
