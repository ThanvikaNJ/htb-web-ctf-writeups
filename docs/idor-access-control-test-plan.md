# Authorized IDOR / Broken Access Control Test Plan

Use this plan only for a local training application or an engagement with explicit written authorization.

## 1. Scope before testing
- Record application owner, written approval, dates, approved hosts/routes, test accounts, roles, and prohibited actions.
- Use two or more synthetic accounts (for example, User A and User B) and synthetic records.
- Do not enumerate real identifiers, access real customer data, or test outside approved routes.

## 2. Build an authorization matrix
For each role, resource owner, and action, record the policy expectation before testing.

| Principal | Resource | Action | Expected |
|---|---|---|---|
| User A | User A's test record | Read | Allow |
| User A | User B's test record | Read | Deny |
| Viewer | Admin test setting | Update | Deny |
| Admin | Admin test setting | Update | Allow |

## 3. Safe test procedure
1. Authenticate only with provided test accounts.
2. Create or use disposable synthetic records.
3. In the approved lab, compare the same operation across owner and non-owner accounts.
4. Test both object-level access and function/role-level access.
5. Record status, response shape, test account, synthetic object, timestamp, and expected policy.
6. Stop immediately if a response contains real personal or confidential data.

## 4. Evidence and severity
A reproducible unauthorized read or modification of another test user's record may be High impact, depending on sensitivity and scope. Do not assign a final CVSS score from a single status code. Document prerequisites, affected roles, confidentiality/integrity impact, reproducibility, and compensating controls. Sanitize tokens, cookies, identifiers, and response bodies.

## 5. Remediation
- Enforce authorization on the server for every object and action.
- Derive ownership from the authenticated session, not a client-supplied owner ID.
- Apply deny-by-default and least privilege.
- Add negative regression tests for cross-user and lower-privilege access.
- Log authorization failures without recording secrets or sensitive payloads.

## 6. Retest and closure
Repeat the exact approved test cases after remediation. Confirm unauthorized actions are denied and legitimate owner/admin actions still work. Record build/version, date, evidence reference, result, residual risk, and reviewer sign-off.

## Reporting limitations
A failed test does not prove the absence of a vulnerability. A finding requires validated policy expectations, repeatable evidence, impact analysis, and confirmation that the test remained within scope.
