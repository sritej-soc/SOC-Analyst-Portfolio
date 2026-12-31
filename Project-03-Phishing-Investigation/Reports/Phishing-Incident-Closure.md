# Phishing Incident Closure Report

## 1. Incident Information

| Field | Details |
|---|---|
| Incident ID | PHISH-2026-001 |
| Incident Type | Suspected phishing |
| Initial Severity | Medium — provisional |
| Final Training Disposition | Inconclusive — synthetic case |
| Incident Status | Training investigation documented |
| Analyst | SOC L1 |
| Environment | Synthetic training environment |

## 2. Executive Summary

A simulated suspicious email was investigated for possible phishing
activity.

The email contained:
- A potential lookalike sender domain.
- A different Reply-To domain.
- Simulated SPF, DKIM and DMARC failures.
- An account-verification URL.
- Urgency and account-suspension language.
- Metadata describing a verification-themed ZIP attachment.

The available evidence supports a suspected phishing assessment.

However, no actual delivery, user interaction, credential exposure,
attachment execution, or account compromise was established.

## 3. Investigation Activities Completed

1. Reviewed the synthetic email.
2. Analysed supplied email header evidence.
3. Reviewed simulated authentication results.
4. Analysed the URL structure.
5. Reviewed attachment metadata.
6. Analysed social-engineering language.
7. Extracted training IOCs.
8. Created an incident investigation report.
9. Prepared an L2 escalation report.
10. Documented response and containment recommendations.
11. Created phishing detection query examples.
12. Created a cross-source correlation report.

## 4. Evidence Reviewed

| Evidence | Result |
|---|---|
| Email body | Urgency and account suspension language |
| Sender | Potential lookalike domain |
| Reply-To | Different domain |
| Authentication | Simulated SPF, DKIM and DMARC failures |
| URL | Suspicious hostname pattern |
| Attachment | ZIP metadata only |
| Identity telemetry | Not supplied |
| Endpoint telemetry | Not supplied |
| DNS/proxy telemetry | Not supplied |

## 5. Containment and Response Status

No real containment action was performed.

Recommended actions were documented:
- Validate the original email.
- Determine delivery scope.
- Investigate user interaction.
- Review identity and endpoint telemetry.
- Analyse the original attachment.
- Quarantine or remove confirmed malicious messages
  where authorised.
- Block validated indicators where authorised.

## 6. Final Disposition

Final training disposition: INCONCLUSIVE.

Reason:

The synthetic evidence contains multiple phishing indicators,
but the investigation does not establish whether a real user
received or interacted with a malicious message.

This is not a confirmed false positive and not a confirmed
real-world phishing compromise.

## 7. Outstanding Investigation Requirements

For a real incident, the investigation team would need:

- Original email and verified delivery records.
- Original attachment and calculated hash.
- Email click telemetry.
- User confirmation where required.
- Entra ID sign-in records.
- Endpoint process and file telemetry.
- DNS and proxy activity.
- Related-message and recipient-scope analysis.

## 8. Lessons Learned

1. A suspicious sender name is not enough; inspect the actual domain.
2. Compare From, Reply-To and Return-Path.
3. Interpret SPF, DKIM and DMARC results in context.
4. HTTPS does not prove that a website is legitimate.
5. Do not execute unknown attachments during initial triage.
6. A URL click does not automatically prove credential theft.
7. Correlate email, identity, endpoint and network evidence.
8. Record missing telemetry as an investigation gap.
9. Escalate when evidence requires deeper investigation.
10. Distinguish suspected activity from confirmed compromise.

## 9. Detection Improvement Opportunities

- Improve detection of suspicious sender and reply destinations.
- Monitor email authentication failures.
- Correlate email delivery with URL-click activity.
- Identify similar messages delivered to multiple recipients.
- Correlate suspicious email activity with identity and endpoint events.
- Review detection false positives and tune rules using validated data.

## 10. Closure Statement

This training investigation is documented as an inconclusive
suspected-phishing case.

The available synthetic evidence does not support a claim
of confirmed compromise or successful containment.

In a production SOC, final closure would require the authorised
incident owner to review investigation findings, outstanding
risks and response actions before changing the ticket to Closed.
