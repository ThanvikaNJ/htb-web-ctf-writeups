# API VAPT Report Template

Use this template only for an explicitly authorized assessment. Record the written authorization reference, approved domains/IPs, test accounts, dates, exclusions and emergency contact before testing. Never include passwords, tokens, session cookies, personal data or unredacted customer records.

## Executive summary
- Application and environment:
- Assessment window:
- Authorization / scope reference:
- Overall risk and key themes:

## Finding record (duplicate per finding)
- ID and title:
- Affected endpoint / component (sanitize identifiers):
- OWASP category / CWE:
- Severity (justify likelihood and impact; do not label a score without a documented method):
- Preconditions and role required:
- Evidence (redacted request/response or configuration excerpt):
- Reproduction steps (minimal, non-destructive, in-scope only):
- Business and technical impact:
- Recommended fix:
- Owner and target date:

## Validation and retest
- Fix version / deployment:
- Retest date and tester:
- Original reproduction repeated?:
- Expected secure behavior:
- Observed behavior:
- Status: Fixed / Partially fixed / Not fixed / Unable to verify
- Residual risk and follow-up:

## Quality and safety checks
- Confirm every test stayed within written scope.
- Use least-privilege test accounts and synthetic data.
- Stop on instability, unexpected access, or exposure of real data.
- Preserve evidence securely and redact secrets before sharing.
- Separate confirmed findings from observations and assumptions.
- Obtain client approval before any retest beyond the agreed window.
