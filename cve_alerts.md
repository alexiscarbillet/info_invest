# Homelab CVE Alerts - 2026-12-08

Found **21** new CVE(s) affecting the homelab stack since the previous check.

## Cluster

### runc
- [CVE-2026-119101](https://nvd.nist.gov/vuln/detail/CVE-2026-119101) **7.9 High** - A flaw was found in runc. This vulnerability allows an attacker to break container isolation by supplying a malicious container image. During container checkpoint and restore operations, runc fails to... _(matched by project repository)_
- [CVE-2026-115520](https://nvd.nist.gov/vuln/detail/CVE-2026-115520) **7.9 High** - A flaw was found in crun. This vulnerability allows an attacker to achieve privilege escalation by supplying a malicious container image. During container checkpoint and restore operations, crun fails... _(matched by project repository)_

## GitOps

### Argo CD
- [CVE-2026-145491](https://nvd.nist.gov/vuln/detail/CVE-2026-145491) **2.3 Low** - Argo CD through 3.6.4 contains an authorization bypass vulnerability that allows repository contributors to evade name-scoped clusterResourceBlacklist entries by using generateName-only PreDelete/Post... _(matched by project repository)_

## Observability

### Grafana
- [CVE-2026-96433](https://nvd.nist.gov/vuln/detail/CVE-2026-96433) **8.7 High** - A user with query access to a Snowflake data source can wrap PUT or GET commands in a SQL macro to get past the file-transfer check added for CVE-2026-28381 and write files on the Grafana server, whic... _(matched by project advisory)_
- [CVE-2026-110338](https://nvd.nist.gov/vuln/detail/CVE-2026-110338) **8.2 High** - A user with query access to a Zabbix data source can use its resource proxy to call Zabbix API methods with the data source's stored credentials, without the plugin checking their Grafana role. This l... _(matched by project advisory)_
- [CVE-2026-107561](https://nvd.nist.gov/vuln/detail/CVE-2026-107561) **7.7 High** - A user with permission to test contact points but not to change their protected fields can send a contact point's stored credentials to a destination of their choice, or read them from the error respo... _(matched by project advisory)_
- [CVE-2026-106478](https://nvd.nist.gov/vuln/detail/CVE-2026-106478) **7.7 High** - A user with query access to a Datadog data source can use its resource proxy to send GET requests to other Datadog API paths with the data source's API and application keys, and read any data those ke... _(matched by project advisory)_
- [CVE-2026-106480](https://nvd.nist.gov/vuln/detail/CVE-2026-106480) **7.7 High** - A user with query access to a Dynatrace data source can use its resource proxy to send GET requests to any path on the configured Dynatrace environment with the data source's API token, and read whate... _(matched by project advisory)_
- [CVE-2026-106481](https://nvd.nist.gov/vuln/detail/CVE-2026-106481) **7.7 High** - A user with query access to a Wavefront data source can use its resource proxy to send GET requests to any path on the configured Wavefront instance with the data source's API token, and read whatever... _(matched by project advisory)_
- [CVE-2026-106474](https://nvd.nist.gov/vuln/detail/CVE-2026-106474) **7.1 High** - A user with query access to an OpenSearch data source can use its resource proxy to send requests with arbitrary methods and paths to OpenSearch using the data source's stored credentials, letting the... _(matched by project advisory)_
- [CVE-2026-88943](https://nvd.nist.gov/vuln/detail/CVE-2026-88943) **6.5 Medium** - The Kubernetes-style snapshot API in Grafana authorized snapshot deletion using only the org-wide snapshots:delete permission, without checking the caller's access to the snapshot's underlying dashboa... _(matched by project advisory)_
- [CVE-2026-11574](https://nvd.nist.gov/vuln/detail/CVE-2026-11574) **6.1 Medium** - An administrator can point a Git Sync repository at an internal address or an external host, causing Grafana to send requests there along with the repository's configured access token (server-side req... _(matched by project advisory)_
- [CVE-2026-88960](https://nvd.nist.gov/vuln/detail/CVE-2026-88960) **5.9 Medium** - An unauthenticated attacker who has obtained encrypted values from a Grafana database, for example from a backup, can submit them to the login page in a cookie and read back the decrypted secrets, suc... _(matched by project advisory)_
- [CVE-2026-19551](https://nvd.nist.gov/vuln/detail/CVE-2026-19551) **5.9 Medium** - An authenticated user who belongs to more than one organization can read and modify dashboards and annotations in another organization, and change dashboard permissions, because cached basic-role perm... _(matched by project advisory)_
- [CVE-2026-13438](https://nvd.nist.gov/vuln/detail/CVE-2026-13438) **5.4 Medium** - When the kubernetesShortURLs feature is enabled, any signed-in user, including one with no organization role, can list, read and delete other users' short URLs through the ShortURL Kubernetes API (mis... _(matched by project advisory)_
- [CVE-2026-106479](https://nvd.nist.gov/vuln/detail/CVE-2026-106479) **4.3 Medium** - A user with query access to a Splunk data source can make the plugin send GET requests to arbitrary Splunk REST API paths with the data source's credentials and list the names of the objects there, su... _(matched by project advisory)_
- [CVE-2026-108289](https://nvd.nist.gov/vuln/detail/CVE-2026-108289) **4.3 Medium** - An Editor with write access to a folder synced through Git Sync can move a provisioned dashboard into a folder where they have no write permission, because the move only checked permissions on the sou... _(matched by project advisory)_

## Apps and runtimes

### SQLite
- [CVE-2026-145576](https://nvd.nist.gov/vuln/detail/CVE-2026-145576) **4.8 Medium** - SQLite 3.23.0 before 3.53.2 contains a heap buffer over-read vulnerability in the zipfile extension that allows attackers to leak heap memory via embedded NUL bytes in ZIP entry filenames. Attackers c... _(matched by project repository)_
- [CVE-2026-145577](https://nvd.nist.gov/vuln/detail/CVE-2026-145577) **2.0 Low** - SQLite before 3.54.0 contains an authorizer bypass vulnerability in xferOptimization() that allows attackers to read protected tables by skipping SQLITE_SELECT and SQLITE_READ authorizer checks. Attac... _(matched by project repository)_

### Mealie
- [CVE-2026-144594](https://nvd.nist.gov/vuln/detail/CVE-2026-144594) **5.3 Medium** - Mealie 3.22.0 through 3.32.0 contains a server-side request forgery vulnerability that allows authenticated users to bypass safehttp address validation by triggering FlareSolverr escalation during rec... _(matched by project repository)_
- [CVE-2026-145257](https://nvd.nist.gov/vuln/detail/CVE-2026-145257) **5.1 Medium** - Mealie before 3.31.0 contains an HTML injection vulnerability that allows authenticated users with GROUP_INVITE permission to inject markup into invitation emails via an unvalidated token. Attackers c... _(matched by project repository)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
