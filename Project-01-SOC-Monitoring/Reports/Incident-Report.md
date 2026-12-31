
# SOC Incident Investigation Report

## Incident Information

- Incident ID: SOC-2026-001
- Alert: Multiple Failed Logins Followed by Success
- Severity: Medium (initial simulated severity)
- Status: Under Investigation
- Analyst: SOC L1 Analyst
- Environment: Local synthetic lab

## Executive Summary

Eight failed authentication attempts were recorded
against the account john.doe, followed by a
successful authentication from the same source IP.

This activity may indicate password guessing or
potential account compromise.

## Evidence

- Target account: john.doe
- Source IP: 203.0.113.50
- Host: WIN-CLIENT-01
- Failed authentication events: 8
- Successful authentication: Yes
- Event IDs: 4625, 4624, 4648, 4634

## MITRE ATT&CK

- T1110: Brute Force (potential)
- T1078: Valid Accounts (potential)

## Investigation Findings

Repeated failed authentication attempts followed
by successful authentication were identified.

The source IP and account require further validation.

## Outstanding Investigation Tasks

1. Verify source IP ownership.
2. Confirm login legitimacy with the employee.
3. Review endpoint telemetry.
4. Investigate subsequent account activity.
5. Review privileged access and related sessions.

## Analyst Assessment

Potential account compromise.

Current evidence is insufficient to confirm
a true positive.

## Recommended Action

Escalate to L2 if unauthorized access is
identified or cannot be ruled out under the
applicable incident response playbook.

