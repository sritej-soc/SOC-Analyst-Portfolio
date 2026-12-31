import csv
from pathlib import Path

path = Path("Data/attachment_metadata.csv")

with path.open(newline="") as f:
    attachments = list(csv.DictReader(f))

print("=" * 65)
print("EMAIL ATTACHMENT INVESTIGATION")
print("=" * 65)

for item in attachments:
    print("\nFilename:", item["Filename"])
    print("Extension:", item["Extension"])
    print("Declared MIME type:", item["Declared_MIME_Type"])
    print("Size:", item["Size_Bytes"], "bytes")
    print("SHA256:", item["SHA256"])
    print("Source:", item["Source"])

    print("\nANALYST OBSERVATIONS")

    if item["Extension"].lower() in (
        ".exe", ".js", ".vbs", ".ps1", ".bat", ".cmd", ".scr"
    ):
        print("- Potentially executable or script attachment.")

    if item["Extension"].lower() == ".zip":
        print("- Archive file: contents require examination in a safe environment.")

    if len(item["SHA256"]) == 64:
        print("- SHA-256 field has the expected hexadecimal length.")
    else:
        print("- SHA-256 field format requires validation.")

    print("\nASSESSMENT")
    print("Requires further investigation.")
    print("No actual attachment was supplied or analysed.")
