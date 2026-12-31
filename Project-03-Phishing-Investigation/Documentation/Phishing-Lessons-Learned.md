# Phishing Investigation — Lessons Learned

## Technical lessons

- Understand email header fields.
- Understand SPF, DKIM and DMARC.
- Identify lookalike domains.
- Analyse URLs without visiting suspicious destinations.
- Understand attachment metadata and cryptographic hashes.
- Recognise social-engineering techniques.
- Extract and document IOCs.
- Understand email security telemetry.

## SOC operational lessons

- Follow the incident response SOP.
- Maintain an evidence timeline.
- Document findings and investigation gaps.
- Distinguish suspected from confirmed incidents.
- Escalate with a clear evidence package.
- Coordinate containment with authorised teams.
- Document communication and response status.

## Cross-source correlation

Potential evidence sources include:

1. Email gateway.
2. Microsoft Defender for Office 365.
3. Microsoft Entra ID.
4. Endpoint Detection and Response.
5. DNS logs.
6. Proxy logs.
7. SIEM alerts.

## Improvements for a future investigation

- Use original email evidence where available.
- Validate authentication results against actual telemetry.
- Obtain and hash the original attachment.
- Correlate click events with network and identity activity.
- Measure detection accuracy using labelled datasets.
- Test queries against the actual platform schema.
