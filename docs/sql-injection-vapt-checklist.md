# SQL Injection VAPT Checklist

Use only on applications and environments covered by explicit written authorization. Prefer a local intentionally vulnerable lab or isolated staging environment with synthetic data.

## Scope and preparation
- Record application version, database type, routes and parameters in scope, test roles, permitted methods, time window, and stop conditions.
- Confirm that test data is synthetic and that database backups/rollback are available in staging.
- Do not test public or third-party targets without explicit written authorization.

## Safe assessment checks
| Area | Verification | Evidence |
|---|---|---|
| Query construction | Review code for concatenation/interpolation of untrusted values | Sanitized code location and data-flow notes |
| Parameter binding | Confirm placeholders and bound parameters are used | Query implementation and unit tests |
| Dynamic identifiers | Check table/column/order identifiers use strict allowlists | Allowlist implementation |
| Error handling | Verify database errors do not expose schema, paths, or credentials | Sanitized error response |
| Least privilege | Review database account permissions | Redacted role/permission snapshot |
| Regression coverage | Exercise normal, empty, boundary, and injection-like inputs in local lab | Test output and expected/actual results |

## Severity reasoning
A code smell alone is not a confirmed vulnerability. Assess reachability, attacker control of the input, database privileges, data sensitivity, and demonstrated impact. Confirmed unauthorized read/write or administrative access may be High or Critical depending on context. Record uncertainty and avoid overstating impact.

## Remediation
- Use parameterized queries or safely designed ORM APIs for all values.
- Allowlist dynamic identifiers; bind parameters cannot generally represent table or column names.
- Apply least privilege to database service accounts.
- Return generic client errors and keep sanitized diagnostic detail in protected logs.
- Validate business rules and authorization separately from SQL injection prevention.

## Retest
Repeat harmless tests in the authorized lab. Confirm inputs remain data rather than query syntax, unrelated records remain inaccessible, expected results are unchanged, errors are safe, and regression tests pass. Remove test records and document residual risk.

## Limitations and ethics
This checklist does not prove exploitability or replace code review and testing. Do not extract real data, modify production records, run destructive statements, or test systems outside written scope. Stop and report if unexpected sensitive data or access is encountered.
