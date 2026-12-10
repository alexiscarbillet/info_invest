# Homelab CVE Alerts - 2026-12-10

Found **33** new CVE(s) affecting the homelab stack since the previous check.

## Cluster

### Kubernetes
- [CVE-2026-126533](https://nvd.nist.gov/vuln/detail/CVE-2026-126533) **8.8 High** - A security issue was discovered in Kubernetes where an authenticated user who can create resources and control Services, Pods, or Nodes may be able to obtain the kube-controller-manager garbage collec... _(matched by project repository)_
- [CVE-2026-124275](https://nvd.nist.gov/vuln/detail/CVE-2026-124275) **8.0 High** - A security issue was discovered in Kubernetes where an authenticated user who can create or update a CustomResourceDefinition, and read its custom resources, may be able to execute arbitrary code as t... _(matched by project repository)_

## Networking

### Traefik
- [CVE-2026-147640](https://nvd.nist.gov/vuln/detail/CVE-2026-147640) **8.7 High** - Traefik from 3.0.0 before 3.7.20 contains an unbounded memory consumption vulnerability in the Compress middleware's Brotli writer, which holds megabytes of state per in-flight response. Unauthenticat... _(matched by project repository)_
- [CVE-2026-147641](https://nvd.nist.gov/vuln/detail/CVE-2026-147641) **6.3 Medium** - Traefik 2.x before 2.11.64, 3.x before 3.7.20, and 3.8.0 release candidates before 3.8.0 have a TLS options conflict detection flaw: Host and HostSNI matchers treat trailing-dot host names as identica... _(matched by project repository)_
- [CVE-2026-147639](https://nvd.nist.gov/vuln/detail/CVE-2026-147639) **5.6 Medium** - Traefik 3.0.0 before 3.7.20 and 3.8.0-rc.1 before 3.8.0 does not redact the Docker and Swarm provider password, Knative provider token, or HTTP provider headers when logging static configuration at DE... _(matched by project repository)_

### nginx
- [CVE-2026-136269](https://nvd.nist.gov/vuln/detail/CVE-2026-136269) **7.2 High** - Description _(matched by description)_
- [CVE-2026-137447](https://nvd.nist.gov/vuln/detail/CVE-2026-137447) **7.1 High** - Description _(matched by description)_
- [CVE-2026-137663](https://nvd.nist.gov/vuln/detail/CVE-2026-137663) **6.9 Medium** - Description _(matched by description)_
- [CVE-2026-141128](https://nvd.nist.gov/vuln/detail/CVE-2026-141128) **6.9 Medium** - Description _(matched by description)_
- [CVE-2026-141132](https://nvd.nist.gov/vuln/detail/CVE-2026-141132) **6.9 Medium** - This issue affects NGINX Plus or NGINX Open Source configurations that use the underscores_in_headers directive with proxying to FastCGI, uWsgi, or SCGI backends. With this configuration, a specially ... _(matched by description)_
- [CVE-2026-141133](https://nvd.nist.gov/vuln/detail/CVE-2026-141133) **6.9 Medium** - When NGINX Plus or NGINX Open Source has the root or alias directives built from a variable that contains a null character, NGINX copies the resulting path with a routine that stops at the null while ... _(matched by description)_
- [CVE-2026-141135](https://nvd.nist.gov/vuln/detail/CVE-2026-141135) **6.9 Medium** - This issue affects NGINX Plus and NGINX Open Source configurations that serve HTTP/3 over QUIC and enable Online Certificate Status Protocol (OCSP) stapling (ssl_stapling) or client-certificate OCSP v... _(matched by description)_
- [CVE-2026-141138](https://nvd.nist.gov/vuln/detail/CVE-2026-141138) **4.8 Medium** - When NGINX Plus or NGINX Open Source is configured to serve files with the ngx_http_mp4_module module using the mp4 directive, a specially crafted MP4 file requested with a start or end argument can c... _(matched by description)_

## Observability

### Grafana
- [CVE-2026-88965](https://nvd.nist.gov/vuln/detail/CVE-2026-88965) **7.4 High** - Grafana's signup completion endpoint did not verify that the caller controlled the email address supplied in the request. On an instance where user signup is enabled, an unauthenticated attacker could... _(matched by project advisory)_
- [CVE-2026-111006](https://nvd.nist.gov/vuln/detail/CVE-2026-111006) **5.9 Medium** - Grafana OSS and Grafana Enterprise include the full download URL of each plugin configured for installation at startup (through [plugins] preinstall, preinstall_sync or the GF_INSTALL_PLUGINS environm... _(matched by project advisory)_
- [CVE-2026-89048](https://nvd.nist.gov/vuln/detail/CVE-2026-89048) **5.0 Medium** - A user with Viewer permissions can use a path traversal in the Jaeger data source plugin to send arbitrary GET requests to the configured Jaeger backend, with the data source's credentials attached, a... _(matched by project advisory)_

## Apps and runtimes

### Node.js
- [CVE-2026-143941](https://nvd.nist.gov/vuln/detail/CVE-2026-143941) **7.5 High** - A use-after-free in Node.js HTTP/2 file responses lets a remote, unauthenticated client crash a server that uses stream.respondWithFD(). FileHandle::ReadStart() hands the in-flight read to the libuv t... _(matched by project advisory)_
- [CVE-2026-143942](https://nvd.nist.gov/vuln/detail/CVE-2026-143942) **7.5 High** - A client certificate validation flaw in Node.js TLS lets a client keep socket.authorized set to true after switching to an untrusted certificate. onServerSocketSecure() in lib/internal/tls/wrap.js run... _(matched by project advisory)_
- [CVE-2026-143948](https://nvd.nist.gov/vuln/detail/CVE-2026-143948) **7.5 High** - A denial of service in Node.js crypto lets a remote attacker block the event loop by supplying a PEM public key that carries Proc-Type: 4,ENCRYPTED and DEK-Info headers. When parsing PUBLIC KEY, RSA P... _(matched by project advisory)_
- [CVE-2026-143943](https://nvd.nist.gov/vuln/detail/CVE-2026-143943) **7.4 High** - An incomplete fix for CVE-2026-106072 in Node.js TLS hostname verification lets a certificate that only carries a DNS name authenticate an IPv6 endpoint. tls.checkServerIdentity() classifies a host as... _(matched by project advisory)_
- [CVE-2026-143937](https://nvd.nist.gov/vuln/detail/CVE-2026-143937) **6.8 Medium** - A TLS session resumption flaw in Node.js lets a client authenticated with one TLS-PSK identity resume its session on a different server socket that would reject that identity. The hardening for CVE-20... _(matched by project advisory)_
- [CVE-2026-143938](https://nvd.nist.gov/vuln/detail/CVE-2026-143938) **6.8 Medium** - An incomplete fix for CVE-2026-123867 in Node.js TLS lets a client authorized for the default hostname complete mutual TLS to a protected hostname that is configured to trust no client CA. The documen... _(matched by project advisory)_
- [CVE-2026-143940](https://nvd.nist.gov/vuln/detail/CVE-2026-143940) **6.8 Medium** - A client certificate revocation bypass in Node.js TLS lets a client present a revoked certificate to a hostname whose SNI context is meant to reject it. When a server registers an SNI context without ... _(matched by project advisory)_
- [CVE-2026-143947](https://nvd.nist.gov/vuln/detail/CVE-2026-143947) **6.8 Medium** - A client certificate authorization bypass in Node.js TLS lets a client authenticated for one SNI hostname resume its session on another hostname served by the same server that does not trust its certi... _(matched by project advisory)_
- [CVE-2026-144276](https://nvd.nist.gov/vuln/detail/CVE-2026-144276) **6.8 Medium** - An incomplete fix for CVE-2026-58040 in Node.js HTTPS lets a server certificate that fails a per-request checkServerIdentity callback be accepted when the request is made through http.request() with a... _(matched by project advisory)_
- [CVE-2026-143946](https://nvd.nist.gov/vuln/detail/CVE-2026-143946) **6.3 Medium** - A time-of-check to time-of-use race in the Node.js Permission Model lets code read and write files outside the paths granted by --allow-fs-read and --allow-fs-write. The one-round-trip fast paths of f... _(matched by project advisory)_
- [CVE-2026-144277](https://nvd.nist.gov/vuln/detail/CVE-2026-144277) **6.3 Medium** - An incomplete fix for CVE-2026-48934 in Node.js TLS lets a client skip hostname verification by resuming a session that was obtained from a connection whose server identity check failed. When a client... _(matched by project advisory)_
- [CVE-2026-144275](https://nvd.nist.gov/vuln/detail/CVE-2026-144275) **6.2 Medium** - An incomplete fix for CVE-2026-123871 in Node.js proxy support lets proxy credentials reach error messages when the proxy URL cannot be parsed. The fallback in redactProxyUrl() only removed credential... _(matched by project advisory)_
- [CVE-2026-143884](https://nvd.nist.gov/vuln/detail/CVE-2026-143884) **5.9 Medium** - An incomplete fix for CVE-2026-123865 in Node.js HTTP/2 session handling lets a remote peer keep sessions and their sockets open indefinitely, leading to resource exhaustion. After a GOAWAY has been s... _(matched by project advisory)_
- [CVE-2026-143936](https://nvd.nist.gov/vuln/detail/CVE-2026-143936) **5.9 Medium** - An incomplete fix for CVE-2026-123868 in Node.js HTTP/2 session memory accounting lets a remote peer make a single session retain far more inbound data than maxSessionMemory allows. Http2Session::OnSt... _(matched by project advisory)_
- [CVE-2026-144283](https://nvd.nist.gov/vuln/detail/CVE-2026-144283) **5.9 Medium** - An authorization bypass in Node.js HTTPS and HTTP/2 servers lets a client that the application refuses during the TLS handshake still have its requests processed. The server's own 'secureConnection' l... _(matched by project advisory)_
- [CVE-2026-143949](https://nvd.nist.gov/vuln/detail/CVE-2026-143949) **4.8 Medium** - An authorization bypass in Node.js net lets clients from blocked addresses reach a TCP server whose blockList stops being enforced after the server is transferred to a Worker. A net.Server created wit... _(matched by project advisory)_
- [CVE-2026-123873](https://nvd.nist.gov/vuln/detail/CVE-2026-123873) **3.3 Low** - A Permission Model bypass in Node.js lets code write a heap snapshot outside the directories granted by --allow-fs-write. v8.setHeapSnapshotNearHeapLimit() registers a callback that writes a .heapsnap... _(matched by project advisory)_

_Watched: K3s, Kubernetes, containerd, runc, CoreDNS, Helm, Cilium / Hubble, Traefik, cert-manager, nginx, Tailscale, Argo CD, Argo Workflows, Sealed Secrets, VictoriaMetrics / Logs / Traces, Grafana, Prometheus / Alertmanager / exporters, OpenTelemetry, Falco, Tetragon, Trivy, Ollama, llama.cpp, Node.js, SQLite, PostgreSQL, Python (CPython), Dashy, Mealie, Koillection, chess.js / chessground, Ubuntu, OpenSSH, sudo, systemd, restic. Linux kernel CVEs are not listed._
