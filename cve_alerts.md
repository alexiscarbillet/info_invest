# Homelab CVE Alerts - 2026-12-16

Found **9** new CVE(s) affecting the homelab stack since the previous check.

## Cluster

### Kubernetes
- [CVE-2026-154488](https://nvd.nist.gov/vuln/detail/CVE-2026-154488) - In containerd 2.2 before 2.2.10 and 2.3 before 2.3.7 on Linux, the CRI plugin leaks read-only mounts and pinned snapshots when restoring a container from a checkpoint image fails. Repeatedly creating ... _(matched by description)_
- [CVE-2026-154489](https://nvd.nist.gov/vuln/detail/CVE-2026-154489) - In containerd 2.0 before 2.0.14, 2.2 before 2.2.10, 2.3 before 2.3.7 and 2.4 before 2.4.2, an image pull writes layer data into the content store without limiting the incoming bytes to the layer's dec... _(matched by description)_

### containerd
- [CVE-2026-154490](https://nvd.nist.gov/vuln/detail/CVE-2026-154490) - In containerd 2.2 before 2.2.10, 2.3 before 2.3.7 and 2.4 before 2.4.2, a registry can crash the containerd daemon during an image pull when parallel layer fetch is enabled. A crafted Content-Length h... _(matched by project repository)_

## Observability

### Grafana
- [CVE-2026-132090](https://nvd.nist.gov/vuln/detail/CVE-2026-132090) **4.3 Medium** - In Grafana Enterprise Logs, a user whose token is restricted by a label-based access control (LBAC) policy could read log patterns, label names and values, structured metadata fields and log volumes f... _(matched by project advisory)_
- [CVE-2026-121467](https://nvd.nist.gov/vuln/detail/CVE-2026-121467) **4.2 Medium** - The Datadog data source plugin kept the secure SOCKS proxy (Private Data Source Connect) settings of the most recently loaded proxy-enabled data source in a process-wide variable and applied them to d... _(matched by project advisory)_

## Host

### Ubuntu
- [CVE-2026-149628](https://nvd.nist.gov/vuln/detail/CVE-2026-149628) **8.3 High** - UriSigner checks the hash of a URI against its query string, as parse_url() and parse_str() read it. These functions rewrite control characters to _, and parse_str() also turns ., spaces and [ in para... _(matched by description)_
- [CVE-2026-149611](https://nvd.nist.gov/vuln/detail/CVE-2026-149611) **8.2 High** - XmlEncoder::decode() refuses documents that have a document type, but it checked them after loading the document. libxml processes the internal subset of the document type first. With libxml before 2.... _(matched by description)_
- [CVE-2026-151738](https://nvd.nist.gov/vuln/detail/CVE-2026-151738) **8.2 High** - The Xml constraint, added in Symfony 8.1, parses the value with simplexml_load_string() to check that it's well-formed. libxml processes the internal subset of the document type first. Before libxml 2... _(matched by description)_
- [CVE-2026-152731](https://nvd.nist.gov/vuln/detail/CVE-2026-152731) **5.3 Medium** - The fix for CVE-2026-55877 (GHSA-6v8j-33hc-mv84) sanitizes the body of Iconify icons before they are rendered inline. IconFactory::fromBody() wraps the body in an <svg> element and parses it. When the... _(matched by description)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
