# INV-010: Linux Account and Privilege Investigation

## 1. Objective
Investigate Linux authentication, account-management and privilege-related activities using Ubuntu authentication logs.

## 2. Environment
- Operating System: Ubuntu
- Hostname: monkey-pirate
- Log source: `/var/log/auth.log`
- Investigating account: `monkey-god`
- Test account: `soc_labuser`

## 3. Evidence Collected
- Linux authentication and sudo logs.
- Account creation and deletion records.
- Group membership modification records.
- Password lock and unlock activity.
- Root command execution records.
- SSH authentication records.

## 4. Key Findings

| Activity | Observed evidence |
|---|---|
| Account creation | `soc_labuser` created with UID 1001 |
| Privilege assignment | Added to the `sudo` group |
| Privilege removal | Removed from the `sudo` group |
| Password management | Account locked and subsequently unlocked |
| Privileged execution | Root commands executed using sudo |
| Account deletion | Test account and home directory deleted |

## 5. Timeline
All timestamps below are UTC on 18 December 2026.

- 06:10:48 — Test account created.
- 06:10:48 — Sudo group membership granted.
- 06:10:48 — Sudo group membership removed.
- 06:10:48 — Password locked and unlocked.
- 06:10:48 — Root-level commands executed.
- 06:10:49 — Test account deleted.

## 6. Security Analysis
Account creation followed by administrative group membership changes is security-relevant because unauthorized accounts may be used to obtain elevated privileges.

The sudo records identify the initiating account and commands executed. However, group membership alone does not prove that the test account used administrative privileges.

The activity was intentionally generated as part of a controlled lab exercise.

## 7. Verdict
**Classification:** Benign controlled lab activity.

**Severity:** Informational.

No confirmed malicious activity was established from this evidence.

## 8. SOC Recommendations
- Verify whether account creation was authorized.
- Review changes to privileged groups.
- Correlate account changes with authentication and endpoint activity.
- Investigate unexpected sudo usage.
- Monitor account creation followed by privilege assignment.
- Preserve relevant logs for incident investigation.

## 9. Limitations
- The investigation uses selected authentication and sudo log records.
- No independent endpoint process telemetry was correlated.
- The logs do not establish the business justification for the changes.
- A root test file was created; its removal was not confirmed by the collected evidence.

## 10. Skills Demonstrated
- Linux authentication log analysis.
- Account lifecycle investigation.
- Privilege and group membership monitoring.
- Sudo command analysis.
- Timeline reconstruction.
- Security findings documentation.