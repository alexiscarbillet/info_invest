"""Daily CVE Alert Generator for Azure, GCP, and AWS."""

import datetime as dt
import json
import os
import re
from typing import Dict, List, Set
import requests

from .base import DataManager


class CVEAlertsGenerator:
    """Monitor and report new CVEs for Azure, GCP, and AWS."""

    def __init__(self):
        self.topic = "cve_alerts"
        self.data_manager = DataManager()
        self.report_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "cve_alerts.md"
        )
        self.now = dt.datetime.now(dt.timezone.utc)
        self.headers = {
            "User-Agent": "info-invest-cve-monitor/1.0",
            "Accept": "application/json",
        }

    def get_seen_cves(self) -> Set[str]:
        """Load set of already seen CVE IDs from history."""
        history_raw = self.data_manager.load_history(self.topic)
        DataManager.ensure_data_file()
        with open(DataManager.DATA_FILE, "r") as f:
            data = json.load(f)

        entries = data.get(self.topic, {}).get("entries", [])
        seen = set()
        for entry in entries:
            matches = re.findall(r"(CVE-\d{4}-\d+|GHSA-[a-z0-9-]+)", entry, re.I)
            seen.update(matches)
        return seen

    def fetch_nvd_cves(self, query: str, days_back: int = 7) -> List[Dict[str, str]]:
        """Fetch CVEs from the NVD 2.0 API matching a keyword."""
        start = (self.now - dt.timedelta(days=days_back)).strftime(
            "%Y-%m-%dT%H:%M:%S.000"
        )
        end = self.now.strftime("%Y-%m-%dT%H:%M:%S.000")
        url = (
            f"https://services.nvd.nist.gov/rest/json/cves/2.0"
            f"?keywordSearch={requests.utils.quote(query)}"
            f"&pubStartDate={start}&pubEndDate={end}"
        )

        results = []
        try:
            response = requests.get(url, headers=self.headers, timeout=15)
            if response.status_code == 200:
                data = response.json()
                for item in data.get("vulnerabilities", []):
                    cve = item.get("cve", {})
                    cve_id = cve.get("id")
                    if not cve_id:
                        continue
                    descriptions = cve.get("descriptions", [])
                    desc = descriptions[0].get("value", "") if descriptions else ""
                    first_line = desc.split("\n")[0]
                    short_desc = (
                        first_line[:160] + "..." if len(first_line) > 160 else first_line
                    )
                    results.append(
                        {
                            "id": cve_id,
                            "link": f"https://nvd.nist.gov/vuln/detail/{cve_id}",
                            "description": short_desc,
                            "published": cve.get("published", ""),
                        }
                    )
            else:
                print(f"[WARNING] NVD API returned HTTP {response.status_code} for query '{query}'")
        except Exception as error:
            print(f"[WARNING] Error querying NVD for '{query}': {error}")

        return results

    def collect_new_cves(self) -> Dict[str, List[Dict[str, str]]]:
        """Collect all new CVEs grouped by platform."""
        seen = self.get_seen_cves()

        # 1. Azure CVEs
        azure_cves = self.fetch_nvd_cves("Azure")
        new_azure = [c for c in azure_cves if c["id"] not in seen]

        # 2. GCP CVEs
        gcp_cves = self.fetch_nvd_cves("Google Cloud")
        new_gcp = [
            c
            for c in gcp_cves
            if c["id"] not in seen and c["id"] not in {x["id"] for x in new_azure}
        ]

        # 3. AWS CVEs
        aws_cves = self.fetch_nvd_cves("Amazon Web Services")
        new_aws = [
            c
            for c in aws_cves
            if c["id"] not in seen
            and c["id"] not in {x["id"] for x in new_azure}
            and c["id"] not in {x["id"] for x in new_gcp}
        ]

        return {
            "Azure": new_azure,
            "GCP": new_gcp,
            "AWS": new_aws,
        }

    def generate(self) -> bool:
        """Find new CVEs, update history, and generate markdown report."""
        print("[*] Checking for new CVEs in Azure, GCP, and AWS...")
        new_cves = self.collect_new_cves()

        total_new = sum(len(items) for items in new_cves.values())

        if total_new == 0:
            print("[INFO] No new CVEs detected since last run.")
            if os.path.exists(self.report_path):
                os.remove(self.report_path)
            return False

        print(f"[ALERT] Found {total_new} new CVE(s)!")
        date_str = self.now.date().isoformat()
        lines = [
            f"# Daily CVE Alerts - {date_str}",
            "",
            f"Found **{total_new}** new CVE(s) across Azure, GCP, and AWS since the previous check.",
            "",
        ]

        for platform, items in new_cves.items():
            lines.append(f"## {platform}")
            if not items:
                lines.append("No new CVEs detected.")
            else:
                for item in items:
                    cve_id = item["id"]
                    link = item["link"]
                    desc = item.get("description", "").strip()
                    desc_str = f" - {desc}" if desc else ""
                    lines.append(f"- [{cve_id}]({link}){desc_str}")
                    # Save entry to history
                    self.data_manager.append_entry(
                        self.topic, f"{cve_id} | {platform} | {date_str}"
                    )
            lines.append("")

        report_content = "\n".join(lines)
        with open(self.report_path, "w", encoding="utf-8") as f:
            f.write(report_content)

        print(f"[SUCCESS] Report saved to {self.report_path}")
        return True


def generate_cve_alerts() -> bool:
    """Generate the daily CVE alerts report."""
    return CVEAlertsGenerator().generate()


if __name__ == "__main__":
    generate_cve_alerts()