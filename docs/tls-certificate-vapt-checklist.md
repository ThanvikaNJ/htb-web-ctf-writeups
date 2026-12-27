# TLS Certificate VAPT Checklist

Use only on assets in a written assessment scope. Record asset identifier, authorization reference, assessor, date/time, and evidence source before testing.

## Metadata review
- [ ] Subject Alternative Name covers the intended hostname.
- [ ] Certificate is within its validity period and renewal monitoring exists.
- [ ] Chain builds to an approved trust anchor and intermediates are served.
- [ ] Signature algorithm is modern; flag MD5/SHA-1 for urgent review.
- [ ] Key type and size meet the organization's cryptographic baseline.
- [ ] Revocation and certificate transparency requirements are considered where applicable.

## Live configuration review (authorized environment only)
- [ ] Confirm supported TLS protocol versions against current organizational policy.
- [ ] Review negotiated cipher suites and key exchange.
- [ ] Check server name indication and hostname verification behavior.
- [ ] Verify redirects and application behavior do not downgrade transport security.
- [ ] Confirm HSTS policy where appropriate for the application.

## Evidence and severity
Capture sanitized certificate metadata, collection timestamp, tool/version, command or test procedure, expected result, observed result, and scope authorization. Never include private keys or credentials. Rate severity using exposure, affected users/data, exploitability, and compensating controls; certificate expiry alone is not automatically a critical vulnerability.

## Remediation and retest
Renew/reissue certificates, correct SANs, deploy complete chains, replace weak signatures/keys, and align TLS settings with policy. Retest hostname validation, chain trust, validity dates, protocol/cipher negotiation, and application transport behavior. Record residual risk and retest date.

## Safety and limitations
Do not scan or probe third-party hosts without explicit written authorization. Offline metadata review cannot prove live TLS configuration; a controlled live test is required for protocol and cipher validation.
