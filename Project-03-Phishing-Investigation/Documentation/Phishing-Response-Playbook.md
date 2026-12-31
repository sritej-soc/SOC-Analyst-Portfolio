# Phishing Response and Containment Playbook

## 1. Purpose

Define the SOC response workflow for investigating and handling
suspected phishing emails.

This is a training playbook. Actual actions must follow the
organisation's approved incident response procedures.

## 2. Initial Triage

SOC L1 should:

1. Record the alert or user report.
2. Identify sender, recipient, subject and message ID.
3. Examine email headers and authentication results.
4. Analyse embedded URLs without visiting suspicious links.
5. Review attachment metadata.
6. Identify urgency, impersonation and credential-harvesting indicators.
7. Extract available indicators of compromise.
8. Record evidence and investigation limitations.

## 3. User Interaction Assessment

Determine whether:

- The user received the message.
- The user opened the email.
- The user clicked an embedded URL.
- The user submitted credentials.
- The user downloaded or opened an attachment.
- Any suspicious endpoint or identity activity followed.

Do not assume user interaction without supporting telemetry
or confirmation.

## 4. Response Decision Matrix

| Finding | Recommended action |
|---|---|
| Suspicious email, no confirmed interaction | Escalate for validation; request quarantine if justified |
| Confirmed malicious email delivered | Coordinate message quarantine or removal |
| User clicked suspicious URL | Investigate browser, proxy and endpoint telemetry |
| Credentials potentially submitted | Escalate to identity/security team immediately |
| Suspicious attachment executed | Escalate to endpoint incident response |
| Similar emails sent to multiple users | Investigate campaign scope and coordinate broader containment |
| Evidence supports legitimate email | Document evidence and follow false-positive closure procedure |

## 5. Containment Options

Subject to authorisation and organisational policy:

### Email containment
- Quarantine confirmed malicious messages.
- Remove matching messages from affected mailboxes.
- Search for other recipients and related messages.

### URL and domain containment
- Block validated malicious URLs or domains using approved controls.
- Check for other communications containing the same indicators.

### Identity protection
- Escalate suspected credential exposure.
- Consider password reset, session revocation and MFA review
  through the authorised identity team.

### Endpoint protection
- Investigate downloaded files and process execution.
- Isolate a device when justified and authorised.
- Preserve relevant endpoint evidence.

## 6. Communication

SOC L1 should:

- Notify the appropriate investigation team.
- Communicate verified findings rather than assumptions.
- Request user confirmation when required by the SOP.
- Record who was notified and when.
- Maintain an incident timeline.

## 7. Recovery and Closure

Before closure:

1. Confirm containment actions and their results.
2. Confirm whether affected users or systems were identified.
3. Record the final incident classification.
4. Document outstanding risks.
5. Record escalation and response-team decisions.
6. Update detection or response documentation when appropriate.

## 8. Training Scenario Application

Scenario: PHISH-2026-001.

Available findings:
- Suspicious sender and Reply-To domains.
- Simulated SPF, DKIM and DMARC failures.
- Suspicious URL structure.
- Verification-themed ZIP attachment metadata.
- Urgency and account-suspension language.

Not established:
- Actual delivery.
- User click or credential submission.
- Attachment execution.
- Account compromise.

Training decision:
Recommend escalation and validation. Do not claim that
containment has occurred or that a real account is compromised.

## 9. Evidence Preservation

Preserve, where available and authorised:

- Original email in its original format.
- Full email headers.
- Message identifiers and timestamps.
- Attachment and verified cryptographic hashes.
- Relevant email gateway logs.
- Proxy, DNS and endpoint telemetry.
- User confirmation and incident communications.

Record the source and collection time of each item.

## 10. Final Principle

Containment decisions must be based on validated evidence,
organisational policy and the appropriate level of authorisation.
