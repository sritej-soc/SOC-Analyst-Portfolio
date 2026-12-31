from pathlib import Path

path = Path("Email-Headers/simulated_full_headers.txt")
content = path.read_text()

fields = [
    "From:",
    "To:",
    "Reply-To:",
    "Return-Path:",
    "Subject:",
    "Date:",
    "Message-ID:",
    "Received:",
    "Authentication-Results:"
]

print("=" * 65)
print("EMAIL HEADER INVESTIGATION")
print("=" * 65)

for field in fields:
    matches = [
        line.strip()
        for line in content.splitlines()
        if line.startswith(field)
    ]

    for match in matches:
        print(f"\n{match}")

print("\n" + "=" * 65)
print("INITIAL ANALYST OBSERVATIONS")
print("=" * 65)

if "Reply-To:" in content:
    print("- Reply-To field is present; compare it with From.")

if "spf=fail" in content:
    print("- Simulated SPF result: FAIL.")

if "dkim=fail" in content:
    print("- Simulated DKIM result: FAIL.")

if "dmarc=fail" in content:
    print("- Simulated DMARC result: FAIL.")

print("\nReminder: These are synthetic training results.")
