# INV-005 – Local Administrators Group Membership Change

## 1. Objective
Investigate a Windows security event recording an account being added to the local Administrators group.

## 2. Lab Activity
A controlled privilege-change activity was performed in the Windows lab by adding `SOC-LabUser` to the local Administrators group.

## 3. Evidence
- Event ID: 4732
- Member added: SOC-LabUser
- Target group: Administrators
- Initiating account: monkey
- Timestamp: 12/17/2026 2:18:24 AM
- Original event log: INV-005-Admin-Group-Change.evtx
- Screenshot: INV-005-4732-Admin-Group.png

## 4. Investigation Findings
Event ID 4732 recorded the addition of a member to a local security-enabled group.

The event identified `monkey` as the initiating account and `Administrators` as the target group. The member SID was verified as belonging to `SOC-LabUser`.

## 5. Security Impact
Membership in the local Administrators group grants powerful privileges, potentially allowing software installation, system configuration changes, and access to protected system resources.

## 6. SOC Analyst Assessment
This was an intentionally generated lab event.

In a real environment, the analyst should verify:
- Whether the privilege change was authorized.
- Whether an approved change request exists.
- Why the account required administrator privileges.
- Whether the account performed privileged actions afterward.
- Whether other suspicious activity occurred around the same time.

## 7. Recommended Actions
- Validate the change with the system owner.
- Review related account and authentication events.
- Investigate subsequent privileged activity.
- Remove unauthorized administrator membership through approved procedures.
- Escalate if the change is unauthorized or associated with suspicious activity.

## 8. Conclusion
The investigation demonstrated how Windows Event ID 4732 can identify local group membership changes that may increase system privileges.

This was a controlled lab demonstration, not evidence of a real-world compromise.
