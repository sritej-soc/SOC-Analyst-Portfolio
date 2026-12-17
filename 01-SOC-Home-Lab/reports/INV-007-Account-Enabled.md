# INV-007 – Local Account Enabled

## Objective
Investigate a Windows account-enabled event and identify the account affected and the account that performed the action.

## Event Details
- Event ID: 4722
- Target Account: SOC-LabUser
- Subject Account: monkey
- Timestamp: 2026-12-18 03:07:55

## Activity
The SOC-LabUser account was re-enabled on the Windows lab machine.

## Investigation Findings
Windows Security Event ID 4722 records that a user account was enabled. The event identifies SOC-LabUser as the target account and monkey as the subject account that performed the action.

## Assessment
The event is consistent with the planned lab activity following the account-disable investigation INV-006.

No malicious activity is established by this event alone.

## Evidence
- Screenshot: `../screenshots/INV-007-4722-Account-Enabled.png`
- Original event log: `../logs/INV-007-Account-Enabled.evtx` (retained locally)

## Limitations
This is a controlled lab activity. The event alone does not establish whether an account-enabling action would be authorized in a real environment. Authorization should be checked against the change request or approved activity.

## Analyst Conclusion
The SOC-LabUser account was successfully enabled by monkey. The event was identified and recorded as part of the Windows account-management investigation series.
