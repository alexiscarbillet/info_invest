import io
import os
import unittest
from unittest.mock import MagicMock, patch

from generators.cve_alerts import STACK, CVEAlertsGenerator


def cve(cve_id, description="", cpes=(), references=(), score=None, severity=""):
    return {
        "id": cve_id,
        "link": f"https://nvd.nist.gov/vuln/detail/{cve_id}",
        "description": description,
        "full_description": description,
        "cpes": set(cpes),
        "references": list(references),
        "score": score,
        "severity": severity,
    }


def name_of(item):
    hit = CVEAlertsGenerator.match(item)
    return hit[0].name if hit else None


class MatchTest(unittest.TestCase):
    def test_matches_by_cpe_repository_and_description(self):
        self.assertEqual(name_of(cve("CVE-1", "x", cpes=["traefik:traefik"])), "Traefik")
        self.assertEqual(name_of(cve("CVE-2", "x", references=["https://github.com/argoproj/argo-cd/security/advisories/GHSA-x"])), "Argo CD")
        self.assertEqual(name_of(cve("CVE-3", "x", references=["https://github.com/VictoriaMetrics/VictoriaLogs/pull/1"])),
                         "VictoriaMetrics / Logs / Traces")
        self.assertEqual(name_of(cve("CVE-4", "A flaw in Dex allows a crafted connector request to bypass login")), "Dex")
        self.assertEqual(name_of(cve("CVE-12", "x", cpes=["php:php"])), "PHP")
        self.assertEqual(name_of(cve("CVE-13", "x", references=["https://github.com/symfony/symfony/security/advisories/GHSA-x"])),
                         "Symfony / Twig / API Platform")
        self.assertEqual(name_of(cve("CVE-14", "x", references=["https://github.com/enix/x509-certificate-exporter/pull/1"])),
                         "Exporters and sidecars")
        self.assertEqual(name_of(cve("CVE-5", "kubelet in Kubernetes before 1.33 mounts ...")), "Kubernetes")
        self.assertEqual(name_of(cve("CVE-6", "x", references=["https://nodejs.org/en/blog/vulnerability/may-2026-security-releases"])),
                         "Node.js")
        self.assertEqual(name_of(cve("CVE-7", "Argo CD through 3.6.4 contains an authorization bypass")), "Argo CD")
        self.assertEqual(name_of(cve("CVE-8", "A user can read dashboards in Grafana without permission")), "Grafana")
        self.assertEqual(name_of(cve("CVE-10", "The Kubernetes-style snapshot API in Grafana authorized deletion")), "Grafana")
        self.assertEqual(name_of(cve("CVE-11", "When NGINX Open Source uses the mp4 module, a crafted file crashes a worker")),
                         "nginx")

    def test_ignores_unrelated_software(self):
        for text in (
            "A Node.js package for parsing YAML allows prototype pollution",   # an npm package, not Node.js
            "SQL injection in the product's SQLite query builder",             # mentions SQLite, not SQLite itself
            "awstats.pl in AWStats allows remote command execution",
            "The Linux kernel ext4 driver has a use-after-free",
            "A WordPress plugin stores Helm settings insecurely",
            # Seen in NVD's feed: the product is mentioned, not the one affected.
            "HAXcms Node.js 25.0.0 before 26.11.0 contains a stored cross-site scripting vulnerability",
            "The salt-ssh option filter that blocks ProxyCommand used a case-sensitive check, but OpenSSH treats option names",
            "LaraDashboard through 1.5.2 contains a server-side request forgery in OllamaUrlValidator for Ollama hosts",
            # No longer run: Ollama and Mealie left the homelab.
            "A flaw in Ollama allows path traversal",
            "Mealie before 3.1 allows SSRF via recipe import",
            # Any PHP project, not PHP itself.
            "SQL injection in PHP Online Shopping System 1.0 via the id parameter",
            "A flaw was found in the Ansible Automation Platform (AAP) gateway.",
            "Nginx Proxy Manager before 2.17.0 contains an authentication bypass vulnerability",
            "NGINX Unit 1.29.0 through 1.35.0 contain an OS command injection vulnerability",
            "Tinyauth from 5.0.5 until 5.2.0: the /api/auth/nginx endpoint trusts forwarded headers",
            "In the Linux kernel, the following vulnerability has been resolved: net: fix Cilium and Ubuntu reports",
        ):
            self.assertIsNone(name_of(cve("CVE-9", text)), text)
        self.assertIsNone(name_of(cve("CVE-9", "x", references=["https://github.com/someone/argo-cd-fork"])))
        self.assertIsNone(name_of(cve("CVE-9", "x", references=["https://github.com/symfony/ux/security/advisories/GHSA-x"])))

    def test_every_technology_has_a_signal(self):
        for t in STACK:
            self.assertTrue(t.pattern or t.cpes or t.repos, t.name)

    def test_parse_reads_cpes_and_scores(self):
        raw = {
            "id": "CVE-2026-1",
            "descriptions": [{"lang": "es", "value": "otra"}, {"lang": "en", "value": "Traefik issue\nmore"}],
            "configurations": [{"nodes": [{"cpeMatch": [{"criteria": "cpe:2.3:a:traefik:traefik:*:*:*:*:*:*:*:*"}]}]}],
            "metrics": {"cvssMetricV31": [{"cvssData": {"baseScore": 7.5, "baseSeverity": "HIGH"}}]},
            "references": [{"url": "https://github.com/traefik/traefik/releases"}],
        }
        item = CVEAlertsGenerator.parse(raw)
        self.assertEqual(item["description"], "Traefik issue")
        self.assertEqual(item["cpes"], {"traefik:traefik"})
        self.assertEqual((item["score"], item["severity"]), (7.5, "HIGH"))


