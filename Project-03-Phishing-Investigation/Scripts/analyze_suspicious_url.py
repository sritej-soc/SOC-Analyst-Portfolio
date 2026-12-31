from urllib.parse import urlparse
from pathlib import Path

url = "https://login-micros0ft-support.example/verify"

parsed = urlparse(url)

print("=" * 65)
print("PHISHING URL INVESTIGATION")
print("=" * 65)

print("Original URL:", url)
print("Scheme:", parsed.scheme)
print("Hostname:", parsed.hostname)
print("Port:", parsed.port)
print("Path:", parsed.path)
print("Query:", parsed.query)

hostname = parsed.hostname or ""

print("\nANALYST OBSERVATIONS")

if "micros0ft" in hostname:
    print("- Potential brand impersonation: character substitution detected.")

if "support" in hostname:
    print("- Support-themed wording may be used to appear legitimate.")

if parsed.scheme == "https":
    print("- HTTPS is present. This does not establish that the site is safe.")

if hostname.endswith(".example"):
    print("- Reserved example domain: fictional training indicator.")

print("\nASSESSMENT")
print("Suspicious-looking URL in synthetic email.")
print("No live domain reputation or ownership lookup was performed.")
