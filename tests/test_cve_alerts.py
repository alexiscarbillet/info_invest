import os
import unittest
from unittest.mock import patch, MagicMock

from generators.cve_alerts import CVEAlertsGenerator


class CVEAlertsGeneratorTest(unittest.TestCase):
    def setUp(self):
        self.generator = CVEAlertsGenerator()

    @patch("generators.cve_alerts.DataManager.load_history")
    def test_get_seen_cves(self, mock_load):
        mock_load.return_value = "CVE-2026-1111 | Azure\nGHSA-1234-5678-9999 | GitHub\n"
        with patch("generators.cve_alerts.open", create=True) as mock_open:
            import io
            mock_open.return_value.__enter__.return_value = io.StringIO(
                '{"cve_alerts": {"entries": ["CVE-2026-1111 | Azure", "GHSA-1234-5678-9999 | GitHub"]}}'
            )
            seen = self.generator.get_seen_cves()
            self.assertIn("CVE-2026-1111", seen)
            self.assertIn("GHSA-1234-5678-9999", seen)

    @patch.object(CVEAlertsGenerator, "get_seen_cves")
    @patch.object(CVEAlertsGenerator, "fetch_nvd_cves")
    @patch.object(CVEAlertsGenerator, "fetch_github_advisories")
    def test_collect_new_cves_filters_seen(self, mock_gh_adv, mock_nvd, mock_seen):
        mock_seen.return_value = {"CVE-2026-1000"}
        mock_nvd.side_effect = lambda query: (
            [
                {"id": "CVE-2026-1000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-1000", "description": "old"},
                {"id": "CVE-2026-2000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-2000", "description": "new azure"},
            ]
            if query == "Azure"
            else [
                {"id": "CVE-2026-3000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-3000", "description": "new gcp"}
            ]
            if query == "Google Cloud"
            else []
        )
        mock_gh_adv.return_value = [
            {"id": "GHSA-abcd-efgh-ijkl", "link": "https://github.com/advisories/GHSA-abcd-efgh-ijkl", "description": "new gh"}
        ]

        result = self.generator.collect_new_cves()

        self.assertEqual(len(result["Azure"]), 1)
        self.assertEqual(result["Azure"][0]["id"], "CVE-2026-2000")
        self.assertEqual(len(result["GCP"]), 1)
        self.assertEqual(result["GCP"][0]["id"], "CVE-2026-3000")
        self.assertEqual(len(result["GitHub"]), 1)
        self.assertEqual(result["GitHub"][0]["id"], "GHSA-abcd-efgh-ijkl")

    @patch.object(CVEAlertsGenerator, "collect_new_cves")
    def test_generate_creates_markdown_with_working_links(self, mock_collect):
        self.generator.report_path = "test_cve_report.md"
        mock_collect.return_value = {
            "Azure": [{"id": "CVE-2026-2000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-2000", "description": "Azure vuln"}],
            "GCP": [{"id": "CVE-2026-3000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-3000", "description": "GCP vuln"}],
            "GitHub": [{"id": "CVE-2026-4000", "link": "https://nvd.nist.gov/vuln/detail/CVE-2026-4000", "description": "GitHub vuln"}],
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


if __name__ == "__main__":
    unittest.main()
