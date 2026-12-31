from pathlib import Path

email_path = Path("Data/suspicious_email.eml")
content = email_path.read_text(errors="replace")

body = content.split("\n\n", 1)[-1].lower()

indicators = {
    "Urgency": [
        "immediately",
        "urgent",
        "as soon as possible"
    ],
    "Threat of account suspension": [
        "account will be suspended",
        "may be suspended",
        "restricted account access"
    ],
    "Credential verification": [
        "verify your identity",
        "verify your account",
        "account security"
    ],
    "Fear and concern": [
        "unusual activity",
        "flagged"
    ]
}

print("=" * 65)
print("PHISHING EMAIL BODY ANALYSIS")
print("=" * 65)

for category, phrases in indicators.items():
    found = [phrase for phrase in phrases if phrase in body]

    print(f"\n{category}:")

    if found:
        for phrase in found:
            print("  MATCH:", phrase)
    else:
        print("  No matching phrases.")

print("\nASSESSMENT")
print("Potential social-engineering indicators identified.")
print("Keyword matches alone do not prove phishing.")
