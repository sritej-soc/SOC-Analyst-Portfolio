# Project 03 — Phishing Email Investigation and Response

## Overview

A synthetic SOC Level 1 phishing investigation demonstrating email analysis, header inspection, URL investigation, attachment metadata review, IOC extraction, detection engineering, incident reporting and escalation.

## Objectives

- Investigate suspicious email characteristics.
- Analyse email headers and SPF, DKIM and DMARC.
- Identify suspicious sender and Reply-To domains.
- Analyse URLs and attachment metadata.
- Extract indicators of compromise.
- Develop KQL detection examples.
- Correlate evidence from multiple security sources.
- Prepare incident reports and L2 escalation documentation.
- Document response and containment recommendations.

## Tools and Technologies

- Python 3
- Microsoft Defender XDR KQL examples
- CSV
- Email header analysis
- Git and GitHub
- Markdown

## Investigation Workflow

1. Suspicious email identification.
2. Email header analysis.
3. Sender and Reply-To investigation.
4. URL and domain analysis.
5. Attachment metadata investigation.
6. Social-engineering analysis.
7. IOC extraction.
8. Detection rule development.
9. Evidence correlation.
10. SOC L1 incident reporting.
11. L2 escalation.
12. Response planning and closure documentation.

## Project Structure

- Analysis — Evidence matrix and correlation data.
- Data — Synthetic email and attachment metadata.
- Detection-Rules — KQL detection examples.
- Documentation — Response playbook and lessons learned.
- Email-Headers — Simulated email header evidence.
- IOC — Extracted training indicators.
- Reports — Investigation, escalation and closure reports.
- Scripts — Python analysis scripts.
- Evidence/Screenshots — Visual evidence of project execution.

## Key SOC Skills Demonstrated

- Phishing triage.
- Email authentication analysis.
- URL and domain investigation.
- IOC extraction.
- Detection engineering.
- Evidence correlation.
- Incident documentation.
- L1-to-L2 escalation.
- Response planning.

## Limitations

This is a synthetic training project.

- No production email gateway was connected.
- No real email was delivered.
- Authentication results are simulated.
- The `.example` domains are reserved documentation domains.
- The attachment hash is a placeholder.
- No real attachment was executed.
- No actual user interaction or account compromise was established.
- KQL queries were authored but not executed in a live workspace.
- No real containment action was performed.

## Conclusion

This project demonstrates a structured phishing investigation workflow using synthetic evidence. It showcases practical SOC investigation, detection, documentation and escalation concepts without claiming production incident-response experience.
