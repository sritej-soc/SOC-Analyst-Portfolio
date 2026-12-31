# Phishing Incident Investigation Report

## 1. Incident Overview

| Field | Details |
|---|---|
| Incident ID | PHISH-2026-001 |
| Incident Type | Suspected phishing email |
| Severity | Medium — provisional |
| Status | Investigated; escalation recommended |
| Analyst Role | SOC Level 1 |
| Investigation Date | 31 December 2026 |
| Environment | Synthetic training environment |
| Affected User | john.doe@example.com |

## 2. Executive Summary

A suspicious email was identified that claims the recipient's
Microsoft 365 account may be suspended unless the recipient
verifies their account.

The email contains a lookalike sender domain, a different
Reply-To domain, simulated email authentication failures,
a suspicious URL, and urgency-based language.

The supplied attachment metadata also describes a verification-themed
ZIP archive requiring further analysis.

These indicators are consistent with a possible phishing attempt.
However, all evidence in this project is synthetic. No real email
delivery, user interaction, credential submission, malware execution,
or account compromise has been established.

## 3. Email Details

- From: security-alert@micros0ft-support.example
- To: john.doe@example.com
- Reply-To: account-recovery@external-mail.example
- Return-Path: bounce@external-mail.example
- Subject: Urgent: Your Microsoft 365 Account Will Be Suspended
- Message-ID: <training-001@micros0ft-support.example>
- Date: 31 December 2026
- URL: https://login-micros0ft-support.example/verify

## 4. Evidence and Findings

### 4.1 Sender Identity

The visible sender uses the domain:

micros0ft-support.example

The domain contains the digit "0" in place of the letter "o".
This is a potential lookalike-domain indicator.

The Reply-To address uses a different domain:
external-mail.example.

Assessment: Suspicious sender identity and reply destination.

### 4.2 Email Authentication

The supplied simulated Authentication-Results header reports:

- SPF: FAIL
- DKIM: FAIL
- DMARC: FAIL

Assessment: These results are suspicious in this training scenario.
They are simulated values, not independently verified authentication
results from a real mail server.

### 4.3 URL Investigation

URL:
https://login-micros0ft-support.example/verify

The hostname contains a character substitution and uses
account-verification wording.

Assessment: Suspicious URL requiring investigation.

The .example top-level domain is reserved for documentation.
This URL is not evidence of a live phishing website.

### 4.4 Attachment

Filename: Microsoft_Account_Verification.zip

The supplied metadata identifies a ZIP archive of 24,576 bytes.

The recorded SHA-256 value is a placeholder, not a calculated
hash of a real attachment.

Assessment: Requires further analysis. No actual attachment
contents or executable behaviour have been examined.

### 4.5 Social Engineering

The email uses:
- Urgency: asks the recipient to act immediately.
- Threat: warns that the account may be suspended.
- Account-security language: refers to unusual activity.
- Verification pressure: encourages the recipient to follow a link.

Assessment: These are common social-engineering indicators.

## 5. Indicators of Compromise (Training IOCs)

| Type | Indicator | Assessment |
|---|---|---|
| Sender | security-alert@micros0ft-support.example | Suspicious |
| Reply-To | account-recovery@external-mail.example | Suspicious |
| Domain | micros0ft-support.example | Potential lookalike |
| Domain | external-mail.example | Requires investigation |
| URL | https://login-micros0ft-support.example/verify | Suspicious |
| IP | 192.0.2.25 | Simulated documentation IP |

All domains and addresses in this scenario are reserved or
documentation-only indicators. They must not be treated as
real-world malicious infrastructure.

## 6. Impact Assessment

Confirmed impact:
- A suspicious email is represented in the training dataset.
- The message contains multiple phishing indicators.

Not established:
- Whether a real user received or opened the email.
- Whether the URL was visited.
- Whether credentials were submitted.
- Whether the attachment was downloaded or executed.
- Whether an account was compromised.
- Whether malware or persistence was established.

## 7. SOC L1 Actions

1. Reviewed the email sender, recipient, subject, and Reply-To.
2. Examined the supplied email header evidence.
3. Reviewed the simulated SPF, DKIM, and DMARC results.
4. Analysed the URL structure without visiting the URL.
5. Reviewed the attachment metadata without executing an attachment.
6. Identified social-engineering indicators in the message body.
7. Extracted the available training IOCs.
8. Documented evidence and limitations.
9. Recommended escalation for further investigation.

## 8. Recommended Response Actions

Subject to the organisation's approved procedures:

- Ask the email security or messaging team to locate the original
  message and determine its delivery status.
- If the message exists in a real environment, quarantine or remove
  confirmed malicious copies according to policy.
- Check whether the recipient clicked the URL or opened the attachment.
- If credentials may have been submitted, escalate immediately for
  identity investigation and appropriate account-protection actions.
- Have an authorised analyst inspect the original attachment in an
  isolated analysis environment.
- Search available email telemetry for similar messages and recipients.
- Add confirmed indicators to approved security controls only after
  validation and authorisation.

## 9. Escalation Decision

Recommended: Escalate to SOC L2 or the designated email-security
investigation team.

Reason:
Multiple suspicious indicators are present, but important facts
remain unverified. L2 should validate the original message,
recipient activity, attachment, and any related identity or endpoint
telemetry.

## 10. Investigation Limitations

This is a synthetic training investigation.

- No production email gateway was queried.
- No real SPF, DKIM, or DMARC validation was performed.
- No live DNS, WHOIS, certificate, or reputation lookup was performed.
- The .example domains are reserved documentation domains.
- The attachment was not supplied or executed.
- The attachment hash is a placeholder.
- No real user activity or account compromise was confirmed.

## 11. Final Assessment

The simulated email should be treated as a suspected phishing
incident for training purposes.

The available indicators justify further investigation and
provisional escalation. They do not establish a confirmed
compromise or prove that the email was delivered to a real user.

**Final classification:** Suspected phishing — synthetic training case.
**Recommended disposition:** Escalate for further validation.
