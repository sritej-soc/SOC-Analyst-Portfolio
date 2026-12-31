
# L2 Security Incident Escalation

## Ticket Information

- Ticket ID: SOC-2026-001
- Escalation Level: L1 to L2
- Severity: Medium - Initial Assessment
- Status: Pending L2 Investigation
- Environment: Simulated SOC Lab

## Incident Summary

Eight failed authentication attempts were observed
against john.doe, followed by a successful login
from the same source IP.

## Affected Assets

- User: john.doe
- Host: WIN-CLIENT-01
- Source IP: 203.0.113.50

## Evidence Collected

- Eight Event ID 4625 records
- One Event ID 4624 record
- One Event ID 4648 record
- One Event ID 4634 record

## MITRE ATT&CK Mapping

- T1110: Brute Force (potential)
- T1078: Valid Accounts (potential)

## Outstanding Questions

- Is the source IP authorized?
- Does the employee recognize the activity?
- Was the account used to access sensitive resources?
- Is there suspicious endpoint activity?

## Requested L2 Actions

1. Validate authentication activity.
2. Examine related endpoint and identity telemetry.
3. Check for unauthorized account access.
4. Recommend containment if compromise is confirmed.

## L1 Analyst Conclusion

Suspicious authentication sequence identified.
Account compromise is not yet confirmed.

Further investigation is required.

