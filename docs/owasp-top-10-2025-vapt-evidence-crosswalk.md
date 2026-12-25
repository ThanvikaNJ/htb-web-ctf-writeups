# OWASP Top 10:2025 — Practical VAPT Evidence Crosswalk

Use this as a planning aid for **authorized** web/API assessments. The categories below follow the OWASP Top 10:2025 release. A category is a risk area, not a vulnerability finding by itself. Record concrete evidence, preconditions, impact and remediation before assigning severity.

| OWASP 2025 category | Safe assessment focus | Evidence to capture (sanitized) | Remediation / retest idea |
|---|---|---|---|
| A01 Broken Access Control | Compare permitted roles against a synthetic/local test dataset; verify object ownership and function-level access | Role matrix, redacted request/response, expected vs observed access | Enforce server-side authorization on every object/action; repeat the same role matrix |
| A02 Security Misconfiguration | Review local configuration, security headers, debug/error settings and documented API server URLs | Sanitized config excerpt and header snapshot | Apply secure defaults; retest config and error behavior |
| A03 Software Supply Chain Failures | Review dependency manifests, lockfiles, provenance and CI workflow permissions | Package name/version, advisory reference, workflow permission summary | Update/replace affected dependency, pin and verify provenance; rerun dependency checks |
| A04 Cryptographic Failures | Inspect TLS configuration evidence, secret storage and cryptographic configuration in a lab | Sanitized protocol/config output; never include keys or tokens | Use approved modern cryptography and secret management; retest configuration |
| A05 Injection | Use harmless, non-destructive test strings only in an intentionally vulnerable local lab | Exact sanitized input, application response, control behavior | Parameterize queries and validate input; rerun regression tests |
| A06 Insecure Design | Review trust boundaries, abuse cases, rate limits and business workflows | Threat model, abuse-case table, expected/observed control | Add design-level controls; retest abuse cases in a local test environment |
| A07 Authentication Failures | Review password policy, MFA, recovery and session lifecycle using test accounts | Test-account steps and sanitized session behavior | Strengthen authentication and session handling; repeat test-account scenarios |
| A08 Software or Data Integrity Failures | Review update/signature verification, CI/CD trust and deserialization boundaries | Build provenance, signature-verification result, sanitized pipeline config | Verify trusted sources and integrity before use; test rejection of altered artifacts |
| A09 Security Logging and Alerting Failures | Generate benign test events in a lab and verify detection, alerting and secret redaction | Synthetic event ID, alert timestamp, redacted log sample | Add actionable alerts and safe logging; replay the same benign event |
| A10 Mishandling of Exceptional Conditions | Exercise invalid inputs and controlled dependency failures in a local lab | Sanitized error response, correlation ID, stability observation | Fail safely without leaking internals; rerun negative tests |

## Finding record

- **ID / title:**
- **Authorization reference and scope:**
- **Environment / build / date:**
- **OWASP category and CWE (if applicable):**
- **Affected component and preconditions:**
- **Reproduction (minimal, non-destructive, in-scope):**
- **Sanitized evidence:**
- **Expected vs observed behavior:**
- **Impact and likelihood rationale:**
- **Severity method and score (if used):**
- **Remediation:**
- **Retest steps and result:**
- **Residual risk / owner:**

## Safe workflow

1. Obtain written authorization and record domains, IPs, accounts, time window, exclusions and stop conditions.
2. Prefer local labs, synthetic fixtures and dedicated test accounts. Never test public targets without explicit written scope.
3. Keep evidence minimal; redact credentials, tokens, cookies, personal data and customer records.
4. Stop if unexpected access, sensitive data exposure or instability occurs.
5. Separate confirmed findings from assumptions and observations.
6. Retest only within the approved scope and window; record the exact build tested.

## References

- OWASP Top 10:2025: https://top10.owasp.org/
- OWASP Web Security Testing Guide project (version 5.0 in development): https://github.com/OWASP/wstg
- OWASP Top 10 project overview: https://owasp.org/projects/Top-ten

This crosswalk is educational guidance, not a substitute for a complete methodology, client authorization, or application-specific risk analysis.
