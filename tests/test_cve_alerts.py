import os
import unittest
from unittest.mock import patch, MagicMock

from generators.cve_alerts import CVEAlertsGenerator


class CVEAlertsGeneratorTest(unittest.TestCase):
    def setUp(self):
        self.generator = CVEAlertsGenerator()

    def tearDown(self):
        if os.path.exists("test_cve_report.md"):
            os.remove("test_cve_report.md")

    @patch("generators.cve_alerts.DataManager.load_history")
    def test_get_seen_cves(self, mock_load):
        mock_load.return_value = "CVE-2026-1111 | Azure\nCVE-2026-2222 | AWS\n"
        with patch("generators.cve_alerts.open", create=True) as mock_open:
            import io
            mock_open.return_value.__enter__.return_value = io.StringIO(
                '{"cve_alerts": {"entries": ["CVE-2026-1111 | Azure", "CVE-2026-2222 | AWS"]}}'
            )
            seen = self.generator.get_seen_cves()
            self.assertIn("CVE-2026-1111", seen)
            self.assertIn("CVE-2026-2222", seen)

    def test_is_aws_cve(self):
        # 1. Matches Amazon CNA
        cve_cna = {
            "source_identifier": "ff89ba41-3aa1-4d27-914a-91399e9639e5",
            "description": "Some vulnerability",
            "references": [],
        }
        self.assertTrue(self.generator.is_aws_cve(cve_cna))

        # 2. Matches Amazon reference URL
        cve_ref = {
            "source_identifier": "other",
            "description": "Some vulnerability",
            "references": ["https://aws.amazon.com/security/security-bulletins/AWS-2026-001/"],
        }
        self.assertTrue(self.generator.is_aws_cve(cve_ref))

        # 3. Matches Amazon product in description
        cve_desc = {
            "source_identifier": "other",
            "description": "Missing authorization in Amazon Athena engine version 3",
            "references": [],
        }
        self.assertTrue(self.generator.is_aws_cve(cve_desc))

        # 4. Rejects false positives like AWStats or unrelated plugins
        cve_false_positive = {
            "source_identifier": "other",
            "description": "awstats.pl in AWStats 6.2 allows remote command execution",
            "references": [],
        }
        self.assertFalse(self.generator.is_aws_cve(cve_false_positive))

    @patch("time.sleep", return_value=None)
    @patch.object(CVEAlertsGenerator, "get_seen_cves")
    @patch.object(CVEAlertsGenerator, "fetch_nvd_cves")
    def test_collect_new_cves_filters_seen(self, mock_nvd, mock_seen, mock_sleep):
        mock_seen.return_value = {"CVE-2026-1000"}

        def fake_fetch(query):
            if query == "Azure":
                return [
                    {"id": "CVE-2026-1000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-1000", "description": "old azure"},
                    {"id": "CVE-2026-2000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-2000", "description": "new azure"},
                ]
            elif query in ("Google Cloud", "GCP"):
                return [
                    {"id": "CVE-2026-3000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-3000", "description": "new gcp"}
                ]
            elif query in ("AWS", "Amazon Web Services"):
                return [
                    {
                        "id": "CVE-2026-4000",
                        "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-4000",
                        "description": "Vulnerability in AWS Lambda runtime",
                        "source_identifier": "ff89ba41-3aa1-4d27-914a-91399e9639e5",
                        "references": [],
                    }
                ]
            return []

        mock_nvd.side_effect = fake_fetch

        result = self.generator.collect_new_cves()

        self.assertEqual(len(result["Azure"]), 1)
        self.assertEqual(result["Azure"][0]["id"], "CVE-2026-2000")
        self.assertEqual(len(result["GCP"]), 1)
        self.assertEqual(result["GCP"][0]["id"], "CVE-2026-3000")
        self.assertEqual(len(result["AWS"]), 1)
        self.assertEqual(result["AWS"][0]["id"], "CVE-2026-4000")

    @patch.object(CVEAlertsGenerator, "collect_new_cves")
    def test_generate_creates_markdown_with_working_links(self, mock_collect):
        self.generator.report_path = "test_cve_report.md"
        mock_collect.return_value = {
            "Azure": [{"id": "CVE-2026-2000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-2000", "description": "Azure vuln"}],
            "GCP": [{"id": "CVE-2026-3000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-3000", "description": "GCP vuln"}],
            "AWS": [{"id": "CVE-2026-4000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-4000", "description": "AWS vuln"}],
        }

        with patch("builtins.open", create=True) as mock_file:
            written_data = []
            mock_file.return_value.__enter__.return_value.write.side_effect = written_data.append
            with patch.object(self.generator.data_manager, "append_entry") as mock_append:
                res = self.generator.generate()
                self.assertTrue(res)
                output = "".join(written_data)
                self.assertIn("https://nvd.nist.gov/vuln/detail/CVE-2026-2000", output)
                self.assertIn("https://nvd.nist.gov/vuln/detail/CVE-2026-3000", output)
                self.assertIn("https://nvd.nist.gov/vuln/detail/CVE-2026-4000", output)
                self.assertEqual(mock_append.call_count, 3)

        if os.path.exists("test_cve_report.md"):
            os.remove("test_cve_report.md")


if __name__ == "__main__":
    unittest.main()

