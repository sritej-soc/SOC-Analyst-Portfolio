# INV-009: Ubuntu SSH Authentication Investigation

## 1. Objective
Investigate successful and failed SSH authentication attempts on an Ubuntu lab machine.

## 2. Environment
- Operating System: Ubuntu Linux
- Service: OpenSSH (sshd)
- Account: monkey-god
- Source IP: 192.168.64.1
- Evidence Source: /var/log/auth.log

## 3. Evidence Collection
- Generated SSH authentication activity through controlled lab access.
- Retrieved authentication records from /var/log/auth.log.
- Filtered records using grep for SSH session events.
- Transferred the evidence to the Mac using SCP.

## 4. Observations
- Total events: 7
- Successful authentication: 5
- Failed authentication: 2
- Account involved: monkey-god
- Source IP: 192.168.64.1

## 5. Analysis
The logs show both successful and failed SSH authentication attempts for the same account from the same source IP.

The failed attempts alone do not establish brute-force activity. The source IP belongs to the lab network context and should not be treated as an external attacker without further evidence.

## 6. Verdict
No confirmed malicious activity. Observed activity is consistent with controlled lab authentication testing.

## 7. Limitations
- Only selected SSH authentication records were reviewed.
- No endpoint process or network-flow correlation was performed.
- The logs do not establish the identity of the person behind the source IP.

## 8. Skills Demonstrated
- Linux authentication log analysis
- SSH investigation
- Event filtering with grep
- Evidence collection and transfer using SCP
- Basic incident documentation
