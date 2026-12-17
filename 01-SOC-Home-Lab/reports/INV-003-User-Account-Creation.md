# INV-003 — Windows User Account Creation Investigation

## Objective
Investigate a newly created local Windows user account.

## Lab Environment
- Platform: Windows 10 Pro ARM64 VM
- Log source: Windows Security Event Log
- Event ID: 4720
- Collection tool: Windows Event Viewer

## Activity Generation
Created a test local account using PowerShell:
`net user SOC-LabUser [REDACTED] /add`

## Evidence
- Event ID: 4720
- Target Account: SOC-LabUser
- Subject Account: monkey
- Timestamp: 12/17/2026 11:48:11 AM
- Export: INV-003-User-Account-Creation.evtx

## Analysis
The account `monkey` created a new local account named `SOC-LabUser`.

## Verdict
Benign controlled lab activity.

## SOC Relevance
Unexpected account creation can indicate unauthorized account creation or persistence.

## Recommended Investigation
- Verify whether account creation was authorized.
- Check group membership.
- Review subsequent logons by the new account.
- Investigate privilege changes.
- Correlate with process creation events.

## Limitations
This was a controlled activity on a personal Windows VM, not a real security incident.
