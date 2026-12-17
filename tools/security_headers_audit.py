#!/usr/bin/env python3
"""Passive security-header review for one explicitly authorized web URL.

This tool sends a single GET request. It does not crawl, fuzz, authenticate,
exploit, or follow cross-host redirects.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass

RECOMMENDED_HEADERS = {
    "strict-transport-security": "Use on HTTPS sites; set an appropriate max-age.",
    "content-security-policy": "Define trusted content sources; begin with Report-Only if needed.",
    "x-content-type-options": "Set to nosniff.",
    "referrer-policy": "Choose a policy that limits referrer data.",
    "permissions-policy": "Restrict browser features the application does not need.",
    "frame-ancestors": "Use CSP frame-ancestors to control embedding.",
}


class SameHostRedirectHandler(urllib.request.HTTPRedirectHandler):
    def __init__(self, original_host: str):
        super().__init__()
        self.original_host = original_host.lower()

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urlparse(newurl).hostname or ""
        if target.lower() != self.original_host:
            raise urllib.error.HTTPError(newurl, code, "Cross-host redirect blocked", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


@dataclass
class Finding:
    header: str
    status: str
    recommendation: str


def review_headers(headers) -> list[Finding]:
    normalized = {key.lower(): value for key, value in headers.items()}
    findings = []
    for header, recommendation in RECOMMENDED_HEADERS.items():
        present = header in normalized
        findings.append(Finding(
            header=header,
            status="present" if present else "missing",
            recommendation=recommendation if not present else "Review the value and confirm it matches the application's security policy.",
        ))
    return findings


def audit(url: str, timeout: float = 5.0) -> dict:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Provide a complete http:// or https:// URL.")
    if parsed.username or parsed.password:
        raise ValueError("Do not put credentials in the URL.")

    opener = urllib.request.build_opener(SameHostRedirectHandler(parsed.hostname))
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "AuthorizedSecurityHeaderReview/1.0"},
        method="GET",
    )
    with opener.open(request, timeout=timeout) as response:
        findings = review_headers(response.headers)
        return {
            "target": f"{parsed.scheme}://{parsed.netloc}",
            "http_status": response.status,
            "findings": [asdict(item) for item in findings],
            "limitations": [
                "Passive header review only; this is not a penetration test.",
                "Header presence does not prove a secure or correct configuration.",
                "Application context and browser testing are required for final conclusions.",
            ],
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="One URL on a system you are authorized to assess")
    parser.add_argument("--i-have-authorization", action="store_true",
                        help="Confirm you have explicit permission to assess this target")
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    if not args.i_have_authorization:
        parser.error("Authorization confirmation required: add --i-have-authorization.")
    if not 0.5 <= args.timeout <= 20:
        parser.error("--timeout must be between 0.5 and 20 seconds.")

    try:
        result = audit(args.url, args.timeout)
    except (ValueError, urllib.error.URLError, TimeoutError) as exc:
        print(f"Audit failed: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Target: {result['target']} (HTTP {result['http_status']})")
        for item in result["findings"]:
            print(f"[{item['status'].upper():7}] {item['header']}: {item['recommendation']}")
        print("\nLimitations:")
        for limitation in result["limitations"]:
            print(f"- {limitation}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
