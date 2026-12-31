# MITRE ATT&CK Mapping

## Investigation
Windows Endpoint Security Investigation

## Scope
Mapping observed and potentially relevant behaviours from synthetic endpoint telemetry.

| Technique ID | Technique | Tactic | Evidence | Assessment |
|---|---|---|---|---|
| T1059.001 | PowerShell | Execution | PowerShell process and simulated encoded-command indicator | Observed behaviour; malicious intent not established |
| T1547.001 | Registry Run Keys / Startup Folder | Persistence | Modification under HKCU Run registry location | Potential behaviour; value data unavailable |
| T1105 | Ingress Tool Transfer | Command and Control | No confirmed transfer evidence | Not established |
| T1071 | Application Layer Protocol | Command and Control | Outbound connection only | Not established |

## Analyst notes

- PowerShell is a legitimate administration tool.
- Encoded commands require contextual investigation.
- Registry Run-key modifications may be legitimate or suspicious.
- File creation does not establish that a file was downloaded.
- An outbound network connection does not establish command-and-control activity.

## References

- https://attack.mitre.org/techniques/T1059/001/
- https://attack.mitre.org/techniques/T1547/001/
- https://attack.mitre.org/techniques/T1105/
- https://attack.mitre.org/techniques/T1071/

## Conclusion

The investigation contains behaviour indicators relevant to PowerShell execution and possible registry-based persistence. The available synthetic evidence is insufficient to confirm an adversary or a successful compromise.
