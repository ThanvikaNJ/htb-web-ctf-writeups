# Android Application VAPT Review Checklist

Use this checklist only for an application you own or are explicitly authorized to assess. Record the app version, build hash, device/OS, test account role, scope, and written authorization before testing.

## 1. Static manifest review
- [ ] Inspect the final merged AndroidManifest.xml, not only source manifests.
- [ ] Review exported activities, services, receivers, and providers.
- [ ] Confirm exported components enforce appropriate permissions and app-level authorization.
- [ ] Review sensitive permissions for necessity, runtime consent, and data minimization.
- [ ] Confirm release builds are not debuggable.
- [ ] Review cleartext traffic settings and network security configuration.
- [ ] Review intent filters, deep links, backup settings, and task/launch behavior.

## 2. Local lab methodology
1. Preserve the original APK and calculate a SHA-256 hash.
2. Record tool versions and use a dedicated test device/emulator.
3. Inspect the manifest with an offline parser or static-analysis tool.
4. Validate suspected issues only with test accounts and benign inputs in the authorized lab.
5. Capture sanitized evidence: component name, configuration, app version, steps, and observed result.
6. Avoid collecting real personal data, production tokens, or unrelated device information.

## 3. Finding write-up
For each finding record:
- Title and affected component
- Scope and authorization reference
- CWE / OWASP MASVS or Mobile Top 10 mapping where applicable
- Reproducible steps and sanitized evidence
- Preconditions, impact, and likelihood
- Severity rationale (do not label a finding critical solely because a scanner flags it)
- Recommended code/configuration fix
- Retest steps and pass/fail outcome

## 4. Remediation examples
- Disable debuggable in release artifacts.
- Remove unnecessary permissions and explain required sensitive permissions to users.
- Restrict component export; enforce authorization inside component handlers.
- Disable cleartext traffic and use a narrowly scoped network security configuration only when justified.
- Validate deep-link parameters and avoid trusting caller-supplied identifiers.

## 5. Retest and closeout
- [ ] Rebuild the release artifact after remediation.
- [ ] Re-run static checks against the final merged manifest.
- [ ] Retest affected component access and authorization in the lab.
- [ ] Confirm no regression in required app behavior.
- [ ] Attach sanitized before/after evidence and close only when the fix is verified.

## Limitations and safety
Manifest inspection alone cannot prove exploitability or rule out runtime flaws. Review application code and behavior where authorized. Never install, intercept, scan, or exploit an app outside the agreed scope. Do not publish APKs, credentials, personal data, or sensitive screenshots.
