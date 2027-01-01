# OAuth Redirect URI VAPT Review Checklist

## Scope and authorisation
- Record the application, client alias, environment and owner.
- Obtain written approval for the identity-provider tenant, test accounts and permitted flows.
- Use a non-production tenant and synthetic users wherever possible.
- Do not change production registrations without explicit approval.

## Offline configuration review
- Export registered redirect URIs without client secrets, tokens or personal data.
- Confirm production callbacks use HTTPS.
- Identify wildcard hosts, wildcard paths and overly broad callback patterns.
- Check exact callback matching and separate development from production registrations.
- Flag embedded user information and URI fragments for review.
- Identify stale callbacks and confirm ownership.

## Safe validation
- Start with an offline JSON/configuration review.
- In an approved test tenant, use owner-provided cases to verify exact-match behavior.
- Review state validation and PKCE separately.
- Do not intercept, replay, or exchange real user authorisation codes.
- Capture sanitised evidence: client alias, environment, URI pattern, timestamp and configuration source.

## Severity guidance
- **High:** wildcard or non-HTTPS production callback with plausible material impact on code/token delivery.
- **Medium:** unnecessary URI components or development callback exposure with limited demonstrated impact.
- **Informational:** stale or undocumented callback without evidence of exploitability.
- Adjust severity for provider matching behavior, affected flow, user impact and compensating controls. Do not claim a CVSS score without supporting evidence.

## Remediation
- Replace wildcards with exact callback registrations.
- Require HTTPS for production and isolate loopback callbacks to development clients.
- Remove URI user information and fragments.
- Remove stale entries and document registration ownership.
- Enforce state validation and PKCE as appropriate to the OAuth flow.

## Retest
1. Export the updated configuration after remediation.
2. Rerun the offline review and compare before/after findings.
3. In the authorised test tenant, verify exact matching and the approved OAuth flow.
4. Attach sanitised evidence, remediation owner and retest date.
5. Record remaining limitations: a clean static check does not prove protocol security.

**Safety:** No public-target testing, account takeover attempts, token interception or production changes without explicit written authorisation.
