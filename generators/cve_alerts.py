"""Daily critical CVE alerts for the technologies the homelab runs.

Fetches every CVE that NVD published in the last week (one or a few paged requests, not one
search per technology: NVD allows 5 requests per 30 s without a key) and matches each against
the stack below by any of three signals:
  - CPE: the affected product in NVD's configurations (vendor:product)
  - repository: a reference to the project's GitHub repository
  - description: a pattern specific enough not to catch unrelated software
Only critical CVEs (CVSS 9.0 or higher) are reported. The others, and those NVD has not scored yet,
are not recorded as seen: one that is rated critical later in the week is still reported.
Already reported IDs (data/history.json) are skipped, so the week-long window only catches
CVEs that NVD published late. Set NVD_API_KEY for the higher rate limit (optional).

The Linux kernel is left out on purpose: it gets hundreds of CVEs a week, and the host's
unattended upgrades and reboot check handle it.
"""

import datetime as dt
import json
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

import requests

from .base import DataManager


@dataclass(frozen=True)
class Technology:
    name: str
    group: str
    words: str = ""                                  # regex on the description (case-insensitive)
    cpes: Tuple[str, ...] = ()                       # "vendor:product" from NVD CPE criteria
    repos: Tuple[str, ...] = ()                      # "owner/repo", or "owner/" for a whole org
    sites: Tuple[str, ...] = ()                      # the project's own advisory pages (reference URLs)
    pattern: Optional[re.Pattern] = field(default=None, compare=False)


VERSIONED = r"(?:before|through|prior to|versions?|v?\d)"


def subject(names: str) -> str:
    """The product is what the CVE is about, not just mentioned: the description starts with
    it, says "in <name>", or gives "<name> before/through/version"."""
    return (rf"^(?:an? |the )?(?:{names})\b(?![-.]\w)|\bin (?:the )?(?:{names})\b(?![-.]\w)"
            rf"|\b(?:{names}) (?:{VERSIONED})")


def tech(name, group, words="", cpes=(), repos=(), sites=()) -> Technology:
    return Technology(name, group, words, tuple(cpes), tuple(repos), tuple(sites),
                      re.compile(words, re.I | re.M) if words else None)


