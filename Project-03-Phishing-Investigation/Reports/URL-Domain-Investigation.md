# URL and Domain Investigation

## Investigation scope
Review the URL and domain indicators in a synthetic phishing email.

## URL
https://login-micros0ft-support.example/verify

## Observations
- HTTPS scheme is present.
- Hostname contains the character substitution "micros0ft".
- Hostname includes support-themed wording.
- The URL contains a verification-related path.
- The .example domain is reserved for documentation and training.

## Assessment
The URL contains a potential brand impersonation indicator.

HTTPS does not establish legitimacy or safety.

## IOC extraction
- Sender domain: micros0ft-support.example
- Reply-To domain: external-mail.example
- URL: https://login-micros0ft-support.example/verify
- Simulated routing IP: 192.0.2.25

## Limitations
No live DNS, WHOIS, certificate, reputation or URL sandbox investigation was performed. The indicators are fictional training data.

## Conclusion
The URL should be treated as suspicious within this simulated investigation and investigated further using approved security tools.
