# Homelab CVE Alerts - 2026-12-09

Found **2** new CVE(s) affecting the homelab stack since the previous check.

## Cluster

### Kubernetes
- [CVE-2026-133354](https://nvd.nist.gov/vuln/detail/CVE-2026-133354) **9.9 Critical** - A privilege escalation flaw was found in OpenShift Operator Lifecycle Manager (OLMv0). When a ClusterServiceVersion lists a custom resource definition under customresourcedefinitions.owned, OLM genera... _(matched by description)_

## Host

### OpenSSH
- [CVE-2026-125570](https://nvd.nist.gov/vuln/detail/CVE-2026-125570) **9.8 Critical** - Stack-based buffer overflow in OpenSSH for Windows allows an unauthorized attacker to execute code over a network. _(matched by description)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
