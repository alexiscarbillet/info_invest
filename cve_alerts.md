# Homelab CVE Alerts - 2026-12-15

Found **2** new CVE(s) affecting the homelab stack since the previous check.

## Observability

### Grafana
- [CVE-2026-145352](https://nvd.nist.gov/vuln/detail/CVE-2026-145352) **6.1 Medium** - A symbolic link following vulnerability was found in the post-installation scriptlet of the Red Hat Grafana package. The scriptlet runs with root privileges on every installation, upgrade, or reinstal... _(matched by description)_

### OpenTelemetry
- [CVE-2026-152067](https://nvd.nist.gov/vuln/detail/CVE-2026-152067) **8.2 High** - Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has an out-of-bounds read in the opentelemetry() destination. In modules/grpc/otel/otel-protobuf-formatter.cpp, _get_string() returns an empty stri... _(matched by description)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
