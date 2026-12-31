# SOC L1 to L2 Escalation Report

## 1. Escalation Details

| Field | Details |
|---|---|
| Incident ID | PHISH-2026-001 |
| Incident Type | Suspected phishing |
| Severity | Medium — provisional |
| Escalating Team | SOC L1 |
| Receiving Team | SOC L2 / Email Security |
| Escalation Status | Recommended |
| Environment | Synthetic training environment |

## 2. Reason for Escalation

The email contains multiple suspicious characteristics:

1. Lookalike sender domain.
2. Reply-To domain differs from the visible sender domain.
3. Simulated SPF, DKIM, and DMARC failures.
4. Suspicious account-verification URL.
5. Urgency and account-suspension language.
6. Verification-themed ZIP attachment metadata.

Further investigation is required to determine whether these
indicators represent a real threat in an actual environment.

## 3. Evidence Provided by SOC L1

### Email evidence
- Sender: security-alert@micros0ft-support.example
- Recipient: john.doe@example.com
- Reply-To: account-recovery@external-mail.example
- Subject: Urgent: Your Microsoft 365 Account Will Be Suspended

### Header evidence
- SPF: FAIL (simulated)
- DKIM: FAIL (simulated)
- DMARC: FAIL (simulated)
- Return-Path differs from the visible sender domain.

### URL evidence
https://login-micros0ft-support.example/verify

### Attachment evidence
- Filename: Microsoft_Account_Verification.zip
- Size: 24,576 bytes
- SHA-256: Placeholder only; not a real calculated hash.

### Social-engineering evidence
- Urgency-based language.
- Account suspension threat.
- Request to verify account information.

## 4. Investigation Already Performed by L1

- Reviewed the synthetic email.
- Examined supplied header fields.
- Reviewed simulated email authentication results.
- Analysed the URL structure without opening it.
- Reviewed attachment metadata without executing a file.
- Identified social-engineering indicators.
- Extracted training IOCs.
- Prepared the phishing incident report.

## 5. L2 Investigation Requirements

Please investigate the following using authorised production
telemetry, if this were a real incident:

### A. Email delivery and scope
- Did the original message reach the recipient's mailbox?
- Were similar messages delivered to other users?
- Are there related messages with the same sender, subject,
  Message-ID, or URL?
- Was the message quarantined, reported, or deleted?

### B. User interaction
- Did the recipient open the email?
- Did the recipient click the URL?
- Was any credential submission recorded?
- Was the attachment downloaded or opened?

### C. Identity investigation
- Are there unusual sign-ins involving the recipient?
- Are there unexpected MFA events or authentication failures?
- Were any suspicious account changes or sessions observed?

### D. Attachment investigation
- Obtain the original attachment through approved procedures.
- Calculate its actual cryptographic hash.
- Validate its file type.
- Inspect its contents in an isolated environment.
- Check for malicious behaviour using approved analysis tools.

### E. Endpoint investigation
- Review endpoint telemetry for related file downloads.
- Check process execution and suspicious child processes.
- Review relevant network activity.
- Determine whether any persistence or execution occurred.

## 6. Recommended Actions for L2

Depending on validated findings and organisational policy:

- Confirm whether the email is malicious.
- Determine the affected-user and message scope.
- Quarantine or remove confirmed malicious messages.
- Block validated malicious indicators using approved controls.
- Coordinate with identity and endpoint teams if user interaction
  or compromise is suspected.
- Recommend account-protection measures if credentials were exposed.
- Document investigation results and final incident classification.

## 7. Important Evidence Limitations

This escalation package is synthetic training evidence.

- The .example domains are reserved documentation domains.
- The IP address 192.0.2.25 is a documentation address.
- Authentication results are simulated.
- No real email gateway or mailbox was queried.
- No live URL or domain reputation lookup was performed.
- No original attachment was available.
- No real user interaction or account compromise was established.

## 8. Escalation Summary

SOC L1 identified several phishing indicators and documented
the available evidence.

L2 is requested to validate the original email, investigate
message scope and user interaction, and correlate email,
identity, and endpoint telemetry where available.

**L1 Assessment:** Suspected phishing.
**Escalation Recommendation:** Proceed to L2 validation.
**Confirmed Compromise:** Not established.
