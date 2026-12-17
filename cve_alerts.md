# Homelab CVE Alerts - 2026-12-17

Found **7** new CVE(s) affecting the homelab stack since the previous check.

## Cluster

### Kubernetes
- [CVE-2026-153332](https://nvd.nist.gov/vuln/detail/CVE-2026-153332) **6.7 Medium** - A security issue was discovered in @kubernetes/client-node version 2.0.2 where the legacy gcp and azure kubeconfig auth-provider authenticators bypass the opt-in, defense-in-depth ExecCredentialPlugin... _(matched by project repository)_

## Observability

### OpenTelemetry
- [CVE-2026-154858](https://nvd.nist.gov/vuln/detail/CVE-2026-154858) **7.5 High** - Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has a NULL pointer dereference in the opentelemetry() destination. type_cast_to_boolean() in lib/logmsg/type-hinting.c returns failure for a zero-l... _(matched by description)_

## Apps and runtimes

### SQLite
- [CVE-2026-154739](https://nvd.nist.gov/vuln/detail/CVE-2026-154739) **8.5 High** - SQLite through 3.55.0 built with FTS5 contains a heap buffer overflow vulnerability that allows attackers able to execute SQL to corrupt heap memory via FTS5 tables with pgsz=65536. Attackers can issu... _(matched by project repository)_
- [CVE-2026-154740](https://nvd.nist.gov/vuln/detail/CVE-2026-154740) **8.5 High** - SQLite through 3.55.0 built with FTS5 contains a heap buffer overflow vulnerability in fts5MergePrefixLists() that allows attackers to write past buffer bounds by supplying crafted FTS5 indexes. Attac... _(matched by project repository)_
- [CVE-2026-154741](https://nvd.nist.gov/vuln/detail/CVE-2026-154741) **4.8 Medium** - SQLite through 3.55.0 built with FTS5 contains a use-after-free vulnerability in fts5ApiCallback() that resolves auxiliary function cursors by forgeable integer IDs. Attackers can supply a crafted dat... _(matched by project repository)_
- [CVE-2026-154742](https://nvd.nist.gov/vuln/detail/CVE-2026-154742) **4.8 Medium** - SQLite through 3.55.0 built with FTS5 contains a heap buffer over-read in fts5FlushOneHash() when secure-delete is enabled, caused by fts5SegIterNext() not clearing the bDelete flag during fts5vocab s... _(matched by project repository)_

## Host

### sudo
- [CVE-2026-155025](https://nvd.nist.gov/vuln/detail/CVE-2026-155025) **7.3 High** - Sudo 1.9.9 through 1.9.17p2 contains a double free vulnerability in the DSO-based command intercept implementation in src/exec_intercept.c. Local users running commands under intercept or log_subcmds ... _(matched by project repository)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
