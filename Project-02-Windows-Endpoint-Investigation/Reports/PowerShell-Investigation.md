# PowerShell Activity Investigation

## Environment
Synthetic Windows endpoint investigation dataset.

## Findings
- Host: WIN-CLIENT-02
- User: john.doe
- Initial process: powershell.exe
- Parent process: explorer.exe
- Additional child process: cmd.exe
- Second PowerShell process contains an encoded-command indicator.
- PowerShell script-block events are present.

## Assessment
The encoded-command indicator requires further investigation.
It does not independently establish malicious execution.

## Further Evidence Required
- Actual decoded command content.
- Process hashes and executable signatures.
- User activity and authorization context.
- Related file creation events.
- Registry modification details.
- Network destination and connection context.

## Current Classification
Suspicious activity under investigation.
Not a confirmed compromise.
