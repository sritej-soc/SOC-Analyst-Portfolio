# SOC L1 Investigation Checklist — Log4Shell

## 1. Alert Intake

- [x] Alert received in simulated investigation.
- [x] Alert ID recorded: TI-LOG4-001.
- [x] Affected host identified: WEB-APP-01.
- [x] Detection source identified: Multi-source correlation.
- [ ] Validate the alert in the production SIEM.
- [ ] Confirm the asset owner and business criticality.

## 2. Initial Triage

- [x] Identify the suspected vulnerability: CVE-2021-44228.
- [x] Identify suspicious application activity.
- [x] Review simulated outbound network activity.
- [x] Review simulated endpoint process activity.
- [x] Review simulated file activity.
- [x] Review simulated privileged account activity.
- [ ] Confirm the installed Log4j Core version.
- [ ] Validate whether the application was actually exposed.

## 3. Evidence Preservation

- [x] Preserve the supplied synthetic CSV evidence.
- [x] Preserve the generated correlation timeline.
- [x] Preserve the generated investigation report.
- [ ] Collect original application logs from the production system.
- [ ] Collect original endpoint and identity telemetry.
- [ ] Record collection timestamps and source systems.

## 4. Investigation Questions

- [ ] Was the application vulnerable at the time of activity?
- [ ] Did the suspicious request reach the vulnerable application?
- [ ] Did the application initiate the outbound connection?
- [ ] Was PowerShell execution authorised?
- [ ] What file was created and executed?
- [ ] Was the privileged login legitimate?
- [ ] Who created the new domain account?
- [ ] Was Ngrok authorised in this environment?
- [ ] Were other hosts affected?

## 5. L1 Decision

Current training disposition:

Suspicious activity with multiple correlated investigation leads.

Do not close as a false positive. Do not claim confirmed compromise without further evidence.

## 6. Escalation

- [x] Prepare L2 escalation.
- [x] Record evidence gaps.
- [ ] Obtain L2 acknowledgement.
- [ ] Update incident status based on L2 findings.
