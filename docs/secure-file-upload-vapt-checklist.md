# Secure File Upload VAPT Checklist

Use this checklist only for an application and environment covered by explicit written authorization. Prefer a staging instance and harmless synthetic files.

## Scope and preparation
- Record application/version, upload routes, roles, test accounts, allowed file types, size limits, storage and retrieval paths.
- Confirm whether testing may include malformed metadata, oversized harmless files, and access-control checks.
- Do not upload web shells, malware, or executable exploit payloads.

## Assessment checks
| Area | Safe verification | Risk to assess |
|---|---|---|
| Extension allowlist | Review server-side validation and test harmless disallowed extensions in staging | Script or executable content accepted |
| MIME and file signature | Compare declared Content-Type with server-side content detection using harmless fixtures | Trusting client-controlled MIME only |
| Filename handling | Use benign names with spaces, Unicode and path-like strings in an isolated test | Path traversal, overwrite or unsafe path construction |
| Size limits | Submit a harmless file just above documented limit in staging | Resource exhaustion / missing limits |
| Storage | Review storage configuration and generated object names | Files stored under executable web root |
| Retrieval | Verify authorization and safe Content-Disposition / content type | Unauthorized access or browser execution |
| Permissions | Review ownership and least-privilege access to upload directory | Writable/executable permissions broader than needed |
| Malware controls | Verify documented scanning/quarantine workflow with harmless test fixtures | Unscanned content available to users |

## Evidence and severity
For each finding record: ID, affected endpoint/component, role, sanitized request/response or configuration excerpt, expected vs observed behavior, business impact, likelihood, and retest result. Treat severity as provisional until exploitability and exposure are confirmed. Public execution or cross-user access may warrant high/critical priority depending on impact; a missing header or policy alone does not prove exploitability.

## Remediation
- Use a strict server-side allowlist and inspect file signatures; never trust filename or client MIME alone.
- Generate storage names; normalize and validate names; prevent path traversal and overwrite.
- Enforce size/count limits and safe decompression limits.
- Store outside the web root or in private object storage; disable execution and use least privilege.
- Require authorization for upload and download; serve with safe content types and download disposition.
- Scan/quarantine files where appropriate and log decisions without storing secrets or sensitive file contents.

## Retest
Repeat the original harmless test cases after remediation. Confirm rejected files are not persisted, accepted files receive generated names, storage is non-executable, retrieval enforces authorization, and logs contain useful sanitized events. Record residual risk and cleanup test artifacts.

## Limitations and ethics
A checklist is not a complete assessment. Test only within the written scope, avoid production disruption, use synthetic content, and stop if unexpected access or sensitive data is encountered.
