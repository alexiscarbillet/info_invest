# Homelab CVE Alerts - 2026-12-12

Found **2** new CVE(s) affecting the homelab stack since the previous check.

## Apps and runtimes

### Python (CPython)
- [CVE-2026-147483](https://nvd.nist.gov/vuln/detail/CVE-2026-147483) **6.9 Medium** - When http.client parsed a server response with multiple Content-Length headers, it arbitrarily chose one to accept. This could enable response splitting attacks if the client is behind a proxy or simi... _(matched by project repository)_

## Host

### sudo
- [CVE-2026-150135](https://nvd.nist.gov/vuln/detail/CVE-2026-150135) **8.7 High** - Sudo 1.9.8 through 1.9.17p2 contains a NULL pointer dereference vulnerability in sudo_logsrvd that allows unauthenticated remote attackers to crash the log server. Attackers can send an AlertMessage f... _(matched by project repository)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
