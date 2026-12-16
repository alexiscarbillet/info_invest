# Homelab CVE Alerts - 2026-12-16

Found **1** new CVE(s) affecting the homelab stack since the previous check.

## Apps and runtimes

### SQLite
- [CVE-2026-152923](https://nvd.nist.gov/vuln/detail/CVE-2026-152923) **4.8 Medium** - SQLite through 3.55.0 contains a use-after-free vulnerability in the FTS5 extension that allows attackers able to execute SQL statements to read freed heap memory via exhausted ORDER BY rank cursors. ... _(matched by project repository)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
