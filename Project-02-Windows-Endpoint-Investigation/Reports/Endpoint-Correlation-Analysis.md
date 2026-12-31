# Endpoint Correlation Analysis

## Host
WIN-CLIENT-02

## Investigation objective
Correlate simulated process, PowerShell, file, registry and network events.

## Evidence reviewed
- Sysmon Event ID 1: Process creation
- PowerShell Event ID 4104: Script block logging
- Sysmon Event ID 11: File creation
- Sysmon Event ID 13: Registry value modification
- Sysmon Event ID 3: Network connection
- Windows Security Event ID 4688: Process creation

## Observations
1. PowerShell execution was recorded.
2. A child command shell execution was represented in the dataset.
3. A second PowerShell event contained a simulated encoded-command indicator.
4. A file was created in a user-writable temporary directory.
5. A registry value under the user's Run key was modified.
6. An outbound network connection was recorded.

## Assessment
The combined activity is suspicious and warrants further investigation. The available synthetic records do not prove that the events share one causal process chain or establish a confirmed compromise.

## Evidence gaps
- Actual decoded PowerShell command content
- File hash, signature and reputation
- Registry value data
- Verified process ancestry using process IDs and parent process IDs
- Destination ownership and network context
- Confirmation from real endpoint telemetry

## Conclusion
Classification: Suspicious activity — further investigation required.

This is a synthetic endpoint investigation, not a real-world incident.
