"""Daily CVE Alert Generator for Azure, GCP, and AWS."""

import datetime as dt
import json
import os
import re
import time
from typing import Any, Dict, List, Set
import requests

from .base import DataManager


class CVEAlertsGenerator:
    """Monitor and report new CVEs for Azure, GCP, and AWS."""

    AMAZON_CNA_IDENTIFIERS = {
        "ff89ba41-3aa1-4d27-914a-91399e9639e5",  # Amazon.com, Inc. CNA UUID
    }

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

    @classmethod
    def is_aws_cve(cls, cve_item: Dict[str, Any]) -> bool:
        """Verify whether a CVE is genuinely associated with AWS / Amazon services."""
        # 1. Assigned by Amazon's official CNA
        source_id = cve_item.get("source_identifier", "")
        if source_id in cls.AMAZON_CNA_IDENTIFIERS or source_id.endswith("@amazon.com"):
            return True

        # 2. Contains official AWS/Amazon reference links
        refs = cve_item.get("references", [])
        if any(
            re.search(
                r"(aws\.amazon\.com|amazon\.com/security|github\.com/aws/|github\.com/awslabs/)",
                ref,
                re.I,
            )
            for ref in refs
        ):
            return True

        # 3. Description text matching
        desc = cve_item.get("full_description", cve_item.get("description", ""))
        # Exclude common false positives matching 'aws' substring or unrelated tools
        if re.search(r"\b(awstats|awservices|woo\s*labels)\b", desc, re.I):
            return False

        # Explicit mentions of Amazon cloud services or branded software
        if re.search(
            r"\b(Amazon Web Services|Amazon Linux|Amazon EKS|Amazon ECS|Amazon S3|Amazon EC2|Amazon Athena|Amazon Aurora|Amazon DynamoDB|Amazon RDS|Amazon CloudFront|Amazon Lambda)\b",
            desc,
            re.I,
        ):
            return True

        # Matches AWS when combined with cloud/infrastructure/service terminology
        if re.search(r"\bAWS\b", desc, re.I):
            cloud_indicators = [
                "amazon",
                "cloud",
                "s3",
                "lambda",
                "ec2",
                "iam",
                "cdk",
                "amplify",
                "serverless",
                "sigv4",
                "sdk",
                "cli",
                "efs",
                "sam",
                "csi",
                "toolkit",
                "powertools",
            ]
            if any(term in desc.lower() for term in cloud_indicators):
                return True

        return False

    def fetch_nvd_cves(
        self, query: str, days_back: int = 7, max_retries: int = 3
    ) -> List[Dict[str, Any]]:
        """Fetch CVEs from the NVD 2.0 API matching a keyword with retry backoff."""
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
        for attempt in range(max_retries):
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
                                "full_description": desc,
                                "published": cve.get("published", ""),
                                "source_identifier": cve.get("sourceIdentifier", ""),
                                "references": [
                                    ref.get("url", "") for ref in cve.get("references", [])
                                ],
                            }
                        )
                    break
                elif response.status_code in (429, 503):
                    wait_time = 6 * (attempt + 1)
                    print(
                        f"[INFO] NVD rate limit ({response.status_code}) for '{query}'. Waiting {wait_time}s..."
                    )
                    time.sleep(wait_time)
                else:
                    print(
                        f"[WARNING] NVD API returned HTTP {response.status_code} for query '{query}'"
                    )
                    break
            except Exception as error:
                print(f"[WARNING] Error querying NVD for '{query}' (attempt {attempt+1}): {error}")
                if attempt < max_retries - 1:
                    time.sleep(3)

        return results

    def collect_new_cves(self) -> Dict[str, List[Dict[str, Any]]]:
        """Collect all new CVEs grouped by platform."""
        seen = self.get_seen_cves()

        # 1. Azure CVEs
        azure_cves = self.fetch_nvd_cves("Azure")
        new_azure = [c for c in azure_cves if c["id"] not in seen]

        time.sleep(2)

        # 2. GCP CVEs (query "Google Cloud" and "GCP")
        gcp_cves = self.fetch_nvd_cves("Google Cloud")
        gcp_seen_ids = {c["id"] for c in gcp_cves}
        time.sleep(2)
        for c in self.fetch_nvd_cves("GCP"):
            if c["id"] not in gcp_seen_ids:
                gcp_cves.append(c)
                gcp_seen_ids.add(c["id"])

        new_gcp = [
            c
            for c in gcp_cves
            if c["id"] not in seen and c["id"] not in {x["id"] for x in new_azure}
        ]

        time.sleep(2)

        # 3. AWS CVEs (query both "AWS" and "Amazon Web Services", with verification)
        raw_aws = self.fetch_nvd_cves("AWS")
        aws_seen_ids = {c["id"] for c in raw_aws}
        time.sleep(2)
        for c in self.fetch_nvd_cves("Amazon Web Services"):
            if c["id"] not in aws_seen_ids:
                raw_aws.append(c)
                aws_seen_ids.add(c["id"])

        filtered_aws = [c for c in raw_aws if self.is_aws_cve(c)]
        new_aws = [
            c
            for c in filtered_aws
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