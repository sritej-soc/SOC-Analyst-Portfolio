# INV-004 – Local Security Group Membership Change

## 1. Objective
Investigate a Windows security event recording a user being added to a local security-enabled group.

## 2. Lab Activity
In a controlled Windows lab environment, the account `SOC-LabUser` was added to the local `Remote Desktop Users` group.

## 3. Evidence
- Event ID: 4732
- Member added: SOC-LabUser
- Target group: Remote Desktop Users
- Initiating account (Subject): monkey
- Original event log: `INV-004-Group-Membership-Change.evtx`
- Screenshot: `INV-004-4732-Group-Membership.png`

## 4. Investigation Findings
Event ID 4732 indicates that a member was added to a local security-enabled group.

The event identifies `monkey` as the account that performed the change and `SOC-LabUser` as the account added to `Remote Desktop Users`.

Membership in this group can allow an account to sign in through Remote Desktop, subject to applicable system policies and network configuration.

## 5. Security Impact
Unexpected changes to Remote Desktop group membership can create an unauthorized remote-access path and increase the attack surface.

## 6. SOC Analyst Assessment
This was an intentionally generated lab event. In a real environment, the analyst should verify:
- Whether the change was authorized.
- Whether a valid change request (CRQ) exists.
- Who initiated the change and when.
- Whether the account subsequently used Remote Desktop.
- Whether other suspicious account or endpoint activity occurred.

## 7. Recommended Actions
- Validate the change with the system owner.
- Review related account and authentication events.
- Check subsequent Remote Desktop logons.
- Remove unauthorized group membership after approval and according to incident-response procedures.
- Escalate if the change is unauthorized or linked to suspicious activity.

## 8. Conclusion
The investigation identified a local security group membership change through Windows Event ID 4732. The event demonstrates how SOC analysts can monitor and investigate changes that may affect remote access.

This is a controlled lab demonstration, not evidence of a real-world compromise.
