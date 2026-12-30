# CORS VAPT Review Checklist

Use this checklist only for an application you own or have explicit written authorization to assess. Prefer a local or staging environment. Do not test public third-party services.

## 1. Scope and preparation

- [ ] Record application, environment, owner, approved origin(s), test window, and written authorization.
- [ ] Identify expected browser clients and whether cookies or other credentials are required.
- [ ] Use test accounts and non-sensitive data; capture no real tokens or personal information.
- [ ] Confirm the permitted request methods and headers with the application owner.

## 2. Passive configuration review

Review documented server configuration or sanitized response evidence:

- [ ] Is Access-Control-Allow-Origin: * used where authenticated data is returned?
- [ ] Is Access-Control-Allow-Credentials: true enabled only when required?
- [ ] Is the null origin trusted without a documented need?
- [ ] Are allowed methods and request headers limited to business requirements?
- [ ] If the server reflects an Origin value, is it checked against an exact allowlist?
- [ ] When responses vary by Origin, is Vary: Origin set where caching requires it?
- [ ] Are preflight responses consistent with the intended policy?

Do not infer a vulnerability from one header alone. Browser behavior, endpoint sensitivity, authentication, and origin trust all affect impact.

## 3. Safe evidence and severity rationale

Record timestamp, environment, sanitized request/response headers, expected policy, observed policy, and a short explanation. Remove cookies, authorization values, personal data, and internal secrets.

| Pattern | Initial triage | Why |
|---|---|---|
| Wildcard origin plus credentials on sensitive authenticated responses | High candidate | May expose authenticated response data to an untrusted origin if browser and application conditions permit |
| Wildcard origin on public, non-sensitive resources | Informational / Low | May be intentional for public resources |
| Unnecessary null origin trust | Medium candidate | Can trust opaque-origin contexts; impact depends on application behavior |
| Unneeded methods or headers | Low / Medium candidate | Expands the policy beyond documented requirements |

These are starting points, not CVSS scores. Confirm exploitability and business impact before assigning final severity.

## 4. Remediation

- Use an exact allowlist of trusted origins; avoid substring or loose suffix matching.
- Do not combine wildcard origins with credentialed access.
- Disable credential support unless the feature requires it.
- Remove null origin and unused methods/headers unless an approved use case exists.
- Keep CORS separate from authentication and authorization; CORS is not an access-control replacement.
- Ensure preflight and actual responses follow the same policy.

## 5. Retest

- [ ] Re-check sanitized configuration or response after the fix.
- [ ] Confirm an approved origin receives only the required CORS headers.
- [ ] Confirm an unapproved origin is not granted access.
- [ ] Confirm credential behavior matches the documented requirement.
- [ ] Confirm allowed methods and headers are minimal.
- [ ] Attach before/after evidence and mark the finding Fixed, Partially Fixed, or Open.

## 6. Limitations and safety

Header inspection alone cannot establish whether a browser can read sensitive data. Validate only in an authorized staging/local environment with test accounts. Never use real customer data, steal credentials, or probe third-party origins. Keep reports sanitized.
