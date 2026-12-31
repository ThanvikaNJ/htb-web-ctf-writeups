# Cookie Security VAPT Review Checklist

## Scope and authorization
- Record the approved application, environment, endpoints, test account, dates, and written authorization.
- Capture only sanitized response headers; never retain or publish live session values.
- Do not test third-party domains or production systems outside the written scope.

## Safe methodology
1. Sign in using an approved test account in the authorized environment.
2. Inspect response `Set-Cookie` attributes in browser developer tools or an approved intercepting proxy.
3. Replace cookie values with placeholders before saving evidence.
4. Review `Secure`, `HttpOnly`, `SameSite`, `Domain`, and `Path`.
5. Check special prefixes: `__Secure-` requires Secure; `__Host-` requires Secure, Path=/, and no Domain.
6. Use the offline Cookie Attribute Audit lab with synthetic or sanitized headers only.

## Evidence and severity
Record cookie name (not value), endpoint, observed attributes, expected behavior, timestamp, and sanitized screenshot/header.
- High: prefix requirements violated or SameSite=None without Secure, subject to context.
- Medium: session cookie lacks Secure or HttpOnly.
- Low: SameSite missing/invalid; assess application-specific cross-site behavior.
Severity is contextual; document business impact and exploitability rather than treating these defaults as CVSS.

## Remediation
- Add Secure to cookies used only over HTTPS.
- Add HttpOnly to session cookies not needed by client-side scripts.
- Select SameSite=Lax/Strict where compatible; use None only with Secure when cross-site behavior is necessary.
- Restrict Domain and Path to the minimum required scope.
- Rotate exposed sessions and review session lifetime where evidence indicates exposure.

## Retest
Repeat the same authorized workflow after remediation, verify the attributes, test login/logout and required cross-site flows, and record pass/fail evidence. Confirm no live token appears in reports or commits.

## Limitations and ethics
Header presence alone does not prove session security. Do not attempt account takeover, steal cookies, or test users outside scope. Obtain explicit written authorization and stop if scope is unclear.
