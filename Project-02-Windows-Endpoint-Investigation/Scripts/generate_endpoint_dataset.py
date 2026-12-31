import csv
from pathlib import Path

output = Path("Data/windows_endpoint_events.csv")

headers = [
    "Timestamp", "Source", "EventID", "Computer", "User",
    "Process", "ParentProcess", "CommandLine", "ProcessID",
    "ParentProcessID", "TargetFile", "RegistryTarget",
    "Destination", "Description"
]

events = [
    # Interactive user shell
    ["2026-12-31T08:59:50Z", "Sysmon", 1, "WIN-CLIENT-02", "john.doe",
     "explorer.exe", "winlogon.exe", "explorer.exe", "1500", "900",
     "", "", "", "Interactive user shell process created"],

    # Initial PowerShell
    ["2026-12-31T09:00:00Z", "Sysmon", 1, "WIN-CLIENT-02", "john.doe",
     "powershell.exe", "explorer.exe", "powershell.exe -NoProfile",
     "1000", "1500", "", "", "", "Process created"],

    ["2026-12-31T09:00:05Z", "PowerShell", 4104, "WIN-CLIENT-02",
     "john.doe", "powershell.exe", "", "Get-Process; Get-Service",
     "1000", "", "", "", "", "Script block logged"],

    # Child command shell
    ["2026-12-31T09:01:00Z", "Sysmon", 1, "WIN-CLIENT-02", "john.doe",
     "cmd.exe", "powershell.exe", "cmd.exe /c whoami",
     "1100", "1000", "", "", "", "Child process created"],

    # Second PowerShell process
    ["2026-12-31T09:02:00Z", "Sysmon", 1, "WIN-CLIENT-02", "john.doe",
     "powershell.exe", "powershell.exe",
     "powershell.exe -EncodedCommand [SIMULATED]",
     "1200", "1000", "", "", "", "Encoded command indicator"],

    ["2026-12-31T09:02:10Z", "PowerShell", 4104, "WIN-CLIENT-02",
     "john.doe", "powershell.exe", "",
     "[SIMULATED] encoded script content", "1200", "",
     "", "", "", "Script block logged"],

    # File creation
    ["2026-12-31T09:03:00Z", "Sysmon", 11, "WIN-CLIENT-02",
     "john.doe", "powershell.exe", "", "", "1200", "",
     r"C:\Users\john.doe\AppData\Local\Temp\update.tmp",
     "", "", "File created"],

    # Registry modification
    ["2026-12-31T09:04:00Z", "Sysmon", 13, "WIN-CLIENT-02",
     "john.doe", "powershell.exe", "", "", "1200", "", "",
     r"HKCU\Software\Microsoft\Windows\CurrentVersion\Run\Updater",
     "", "Registry value modified"],

    # Network connection
    ["2026-12-31T09:05:00Z", "Sysmon", 3, "WIN-CLIENT-02",
     "john.doe", "powershell.exe", "", "", "1200", "", "",
     "", "198.51.100.25:443", "Network connection"],

    # Windows Security process creation audit for initial PowerShell
    ["2026-12-31T09:06:00Z", "Windows Security", 4688,
     "WIN-CLIENT-02", "john.doe", "powershell.exe", "explorer.exe",
     "powershell.exe -NoProfile", "1000", "1500",
     "", "", "", "Process creation audit"],

    # Benign Notepad activity
    ["2026-12-31T09:07:00Z", "Sysmon", 1, "WIN-CLIENT-02",
     "john.doe", "notepad.exe", "explorer.exe",
     "notepad.exe notes.txt", "1400", "1500",
     "", "", "", "Benign process created"],

    ["2026-12-31T09:08:00Z", "Sysmon", 11, "WIN-CLIENT-02",
     "john.doe", "notepad.exe", "", "", "1400", "",
     r"C:\Users\john.doe\Documents\notes.txt",
     "", "", "File created"],

    ["2026-12-31T09:09:00Z", "Sysmon", 3, "WIN-CLIENT-02",
     "john.doe", "notepad.exe", "", "", "1400", "",
     "", "", "127.0.0.1:5000", "Local connection"],

    # Service activity
    ["2026-12-31T09:10:00Z", "Sysmon", 1, "WIN-CLIENT-02",
     "SYSTEM", "svchost.exe", "services.exe",
     "svchost.exe -k netsvcs", "1600", "800",
     "", "", "", "Service process"],

    ["2026-12-31T09:11:00Z", "Sysmon", 11, "WIN-CLIENT-02",
     "SYSTEM", "svchost.exe", "", "", "1600", "",
     r"C:\Windows\Temp\system.tmp",
     "", "", "File created"],

    ["2026-12-31T09:12:00Z", "Sysmon", 3, "WIN-CLIENT-02",
     "SYSTEM", "svchost.exe", "", "", "1600", "",
     "", "", "192.0.2.10:443", "Network connection"]
]

output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(events)

print(f"Created {len(events)} synthetic endpoint events: {output}")
