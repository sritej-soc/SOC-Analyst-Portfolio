# Email Header Analysis

## Evidence
Simulated email header record.

## Observations
1. The visible sender uses a lookalike domain.
2. Reply-To points to a different domain.
3. Return-Path uses external-mail.example.
4. Simulated SPF result is FAIL.
5. Simulated DKIM result is FAIL.
6. Simulated DMARC result is FAIL.
7. A Received header provides a simulated mail-routing record.

## Assessment
The sender identity and reply destination mismatch, together with the simulated authentication failures, are suspicious indicators.

## Limitations
The header is synthetic. Authentication results and mail-routing information are illustrative and have not been validated against a real mail server or DNS records.

## Conclusion
The message warrants further phishing investigation. Final classification requires analysis of the body, URLs, attachments and supporting evidence.
