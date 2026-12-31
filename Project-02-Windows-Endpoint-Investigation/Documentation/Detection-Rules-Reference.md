# Endpoint Detection Rules Reference

| Rule | Evidence | Purpose |
|---|---|---|
| Encoded PowerShell | DeviceProcessEvents | Identify encoded PowerShell command indicators |
| Suspicious Temp File | DeviceFileEvents | Identify selected executable/script file creation in Temp |
| Registry Run Key | DeviceRegistryEvents | Identify potential autorun modifications |
| PowerShell Network Activity | DeviceNetworkEvents | Identify network connections initiated by PowerShell |

## Important limitations

- These queries use Microsoft Defender XDR Advanced Hunting tables.
- They are not guaranteed to run unchanged in every Sentinel environment.
- Table availability depends on data connectors and schema.
- These are hunting queries, not fully configured production analytics rules.
- Each result requires investigation and contextual validation.
