# Authorized VAPT Finding Documentation Checklist

Use this checklist for web, API, mobile and infrastructure assessments performed only under written authorization.

## 1. Scope and rules of engagement
- [ ] Written authorization, owner and point of contact recorded
- [ ] In-scope domains, IP ranges, applications, APIs and app versions listed
- [ ] Explicit out-of-scope assets and prohibited tests recorded
- [ ] Testing window, rate limits, test accounts and data-handling rules confirmed
- [ ] Stop conditions and emergency contact documented

## 2. Reproducible evidence
- [ ] Finding has a unique ID, title, affected asset and affected component
- [ ] Date/time and test environment recorded
- [ ] Steps are minimal, repeatable and stay within scope
- [ ] Request/response snippets are sanitized (cookies, tokens, PII and secrets removed)
- [ ] Screenshots/logs show only necessary evidence
- [ ] Expected vs observed behavior is stated
- [ ] No destructive proof-of-concept or real-user data exposure

## 3. Risk assessment
- [ ] Severity reflects exploitability, impact, exposure and existing controls
- [ ] CVSS version/vector is included only when defensible
- [ ] Business impact and affected users/data are explained
- [ ] Assumptions and uncertainty are explicit
- [ ] False-positive checks and alternate explanations are documented

## 4. Remediation and retest
- [ ] Specific fix and secure configuration/code guidance supplied
- [ ] Temporary mitigation distinguished from permanent remediation
- [ ] Owner and target date agreed
- [ ] Retest uses the same authorized scope and reproducible steps
- [ ] Result marked fixed, partially fixed, not fixed or risk accepted
- [ ] Regression tests or monitoring recommendations included

## 5. Report quality and ethics
- [ ] Executive summary avoids overstating impact
- [ ] Technical detail is sufficient for the owner to reproduce safely
- [ ] Evidence is stored and shared through approved channels
- [ ] Retention/deletion requirements are followed
- [ ] No public-target scanning or testing without explicit permission
- [ ] Report clearly states limitations and testing exclusions

## Suggested finding template

| Field | Details |
|---|---|
| Finding ID / title | |
| Asset / endpoint / app version | |
| Severity and rationale | |
| CWE / OWASP mapping (if applicable) | |
| Preconditions and scope | |
| Reproduction steps | |
| Sanitized evidence | |
| Expected / observed result | |
| Impact | |
| Remediation | |
| Retest result and date | |
| Limitations / assumptions | |

**Safety note:** A VAPT report is evidence-led. Do not include credentials, tokens, private customer data, exploit payloads that enable harm, or information outside the agreed scope.
