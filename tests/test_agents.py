
import unittest

from agents.email_analysis_agent import analyze_email
from agents.mitre_mapping_agent import map_mitre_techniques
from agents.risk_assessment_agent import assess_risk
from tools.url_analysis import analyze_url
from tools.ip_analysis import analyze_ip


class TestEmailAnalysis(unittest.TestCase):

    def test_urgent_email(self):
        findings = analyze_email(
            "Urgent! Verify your account immediately."
        )

        self.assertTrue(
            any("Urgency indicator" in item for item in findings)
        )

    def test_generic_greeting(self):
        findings = analyze_email(
            "Dear Customer, please verify your account."
        )

        self.assertTrue(
            any("Generic greeting" in item for item in findings)
        )


class TestURLAnalysis(unittest.TestCase):

    def test_http_url(self):
        findings = analyze_url("http://example.com")

        self.assertTrue(
            any("HTTP instead of HTTPS" in item for item in findings)
        )

    def test_invalid_url(self):
        findings = analyze_url("")

        self.assertTrue(
            any("Invalid URL" in item for item in findings)
        )


class TestIPAnalysis(unittest.TestCase):

    def test_public_ip(self):
        findings = analyze_ip("8.8.8.8")

        self.assertTrue(
            any("public IP address" in item for item in findings)
        )

    def test_invalid_ip(self):
        findings = analyze_ip("999.999.999.999")

        self.assertTrue(
            any("Invalid IP address" in item for item in findings)
        )


class TestMITREMapping(unittest.TestCase):

    def test_phishing_mapping(self):

        email_findings = [
            "Urgency indicator detected: urgent"
        ]

        url_findings = [
            {
                "url": "http://example.com",
                "findings": ["Uses HTTP instead of HTTPS."]
            }
        ]

        results = map_mitre_techniques(
            email_findings,
            url_findings
        )

        technique_ids = [
            item["technique_id"] for item in results
        ]

        self.assertIn("T1566", technique_ids)
        self.assertIn("T1566.002", technique_ids)


class TestRiskAssessment(unittest.TestCase):

    def test_high_risk_email(self):

        email_findings = [
            "Urgency indicator detected: urgent",
            "Sensitive information indicator: password",
            "Sensitive information indicator: credit card"
        ]

        result = assess_risk(
            email_findings,
            [],
            []
        )

        self.assertEqual(result["risk_score"], 8)
        self.assertEqual(result["risk_level"], "High")


if __name__ == "__main__":
    unittest.main()