# Priority order: a CVE matching several technologies is listed under the first.
STACK: List[Technology] = [
    # Cluster
    tech("K3s", "Cluster", subject(r"K3s"), ["k3s:k3s", "suse:k3s", "rancher:k3s"],
         ["k3s-io/k3s", "rancher/local-path-provisioner", "k3s-io/klipper-lb", "k3s-io/klipper-helm"]),
    tech("Kubernetes", "Cluster", subject(r"Kubernetes|kube-apiserver|kubelet|kube-proxy|kubectl"),
         ["kubernetes:kubernetes", "kubernetes:kubelet", "kubernetes:kubectl", "kubernetes:apiserver"],
         ["kubernetes/kubernetes", "kubernetes/kube-state-metrics", "kubernetes-sigs/metrics-server"]),
    tech("containerd", "Cluster", subject(r"containerd"), ["linuxfoundation:containerd", "containerd:containerd"],
         ["containerd/containerd"]),
    tech("runc", "Cluster", subject(r"runc"), ["linuxfoundation:runc"], ["opencontainers/runc"]),
    tech("CoreDNS", "Cluster", subject(r"CoreDNS"), ["coredns.io:coredns", "coredns:coredns"], ["coredns/coredns"]),
    tech("Helm", "Cluster", subject(r"Helm"), ["helm:helm"], ["helm/helm"]),
    # Networking
    tech("Cilium / Hubble", "Networking", subject(r"Cilium|Hubble"), ["cilium:cilium"],
         ["cilium/cilium", "cilium/hubble"]),
    tech("Traefik", "Networking", subject(r"Traefik"), ["traefik:traefik", "traefiklabs:traefik"], ["traefik/traefik"]),
    tech("cert-manager", "Networking", subject(r"cert-manager"), ["cert-manager:cert-manager", "jetstack:cert-manager"],
         ["cert-manager/cert-manager"]),
    # Other products carry the name (Nginx Proxy Manager, NGINX Unit, Nginx UI); F5's own
    # advisories say "NGINX Open Source" or "NGINX Plus".
    tech("nginx", "Networking", r"\bNGINX (?:Open Source|Plus)\b", ["f5:nginx", "nginx:nginx", "f5:nginx_open_source"],
         ["nginx/nginx"], ["nginx.org/en/security_advisories"]),
    tech("Tailscale", "Networking", subject(r"Tailscale"), ["tailscale:tailscale"], ["tailscale/tailscale"],
         ["tailscale.com/security-bulletins"]),
    # GitOps
    tech("Argo CD", "GitOps", subject(r"Argo ?CD"), ["argoproj:argo_cd", "linuxfoundation:argo-cd", "linuxfoundation:argo_cd"],
         ["argoproj/argo-cd", "argoproj-labs/argocd-image-updater"]),
    tech("Argo Workflows", "GitOps", subject(r"Argo Workflows"), ["argoproj:argo_workflows", "linuxfoundation:argo_workflows"],
         ["argoproj/argo-workflows"]),
    tech("Sealed Secrets", "GitOps", subject(r"Sealed[ -]Secrets"), ["bitnami:sealed_secrets"], ["bitnami-labs/sealed-secrets"]),
    # Argo CD's own cache; nothing else uses Redis.
    tech("Redis", "GitOps", subject(r"Redis"), ["redis:redis", "redislabs:redis"], ["redis/redis"]),
    # Sign-in to Argo CD (certificate authproxy connector).
    tech("Dex", "GitOps", subject(r"Dex"), ["linuxfoundation:dex", "dexidp:dex"], ["dexidp/dex"]),
    # Observability
    tech("VictoriaMetrics / Logs / Traces", "Observability", subject(r"Victoria(?:Metrics|Logs|Traces)"),
         ["victoriametrics:victoriametrics"], ["VictoriaMetrics/"]),
    tech("Grafana", "Observability", subject(r"Grafana"), ["grafana:grafana"], ["grafana/grafana"],
         ["grafana.com/security"]),
    tech("Prometheus / Alertmanager / exporters", "Observability",
         subject(r"Prometheus|Alertmanager|node_exporter|blackbox_exporter"),
         ["prometheus:prometheus", "prometheus:alertmanager", "prometheus:node_exporter"], ["prometheus/"]),
    tech("OpenTelemetry", "Observability", subject(r"OpenTelemetry"), [], ["open-telemetry/"]),
    tech("ntfy", "Observability", subject(r"ntfy"), ["heckel:ntfy", "binwiederhier:ntfy"], ["binwiederhier/ntfy"]),
    # Small cluster tools, matched by their repository only.
    tech("Exporters and sidecars", "Observability", "", [],
         ["enix/x509-certificate-exporter", "staslevchenko/kent", "kiwigrid/k8s-sidecar"]),
    # Security
    tech("Falco", "Security", subject(r"Falco(?:sidekick)?"), ["sysdig:falco", "falco:falco"], ["falcosecurity/"]),
    tech("Tetragon", "Security", subject(r"Tetragon"), [], ["cilium/tetragon"]),
    tech("Trivy", "Security", subject(r"Trivy"), ["aquasec:trivy", "aquasecurity:trivy"], ["aquasecurity/trivy"]),
    # Apps and runtimes. Node.js and SQLite descriptions are left out: countless packages
    # "for Node.js" or products "using SQLite" have CVEs; their own CVEs carry the CPE or links.
    tech("Node.js", "Apps and runtimes", "", ["nodejs:node.js"], ["nodejs/node"],
         ["nodejs.org/en/blog/vulnerability"]),
    tech("SQLite", "Apps and runtimes", "", ["sqlite:sqlite"], ["sqlite/sqlite"], ["sqlite.org/"]),
    tech("PostgreSQL", "Apps and runtimes", "", ["postgresql:postgresql"], ["postgres/postgres"],
         ["postgresql.org/support/security"]),
    # PHP descriptions are left out too: "in PHP <app>" names thousands of PHP projects.
    tech("PHP", "Apps and runtimes", "", ["php:php"], ["php/php-src"], ["php.net/"]),
    # Inventory and Library (Koillection forks): Symfony, Twig and API Platform on FrankenPHP (Caddy).
    tech("Symfony / Twig / API Platform", "Apps and runtimes", subject(r"Symfony|Twig|API Platform"),
         ["sensiolabs:symfony", "symfony:symfony", "symfony:twig", "api-platform:core"],
         # Not the whole symfony/ org: Symfony UX (live components, icons) is not used.
         ["symfony/symfony", "twigphp/Twig", "api-platform/core"], ["symfony.com/cve-"]),
    tech("FrankenPHP / Caddy", "Apps and runtimes", subject(r"FrankenPHP|Caddy"), ["caddyserver:caddy"],
         ["php/frankenphp", "dunglas/frankenphp", "caddyserver/caddy"]),
    # Base of every app image (node:24-alpine, postgres:18-alpine).
    tech("Alpine (musl, apk-tools)", "Apps and runtimes", subject(r"Alpine Linux|apk-tools|musl(?: libc)?"),
         ["alpinelinux:alpine_linux", "alpinelinux:apk-tools", "musl-libc:musl"], []),
    tech("Python (CPython)", "Apps and runtimes", subject(r"CPython"), ["python:python"], ["python/cpython"]),
    tech("Dashy", "Apps and runtimes", subject(r"Dashy"), ["lissy93:dashy"], ["lissy93/dashy"]),
    tech("Koillection", "Apps and runtimes", subject(r"Koillection"), ["koillection:koillection"],
         ["benjaminjonard/koillection"]),
    tech("chess.js / chessground", "Apps and runtimes", subject(r"chess\.js|chessground"), [],
         ["jhlywa/chess.js", "lichess-org/chessground"]),
    # Host
    tech("Ubuntu", "Host", subject(r"Ubuntu"), [], [], ["ubuntu.com/security/notices"]),
    tech("OpenSSH", "Host", subject(r"OpenSSH|sshd"), ["openbsd:openssh"], ["openssh/openssh-portable"],
         ["openssh.com/"]),
    tech("sudo", "Host", subject(r"sudo|sudo-rs|sudoedit"), ["sudo_project:sudo", "todd_miller:sudo"],
         ["sudo-project/sudo", "trifectatechfoundation/sudo-rs"], ["sudo.ws/security"]),
    tech("systemd", "Host", subject(r"systemd"), ["systemd_project:systemd"], ["systemd/systemd"]),
    tech("restic", "Host", subject(r"restic"), ["restic:restic"], ["restic/restic"]),
    # ansible-core only, not Red Hat's Ansible Automation Platform.
    tech("Ansible", "Host", subject(r"ansible-core"), ["redhat:ansible_core", "ansible:ansible"], ["ansible/ansible"]),
]
GROUPS = list(dict.fromkeys(t.group for t in STACK))

NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
PAGE = 2000
CRITICAL_SCORE = 9.0   # CVSS v3 and v4 both rate 9.0 to 10.0 as critical
CPE = re.compile(r"^cpe:2\.3:[aho]:([^:]+):([^:]+):")
KERNEL = re.compile(r"\s*In the Linux kernel\b", re.I)
REPO = re.compile(r"github\.com/([^/\s]+)/([^/\s#?]+)", re.I)


class CVEAlertsGenerator:
    """Report new critical CVEs for the technologies the homelab runs."""

    def __init__(self, days_back: int = 7):
        self.topic = "cve_alerts"
        self.data_manager = DataManager()
        self.report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cve_alerts.md")
        self.now = dt.datetime.now(dt.timezone.utc)
        self.days_back = days_back
        self.headers = {"User-Agent": "homelab-cve-monitor/2.0", "Accept": "application/json"}
        if os.environ.get("NVD_API_KEY"):
            self.headers["apiKey"] = os.environ["NVD_API_KEY"]

    def get_seen_cves(self) -> Set[str]:
        """IDs already reported (history entries "CVE-... | technology | date")."""
        DataManager.ensure_data_file()
        with open(DataManager.DATA_FILE, "r") as f:
            data = json.load(f)
        seen = set()
        for entry in data.get(self.topic, {}).get("entries", []):
            seen.update(m.upper() for m in re.findall(r"(CVE-\d{4}-\d+|GHSA-[a-z0-9-]+)", entry, re.I))
        return seen

    # ------------------------------------------------------------------ NVD

    @staticmethod
    def parse(cve: Dict[str, Any]) -> Dict[str, Any]:
        """The fields used here from one NVD 2.0 `cve` object."""
        descriptions = cve.get("descriptions", [])
        english = next((d for d in descriptions if d.get("lang") == "en"), descriptions[0] if descriptions else {})
        desc = english.get("value", "")
        first_line = desc.split("\n")[0]
        cpes = set()
        for config in cve.get("configurations", []):
            for node in config.get("nodes", []):
                for match in node.get("cpeMatch", []):
                    m = CPE.match(match.get("criteria", ""))
                    if m:
                        cpes.add(f"{m.group(1)}:{m.group(2)}".lower())
        score, severity = None, ""
        metrics = cve.get("metrics", {})
        for key in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30"):
            if metrics.get(key):
                data = metrics[key][0].get("cvssData", {})
                score, severity = data.get("baseScore"), data.get("baseSeverity", "")
                break
        return {
            "id": cve.get("id", ""),
            "link": f"https://nvd.nist.gov/vuln/detail/{cve.get('id', '')}",
            "description": first_line[:200] + "..." if len(first_line) > 200 else first_line,
            "full_description": desc,
            "published": cve.get("published", ""),
            "cpes": cpes,
            "references": [ref.get("url", "") for ref in cve.get("references", [])],
            "score": score,
            "severity": severity,
        }

    def fetch_recent_cves(self, max_retries: int = 3) -> List[Dict[str, Any]]:
        """Every CVE published in the last `days_back` days, all pages."""
        start = (self.now - dt.timedelta(days=self.days_back)).strftime("%Y-%m-%dT%H:%M:%S.000")
        end = self.now.strftime("%Y-%m-%dT%H:%M:%S.000")
        results: List[Dict[str, Any]] = []
        index, total = 0, None
        while total is None or index < total:
            params = {"pubStartDate": start, "pubEndDate": end, "resultsPerPage": PAGE, "startIndex": index}
            response = None
            for attempt in range(max_retries):
                try:
                    response = requests.get(NVD_URL, params=params, headers=self.headers, timeout=90)
                except requests.RequestException as error:
                    print(f"[WARNING] NVD request failed (attempt {attempt + 1}): {error}")
                    response = None
                    time.sleep(6 * (attempt + 1))
                    continue
                if response.status_code == 200:
                    break
                if response.status_code in (403, 429, 503):
                    wait = 6 * (attempt + 1)
                    print(f"[INFO] NVD returned {response.status_code}; waiting {wait}s")
                    time.sleep(wait)
                    continue
                raise RuntimeError(f"NVD API returned HTTP {response.status_code}")
            if response is None or response.status_code != 200:
                # Fail loudly: an empty result would read as "no new CVEs".
                raise RuntimeError("NVD API unreachable after retries")
            data = response.json()
            total = data.get("totalResults", 0)
            page = [self.parse(item.get("cve", {})) for item in data.get("vulnerabilities", [])]
            results.extend(page)
            index += len(page)
            if not page:
                break
            if index < total:
                time.sleep(6)   # stay under the anonymous rate limit
        return results

    # ------------------------------------------------------------------ matching

    @staticmethod
    def match(cve: Dict[str, Any]) -> Optional[Tuple[Technology, str]]:
        """The homelab technology a CVE affects and why, or None."""
        cpes = cve.get("cpes", set())
        repos = set()
        for ref in cve.get("references", []):
            for owner, repo in REPO.findall(ref):
                repos.add(f"{owner}/{repo.removesuffix('.git')}".lower())
        desc = cve.get("full_description") or cve.get("description", "")
        if KERNEL.match(desc) or any(c.startswith("linux:linux_kernel") for c in cpes):
            return None   # left out on purpose (module docstring)
        refs = [ref.lower() for ref in cve.get("references", [])]
        for t in STACK:
            if any(c in cpes for c in t.cpes):
                return t, "affected product"
            for r in (r.lower() for r in t.repos):
                if (r.endswith("/") and any(x.startswith(r) for x in repos)) or r in repos:
                    return t, "project repository"
            if any(site.lower() in ref for site in t.sites for ref in refs):
                return t, "project advisory"
            if t.pattern and t.pattern.search(desc):
                return t, "description"
        return None

    def collect_new_cves(self) -> Dict[str, List[Dict[str, Any]]]:
        """New critical CVEs by technology name (only technologies with any), highest score first."""
        seen = self.get_seen_cves()
        found: Dict[str, List[Dict[str, Any]]] = {}
        for cve in self.fetch_recent_cves():
            if not cve["id"] or cve["id"].upper() in seen:
                continue
            if (cve.get("score") or 0) < CRITICAL_SCORE:
                continue
            hit = self.match(cve)
            if hit:
                technology, reason = hit
                found.setdefault(technology.name, []).append({**cve, "matched_by": reason})
        for items in found.values():
            items.sort(key=lambda c: -(c.get("score") or 0))
        return found

    # ------------------------------------------------------------------ report

    def generate(self) -> bool:
        """Find new critical CVEs, update history, and write the markdown report."""
        print(f"[*] Checking NVD for new critical CVEs affecting {len(STACK)} homelab technologies...")
        new_cves = self.collect_new_cves()
        total_new = sum(len(items) for items in new_cves.values())
        if total_new == 0:
            print("[INFO] No new critical CVEs detected since last run.")
            if os.path.exists(self.report_path):
                os.remove(self.report_path)
            return False

        print(f"[ALERT] Found {total_new} new critical CVE(s)!")
        date_str = self.now.date().isoformat()
        lines = [
            f"# Homelab Critical CVE Alerts - {date_str}",
            "",
            f"Found **{total_new}** new critical CVE(s) affecting the homelab stack since the previous check.",
            "",
        ]
        for group in GROUPS:
            names = [t.name for t in STACK if t.group == group and t.name in new_cves]
            if not names:
                continue
            lines += [f"## {group}", ""]
            for name in names:
                lines.append(f"### {name}")
                for item in new_cves[name]:
                    score = f" **{item['score']} {item['severity'].title()}**" if item.get("score") else ""
                    desc = item.get("description", "").strip()
                    why = f" _(matched by {item['matched_by']})_" if item.get("matched_by") else ""
                    lines.append(f"- [{item['id']}]({item['link']}){score} - {desc}{why}")
                    self.data_manager.append_entry(self.topic, f"{item['id']} | {name} | {date_str}")
                lines.append("")
        lines.append(f"_Only critical CVEs (CVSS {CRITICAL_SCORE} or higher) are listed. Watched: {', '.join(t.name for t in STACK)}. Linux kernel CVEs are not listed._")

        with open(self.report_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print(f"[SUCCESS] Report saved to {self.report_path}")
        return True


def generate_cve_alerts() -> bool:
    """Generate the daily homelab critical CVE alerts report."""
    return CVEAlertsGenerator().generate()


if __name__ == "__main__":
    generate_cve_alerts()
