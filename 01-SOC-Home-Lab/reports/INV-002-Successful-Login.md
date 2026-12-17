# INV-002 — Successful Windows Login Investigation

## Objective
Generate and investigate a successful Windows authentication event.

## Lab Environment
- Platform: Windows 10 Pro ARM64 virtual machine
- Log source: Windows Security Event Log
- Collection tool: Windows Event Viewer
- Event ID: 4624

## Activity Generation
1. Locked the Windows VM using `Win + L`.
2. Unlocked it using the local account.
3. Opened Event Viewer → Windows Logs → Security.
4. Filtered for Event ID 4624.
5. Identified the interactive login event.
6. Exported the selected event as an EVTX file.
7. Transferred the exported file to the Mac using SMB file sharing.

## Evidence
- Event ID: 4624
- Logon Type: 2 — Interactive
- Target account: monkey
- Timestamp: 12/17/2026 7:55:31 AM
- Export: `INV-002-Successful-Login.evtx`

## Analysis
The event records a successful local interactive login.

## Verdict
Benign controlled lab activity.

## Learning Outcome
Learned how to generate, locate, filter, export and transfer Windows authentication logs.

## Limitations
This is a controlled lab event, not evidence of an actual attack.
