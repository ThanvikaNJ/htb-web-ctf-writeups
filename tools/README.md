# Passive Web Security Header Review

A small, dependency-free Python utility for reviewing common HTTP response security headers on **one explicitly authorized target**.

## Features
- Checks HSTS, CSP, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, and frame-ancestors.
- Prints readable findings or JSON for evidence collection.
- Requires an explicit authorization confirmation flag.
- Blocks redirects to a different hostname.
- Includes unit tests for header parsing.

## Scope and safe use
Use only against a local lab, an intentionally vulnerable training application, or a system for which you have written permission. The script makes one GET request. It does not crawl, fuzz, brute-force, authenticate, or exploit vulnerabilities. Do not use it against public targets without explicit authorization.

## Requirements
- Python 3.10+
- No third-party packages

## Run
```bash
python tools/security_headers_audit.py https://localhost:8443 --i-have-authorization
```

For JSON output:
```bash
python tools/security_headers_audit.py http://127.0.0.1:8000 --i-have-authorization --json
```

Run tests:
```bash
python -m unittest discover -s tools/tests -v
```

## Example interpretation
A `missing` result is a review lead, not proof of an exploitable vulnerability. For example, HSTS is relevant to HTTPS deployments; CSP must be designed around the application's actual resources. Verify the header value, test in a browser, document evidence, and retest after remediation.

## Suggested report fields
- Authorized scope and date
- Target URL and HTTP status
- Header, observed value/status, and evidence
- Risk rationale and affected users
- Recommended remediation and owner
- Retest result

## Limitations
- Checks response headers only; it does not assess cookies, application logic, TLS cipher suites, authentication, or access control.
- Header presence alone does not establish correctness.
- A full VAPT requires manual validation, application context, and additional authorized testing.

## Ethical note
Obtain permission before testing. Keep requests within the approved scope, avoid collecting personal data, and do not publish sensitive evidence.
