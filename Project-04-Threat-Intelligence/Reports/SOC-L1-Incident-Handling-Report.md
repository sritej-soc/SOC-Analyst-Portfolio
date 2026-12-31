# SOC L1 Incident Handling Report

## Case Information

| Field | Value |
|---|---|
| Case ID | TI-LOG4-001 |
| Alert | Possible Log4Shell Exploitation |
| Severity | High |
| Priority | P1 |
| Affected host | WEB-APP-01 |
| Related CVE | CVE-2021-44228 |
| Initial ATT&CK mapping | T1190 |
| Analyst role | SOC L1 |
| Status | Escalated to L2 |
| Evidence environment | Synthetic training data |

## 1. Alert Summary

The simulated detection identified a suspicious sequence involving an application server, outbound network activity, Java spawning PowerShell, file creation, privileged authentication and domain-account creation.

The sequence warrants further investigation because multiple telemetry categories contain related suspicious events.

## 2. Initial Triage

The analyst reviewed:

- Application request activity.
- Outbound LDAP and HTTPS connections.
- Java and PowerShell process activity.
- File creation and execution.
- Privileged authentication.
- Domain-account creation.
- Ngrok process execution.
- Unusual resource activity.

## 3. Evidence Reviewed

Primary evidence:
- Data/log4shell_correlation_events.csv
- Analysis/log4shell_correlated_timeline.csv
- Reports/Log4Shell-Correlation-Investigation.md

Supporting research:
- CVE-2021-44228 vulnerability research.
- CISA KEV assessment.
- Threat campaign profile.
- MITRE ATT&CK mapping.
- Detection engineering reference.

## 4. Analysis

The sequence is consistent with a possible application exploitation and post-compromise scenario.

However:
- The events are synthetic.
- No original victim logs were collected.
- The application version was not independently verified.
- No binary or file hash was available.
- No administrator confirmation was obtained.
- Causality between the initial request and later activity is not established.

## 5. L1 Decision

Disposition: Suspicious activity requiring L2 investigation.

The case should not be closed as a false positive or declared a confirmed compromise based on the available training evidence.

## 6. Recommended Actions for L2

1. Validate the vulnerable application and Log4j Core version.
2. Examine original application and network logs.
3. Reconstruct the process execution chain.
4. Analyse the created file and obtain its hash.
5. Validate privileged authentication and account creation.
6. Determine whether other systems were affected.
7. Assess containment and remediation requirements.

## 7. Final Status

Escalated to L2 for validation.

This is a simulated SOC investigation and does not represent a real incident response.
