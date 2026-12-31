# SOC L2 Escalation Handover

## Escalation Details

- Case ID: TI-LOG4-001
- Priority: P1
- Severity: High
- Escalating team: SOC L1
- Receiving team: SOC L2
- Affected host: WEB-APP-01
- Suspected vulnerability: CVE-2021-44228
- Current status: Escalated
- Evidence type: Synthetic training records

## Reason for Escalation

Multiple suspicious events appear in the same investigation timeline:

1. Suspicious JNDI-pattern application request.
2. Unexpected outbound LDAP connection.
3. Java spawning PowerShell.
4. Simulated payload file creation and execution.
5. Privileged authentication.
6. New privileged domain-account creation.
7. Ngrok execution and unexpected outbound HTTPS.
8. Unusual resource activity.

The combination requires deeper investigation.

## Evidence Provided

- Data/log4shell_correlation_events.csv
- Analysis/log4shell_correlated_timeline.csv
- Reports/Log4Shell-Correlation-Investigation.md
- Reports/SOC-L1-Incident-Handling-Report.md
- MITRE-ATTACK/Log4Shell-ATTACK-Mapping.csv

## Requested L2 Investigation

1. Validate whether Log4j Core is installed and vulnerable.
2. Determine whether exploitation actually occurred.
3. Validate the process tree and suspicious file.
4. Review endpoint protection changes.
5. Investigate privileged account activity.
6. Determine whether lateral movement occurred.
7. Check for persistence and command-and-control activity.
8. Establish the affected asset scope.
9. Recommend containment and recovery actions.

## Evidence Gaps

- No live endpoint telemetry.
- No real network packet capture.
- No actual payload or file hash.
- No verified identity-provider records.
- No confirmed asset ownership.
- No real administrator confirmation.

## L1 Recommendation

Keep the case open pending L2 validation.

Do not classify the activity as a confirmed compromise until sufficient evidence is obtained.

## Handover Statement

SOC L1 identified multiple correlated suspicious events associated with a simulated potentially vulnerable application server. The available evidence has been preserved in the training project and is provided for L2 validation. The relationship between the events and the existence of an actual compromise remain unconfirmed.
