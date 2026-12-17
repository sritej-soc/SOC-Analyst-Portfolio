# INV-006 – Windows User Account Disabled

## 1. Objective
Investigate a Windows security event recording a user account being disabled.

## 2. Lab Activity
A controlled account-management activity was performed in the Windows lab by disabling the account `SOC-LabUser`.

## 3. Evidence
- Event ID: 4725
- Target account: SOC-LabUser
- Initiating account: monkey
- Timestamp: 12/17/2026 2:42:11 AM
- Original event log: INV-006-Account-Disabled.evtx
- Screenshot: INV-006-4725-Account-Disabled.png

## 4. Investigation Findings
Windows Event ID 4725 records a user account being disabled.

The event identifies `SOC-LabUser` as the target account and `monkey` as the initiating account.

## 5. Security Impact
Disabling an account prevents the user from authenticating normally. Unauthorized account disabling may disrupt business operations or indicate malicious activity.

## 6. SOC Analyst Assessment
This was an intentionally generated lab event.

In a real environment, the analyst should:
- Verify whether the action was authorized.
- Check for an approved change request or employee offboarding record.
- Review the initiating account's activity.
- Investigate related account changes and authentication events.
- Determine whether the disabled account belongs to a critical service or user.

## 7. Recommended Actions
- Confirm the action with the system owner.
- Review relevant authentication and account-management logs.
- Escalate unauthorized account disabling.
- Restore the account only after authorization and impact assessment.

## 8. Conclusion
The investigation demonstrated how Windows Event ID 4725 can identify account-disabling activity and support SOC investigations.

This was a controlled lab demonstration, not evidence of a real-world compromise.
