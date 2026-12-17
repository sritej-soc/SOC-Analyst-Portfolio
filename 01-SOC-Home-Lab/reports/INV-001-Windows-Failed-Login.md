# INV-001 — Windows Failed Login Investigation

**Project:** SOC Home Lab & Security Monitoring  
**Status:** Initial investigation documented  
**Data classification:** Real controlled lab event

## 1. Objective
Investigate a failed Windows authentication attempt using
Windows Security Event Logs.

## 2. Environment
- Operating system: Windows 10 ARM64 VM
- Tool: Windows Event Viewer
- Log source: Windows Security

## 3. Observed Evidence

| Attribute | Observed value |
|---|---|
| Event ID | 4625 |
| Event description | Failed logon |
| Logon Type | 2 — Interactive |
| Source Network Address | 127.0.0.1 |
| Test | One intentionally incorrect local login |

## 4. Analysis

Event ID 4625 records an unsuccessful logon.

Logon Type 2 indicates an interactive local logon.

127.0.0.1 is the loopback address. It identifies the local
machine rather than an external network source.

The evidence is consistent with the controlled login failure
generated during this lab exercise.

## 5. Verdict

Benign controlled lab activity.

Severity: Informational.

This single event does not establish malicious activity.

## 6. Recommended Investigation

- Correlate nearby Event IDs 4624 and 4625.
- Check for repeated failures against the account.
- Review source addresses and logon types.
- Investigate subsequent process and network activity.
- Escalate if evidence suggests account compromise.

## 7. Limitations

Only one controlled event was examined.
No conclusion about unrelated authentication activity is made.

## 8. Evidence

Event Viewer screenshot: pending addition to screenshots/.

## 9. Learning Outcomes

- Located Event ID 4625.
- Identified interactive logon type.
- Interpreted a loopback source address.
- Documented a controlled authentication investigation.
