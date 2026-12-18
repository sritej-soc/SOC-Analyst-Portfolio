# INV-011: Linux Privilege Activity Investigation

## 1. Objective
Investigate privilege-related activity on an Ubuntu Linux system, including permission-denied operations, sudo execution and authentication records.

## 2. Environment
- Operating System: Ubuntu
- Hostname: monkey-pirate
- User account: monkey-god
- Log sources: `/var/log/auth.log` and systemd journal
- Evidence collection window: 18 December 2026, 06:00–07:15 UTC

## 3. Evidence Collected
- `INV-011-Full-Journal.log` — full journal export.
- `INV-011-Relevant-Events.log` — filtered investigation extract.
- Terminal output from controlled permission and sudo tests.

## 4. Observations

### A. Permission-denied operations
- Attempted to create a file under `/root` without sudo.
- Attempted to read `/etc/shadow` without sudo.
- Both operations returned `Permission denied` in the terminal.
- Corresponding audit records were not established in the collected journal extract.

### B. Successful privilege elevation
- `sudo id` returned `uid=0(root)`.
- The account `monkey-god` belongs to the `sudo` group.
- `sudo -l` showed `(ALL : ALL) ALL`, indicating unrestricted sudo command permissions after authentication.

### C. Non-interactive sudo failure
- `sudo -n id` returned `sudo: interactive authentication is required`.
- This indicates that sudo could not obtain the required authentication interactively.
- It does not, by itself, establish an incorrect password or an authentication attack.

### D. Related authentication and account activity
- An SSH authentication failure for `monkey-god` from `127.0.0.1` was recorded.
- Earlier controlled account-management events showed creation, sudo group assignment and removal, password locking and unlocking, and deletion of `soc_labuser`.

## 5. Analysis
The account demonstrated the ability to execute commands as root through sudo.

The permission-denied operations show Linux access controls preventing an unprivileged user from accessing protected locations.

The system journal provides sudo command records and SSH authentication information. However, the denied file operations were observed in terminal output and were not independently confirmed in the collected journal evidence.

## 6. Verdict
**Classification:** Benign controlled lab activity.

**Severity:** Informational.

No confirmed unauthorized privilege escalation or malicious activity was established.

## 7. SOC Recommendations
- Monitor sudo command execution and authentication failures.
- Alert on unexpected membership changes in privileged groups.
- Investigate new accounts with administrative privileges.
- Correlate authentication events with endpoint process telemetry.
- Enable appropriate auditing when visibility into denied file access is required.
- Preserve original logs and document collection limitations.

## 8. Limitations
- Permission-denied operations were not confirmed in the collected journal.
- The investigation did not include independent process auditing or endpoint detection telemetry.
- The SSH failure from loopback does not identify an external attacker.
- The activity was intentionally generated in a controlled lab.

## 9. Skills Demonstrated
- Linux privilege investigation.
- Sudo log analysis.
- Authentication event analysis.
- Journal collection and filtering.
- Evidence preservation.
- Timeline reconstruction.
- SOC investigation documentation.