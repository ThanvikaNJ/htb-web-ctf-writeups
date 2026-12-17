import unittest

from security_headers_audit import review_headers


class HeaderReviewTests(unittest.TestCase):
    def test_reports_present_and_missing_headers(self):
        class Headers(dict):
            def items(self):
                return super().items()

        findings = review_headers(Headers({
            "Content-Security-Policy": "default-src 'self'",
            "X-Content-Type-Options": "nosniff",
        }))
        statuses = {item.header: item.status for item in findings}
        self.assertEqual(statuses["content-security-policy"], "present")
        self.assertEqual(statuses["x-content-type-options"], "present")
        self.assertEqual(statuses["strict-transport-security"], "missing")

    def test_header_matching_is_case_insensitive(self):
        findings = review_headers({"STRICT-TRANSPORT-SECURITY": "max-age=31536000"})
        self.assertEqual(findings[0].status, "present")


if __name__ == "__main__":
    unittest.main()
