# JWT Validation Configuration VAPT Checklist

## Scope and authorisation
- Review only a local lab, synthetic configuration, or an application covered by explicit written authorisation.
- Record the approved environment, test account, time window and excluded systems.
- Do not collect real bearer tokens, refresh tokens, signing keys or personal data.

## Safe methodology
1. Identify the JWT library and the configuration path used by the application.
2. Review whether signature verification is enabled.
3. Confirm that the unsecured `none` algorithm is rejected.
4. Confirm an explicit signing-algorithm allow-list is enforced by server-side code.
5. Check expected issuer (`iss`) and audience (`aud`) validation.
6. Check expiration (`exp`) and, where applicable, not-before (`nbf`) handling.
7. Review key rotation, key storage and clock-skew configuration without copying secrets.
8. Verify that validation failures fail closed and do not expose token contents.

## Evidence to record
Use sanitised screenshots or synthetic configuration excerpts. Record the control, expected behaviour, observed behaviour, timestamp, environment, and a reproducible test identifier. Never attach a live token or secret key.

## Severity guidance
- **Critical:** unsecured tokens accepted because signature verification is bypassed or `none` is accepted.
- **High:** signature, issuer, audience or expiration checks are missing or ineffective.
- **Medium:** excessive clock-skew tolerance, weak operational key-rotation controls, or incomplete failure handling.
- **Informational:** documentation or monitoring improvements without a demonstrated security weakness.

Severity is contextual; consider exposure, privilege, affected data, exploitability and compensating controls. Do not label a finding with a formal CVSS score unless the vector and rationale are documented.

## Remediation
- Use a maintained JWT library and enforce signature verification.
- Pin permitted algorithms in trusted server configuration; do not derive trust from an untrusted token header.
- Validate issuer, audience, expiration and applicable not-before claims.
- Protect signing keys in an approved secrets-management system and plan rotation.
- Return generic authentication errors and log security-relevant failures without logging token values.

## Retesting
1. Re-run the same authorised test cases after the fix.
2. Confirm malformed, expired, wrong-issuer, wrong-audience and unsigned test tokens are rejected in a local test environment.
3. Confirm valid, correctly signed test tokens still work.
4. Verify logs contain useful event metadata but no token or key material.
5. Record pass/fail evidence and close only findings that have been retested.

## Limitations and ethics
A configuration checklist cannot prove runtime enforcement or assess every JWT library flaw. Use synthetic tokens and local test keys. Never test third-party systems without explicit written permission, and never use production credentials or real user tokens.
