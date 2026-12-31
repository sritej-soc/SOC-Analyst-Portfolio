# Project 04 — Threat Intelligence and Vulnerability Advisory

## Overview

This project demonstrates an end-to-end threat intelligence and vulnerability management workflow using the historical Log4Shell vulnerability (CVE-2021-44228).

It combines public threat research, synthetic asset inventory, vulnerability prioritisation, IOC assessment, MITRE ATT&CK mapping, SIEM hunting queries, incident investigation and stakeholder reporting.

## Objectives

- Understand the threat intelligence lifecycle.
- Research CVEs, CVSS, CWE and CPE.
- Assess vulnerabilities using CISA KEV context.
- Build and assess a fictional enterprise asset inventory.
- Analyse behavioural indicators and threat campaign reporting.
- Map documented behaviour to MITRE ATT&CK.
- Develop SIEM hunting queries using KQL.
- Correlate application, network, endpoint and identity evidence.
- Produce SOC L1 incident and L2 escalation reports.
- Develop remediation plans and verification checklists.
- Produce threat intelligence and management advisories.

## Project Structure

| Directory | Contents |
|---|---|
| Analysis | Vulnerability prioritisation and correlation |
| CVE-Research | CVE and KEV assessments |
| Data | Synthetic asset and event datasets |
| Documentation | Processes and technical references |
| IOC | Indicator assessment |
| MITRE-ATTACK | ATT&CK mapping |
| Queries | KQL hunting queries |
| Reports | Incident, remediation and management reports |
| Scripts | Python analysis and automation |
| Threat-Reports | Campaign research and threat briefs |

## Investigation Scenario

The project uses Log4Shell as a case study and a fictional organisation named ExampleCorp for asset-risk exercises. ExampleCorp and its asset inventory are fictional.

The simulated incident contains application, network, endpoint, file and identity events.

The synthetic scenario illustrates how an analyst can correlate different evidence sources and prepare an escalation for suspicious activity. It does not represent a real security incident.

## Key Deliverables

1. CVE research and vulnerability assessment.
2. CISA KEV assessment.
3. Vulnerability prioritisation.
4. IOC assessment.
5. Threat campaign profile.
6. MITRE ATT&CK mapping.
7. KQL hunting queries.
8. Multi-source correlation timeline.
9. SOC L1 incident report.
10. L2 escalation handover.
11. Vulnerability remediation tracker.
12. Threat intelligence brief.
13. Vulnerability advisory.
14. Executive management summary.

## Tools and Technologies

- Python 3
- CSV datasets
- Microsoft Defender XDR Advanced Hunting KQL
- MITRE ATT&CK
- CVE and CVSS
- CISA KEV
- Apache Log4j security advisories
- Git and GitHub

## Validation and Limitations

Python scripts and datasets are intended for local training and analysis.

The KQL queries are authored examples and have not been executed against a live Microsoft Defender XDR or Microsoft Sentinel tenant.

All fictional asset and correlation data are synthetic.

No real attack, production compromise, live malware analysis, vulnerability scan or remediation has been performed.

Public threat reporting is used as research material; attribution is not generalised beyond the specific reports.

## Learning Outcomes

This project provides practical experience in:

- Research and assess vulnerabilities.
- Convert threat intelligence into detection opportunities.
- Understand enterprise security telemetry.
- Correlate multiple evidence sources.
- Document investigation findings.
- Escalate suspicious activity.
- Communicate risk and remediation requirements.
- Produce structured SOC documentation.

## References

- NVD: https://nvd.nist.gov/vuln/detail/CVE-2021-44228
- CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Apache Log4j Security: https://logging.apache.org/log4j/2.x/security.html
- MITRE ATT&CK: https://attack.mitre.org/
- Microsoft Defender XDR Advanced Hunting: https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview

---

**Portfolio project:** Threat Intelligence and Vulnerability Advisory  
**Environment:** Local training environment with synthetic evidence  
**Status:** Prepared for publication