class GeneratorTest(unittest.TestCase):
    def setUp(self):
        self.generator = CVEAlertsGenerator()

    def test_get_seen_cves(self):
        with patch("generators.cve_alerts.DataManager.ensure_data_file"), \
             patch("generators.cve_alerts.open", create=True) as mock_open:
            mock_open.return_value.__enter__.return_value = io.StringIO(
                '{"cve_alerts": {"entries": ["CVE-2026-1111 | Azure | 2026-01-01", "cve-2026-2222 | Traefik | 2026-01-02"]}}'
            )
            seen = self.generator.get_seen_cves()
        self.assertEqual(seen, {"CVE-2026-1111", "CVE-2026-2222"})

    @patch("time.sleep", return_value=None)
    @patch("generators.cve_alerts.requests.get")
    def test_fetch_pages_through_results(self, mock_get, _sleep):
        def page(ids, total):
            response = MagicMock(status_code=200)
            response.json.return_value = {"totalResults": total, "vulnerabilities": [{"cve": {"id": i}} for i in ids]}
            return response
        mock_get.side_effect = [page(["CVE-1", "CVE-2"], 3), page(["CVE-3"], 3)]
        items = self.generator.fetch_recent_cves()
        self.assertEqual([i["id"] for i in items], ["CVE-1", "CVE-2", "CVE-3"])
        self.assertEqual(mock_get.call_args_list[1].kwargs["params"]["startIndex"], 2)

    @patch("time.sleep", return_value=None)
    @patch("generators.cve_alerts.requests.get")
    def test_fetch_fails_loudly_when_nvd_is_down(self, mock_get, _sleep):
        mock_get.return_value = MagicMock(status_code=503)
        with self.assertRaises(RuntimeError):
            self.generator.fetch_recent_cves()

    @patch.object(CVEAlertsGenerator, "get_seen_cves", return_value={"CVE-2026-1000"})
    @patch.object(CVEAlertsGenerator, "fetch_recent_cves")
    def test_collect_keeps_new_critical_homelab_cves_only(self, mock_fetch, _seen):
        mock_fetch.return_value = [
            cve("CVE-2026-1000", "Traefik old one", cpes=["traefik:traefik"], score=9.8),
            cve("CVE-2026-2000", "Traefik low", cpes=["traefik:traefik"], score=3.1),
            cve("CVE-2026-2001", "Traefik high", cpes=["traefik:traefik"], score=8.9),
            cve("CVE-2026-2002", "Traefik not scored yet", cpes=["traefik:traefik"]),
            cve("CVE-2026-2003", "Traefik critical", cpes=["traefik:traefik"], score=9.0),
            cve("CVE-2026-2004", "Traefik worst", cpes=["traefik:traefik"], score=10.0),
            cve("CVE-2026-3000", "Grafana XSS", score=6.1),
            cve("CVE-2026-4000", "Some router firmware bug", score=9.8),
        ]
        result = self.generator.collect_new_cves()
        self.assertEqual(set(result), {"Traefik"})
        self.assertEqual([c["id"] for c in result["Traefik"]], ["CVE-2026-2004", "CVE-2026-2003"])

    @patch.object(CVEAlertsGenerator, "collect_new_cves")
    def test_generate_writes_grouped_report_and_history(self, mock_collect):
        self.generator.report_path = "test_cve_report.md"
        mock_collect.return_value = {
            "Grafana": [{**cve("CVE-2026-3000", "Grafana RCE", score=9.1, severity="CRITICAL"), "matched_by": "description"}],
            "K3s": [{**cve("CVE-2026-5000", "K3s token leak", score=9.8, severity="CRITICAL"), "matched_by": "project repository"}],
        }
        written = []
        with patch("builtins.open", create=True) as mock_file, \
             patch.object(self.generator.data_manager, "append_entry") as mock_append:
            mock_file.return_value.__enter__.return_value.write.side_effect = written.append
            self.assertTrue(self.generator.generate())
        output = "".join(written)
        self.assertLess(output.index("## Cluster"), output.index("## Observability"))
        self.assertIn("[CVE-2026-3000](https://nvd.nist.gov/vuln/detail/CVE-2026-3000) **9.1 Critical**", output)
        self.assertIn("### K3s", output)
        self.assertEqual(mock_append.call_count, 2)
        self.assertIn("CVE-2026-5000 | K3s |", mock_append.call_args_list[0].args[1])

    @patch.object(CVEAlertsGenerator, "collect_new_cves", return_value={})
    def test_generate_without_news(self, _collect):
        self.generator.report_path = "test_cve_report_none.md"
        self.assertFalse(self.generator.generate())
        self.assertFalse(os.path.exists("test_cve_report_none.md"))


if __name__ == "__main__":
    unittest.main()
