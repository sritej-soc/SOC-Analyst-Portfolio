# INV-012 — Windows Endpoint Activity Investigation

## Objective
Investigate Windows authentication activity, process creation and PowerShell script-block telemetry using native Windows event logs.

## Environment
- Operating system: Windows 10 Pro ARM64
- Host: Windows lab VM
- Evidence sources: Security.evtx and PowerShell Operational logs
- Relevant event IDs: 4625, 4688, 4104

## Findings

### 1. Authentication — Event ID 4625
Two failed interactive logons were identified.

- Account `monkey`: failed login consistent with a controlled incorrect-password test.
- Account `SOC-LabUser`: failed login at an earlier time. Its origin is unknown and remains unattributed.

Both records show Logon Type 2 and substatus `0xC000006A`, indicating a bad password.

### 2. Process creation — Event ID 4688
Sampled processes included:
- sppsvc.exe
- taskhostw.exe
- MpSigStub.exe
- AM_Delta_Patch_1.467.49.0.exe
- wuaucltcore.exe

These names and paths are consistent with Windows system and update activity. The available extract does not provide sufficient context to independently verify every process or its parent process.

### 3. PowerShell — Event ID 4104
The sampled script blocks contained Windows networking module code associated with CIM cmdlet generation. No malicious script execution was established from this sample.

## Assessment
No confirmed malicious activity was identified. The failed login for `monkey` is consistent with controlled testing. The `SOC-LabUser` event remains unattributed and should not be dismissed without additional context.

## Severity
Low / Informational for this lab investigation. The unattributed authentication event requires follow-up.

## Recommended follow-up
1. Establish whether `SOC-LabUser` is an expected local account.
2. Review nearby successful and failed logons.
3. Correlate process creation with parent processes, user sessions and timestamps.
4. Review complete PowerShell script-block records if suspicious activity is suspected.
5. Preserve original event logs for deeper investigation.

## Limitations
This assessment uses a compact selection of events, not a complete forensic image or full event-log timeline. Process legitimacy and the origin of the unattributed login have not been conclusively established.

## Skills demonstrated
- Windows Event Viewer and event-log collection
- Authentication failure analysis
- Process creation investigation
- PowerShell script-block review
- Evidence-based incident assessment
- Documentation of uncertainty and limitations