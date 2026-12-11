# Homelab CVE Alerts - 2026-12-11

Found **12** new CVE(s) affecting the homelab stack since the previous check.

## Observability

### Prometheus / Alertmanager / exporters
- [CVE-2026-131921](https://nvd.nist.gov/vuln/detail/CVE-2026-131921) **8.3 High** - In OpenStack skyline-apiserver before 9.0.1, the Prometheus query API performs its project isolation check by filtering query results on a project_id label that the caller can rewrite inside the PromQ... _(matched by description)_

## AI

### llama.cpp
- [CVE-2026-131837](https://nvd.nist.gov/vuln/detail/CVE-2026-131837) **8.1 High** - llama.cpp server_context_impl destroy vocab Use-After-Free Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of llama.... _(matched by project repository)_
- [CVE-2026-131828](https://nvd.nist.gov/vuln/detail/CVE-2026-131828) **7.8 High** - llama.cpp GGUF File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of llama.cpp. User inte... _(matched by project repository)_
- [CVE-2026-131832](https://nvd.nist.gov/vuln/detail/CVE-2026-131832) **7.8 High** - llama.cpp GGUF File Parsing GEMMA4A Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of ll... _(matched by project repository)_
- [CVE-2026-131833](https://nvd.nist.gov/vuln/detail/CVE-2026-131833) **7.8 High** - llama.cpp GGUF File Parsing set_swa_pattern Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installatio... _(matched by project repository)_
- [CVE-2026-131834](https://nvd.nist.gov/vuln/detail/CVE-2026-131834) **7.8 High** - llama.cpp Multimodal  GGUF File Parsing Out-Of-Bounds Write Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of llama... _(matched by project repository)_
- [CVE-2026-131835](https://nvd.nist.gov/vuln/detail/CVE-2026-131835) **7.8 High** - llama.cpp GGUF File Parsing HunyuanVL Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of ... _(matched by project repository)_
- [CVE-2026-131836](https://nvd.nist.gov/vuln/detail/CVE-2026-131836) **7.8 High** - llama.cpp GGUF File Parsing MINICPM-V Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of ... _(matched by project repository)_
- [CVE-2026-131830](https://nvd.nist.gov/vuln/detail/CVE-2026-131830) **5.5 Medium** - llama.cpp  GGUF File Parsing Integer Overflow Denial-of-Service Vulnerability. This vulnerability allows remote attackers to create a denial-of-service condition on affected installations of llama.cpp... _(matched by project repository)_
- [CVE-2026-131831](https://nvd.nist.gov/vuln/detail/CVE-2026-131831) **5.5 Medium** - llama.cpp MTMD Multimodal GGUF File Parsing Out-Of-Bounds Read Denial-of-Service Vulnerability. This vulnerability allows remote attackers to cause a denial of service on affected installations of lla... _(matched by project repository)_

## Apps and runtimes

### Python (CPython)
- [CVE-2026-111189](https://nvd.nist.gov/vuln/detail/CVE-2026-111189) - Affects orjson 3.5.0 through 3.13.0. orjson.loads() reads the buffer address and length from a C-contiguous memoryview without checking whether the view has been released. If an application erroneousl... _(matched by project repository)_

## Host

### sudo
- [CVE-2026-149763](https://nvd.nist.gov/vuln/detail/CVE-2026-149763) **8.7 High** - Sudo 1.9.8 through 1.9.17p2 contains a NULL pointer dereference vulnerability in sudo_logsrvd that allows unauthenticated remote attackers to crash the log server via a RestartMessage. Attackers can o... _(matched by project repository)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
