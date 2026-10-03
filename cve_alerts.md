# Daily CVE Alerts - 2026-10-03

Found **30** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
No new CVEs detected.

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-73802](https://nvd.nist.gov/vuln/detail/CVE-2026-73802) - gitea-runner: workflow container.options passes host namespaces and capability flags to job container when privileged mode is disabled
- [CVE-2026-104861](https://nvd.nist.gov/vuln/detail/CVE-2026-104861) - probe-image-size: Quadratic-time Denial of Service in the SVG Parser
- [GHSA-x8gv-g2g3-65fj](https://github.com/advisories/GHSA-x8gv-g2g3-65fj) - SiYuan Agent Tools SSRF via DNS-Rebinding TOCTOU (Bypass of CheckHostSSRF)
- [GHSA-p23f-cm6q-2qp8](https://github.com/advisories/GHSA-p23f-cm6q-2qp8) - SiYuan MCP asset.upload Reads Arbitrary Absolute File Paths (Workspace Boundary Bypass)
- [CVE-2026-19481](https://nvd.nist.gov/vuln/detail/CVE-2026-19481) - @fastify/busboy vulnerable to Denial of Service via prototype-named multipart part header
- [CVE-2026-19484](https://nvd.nist.gov/vuln/detail/CVE-2026-19484) - @fastify/busboy vulnerable to Denial of Service via oversized multipart boundary
- [GHSA-mwm8-39rw-8826](https://github.com/advisories/GHSA-mwm8-39rw-8826) - sqlite3-ruby: Use-After-Free in SQLite Aggregate Arguments in Heap-Allocated Argument Array
- [GHSA-cjcg-cxmh-9wcr](https://github.com/advisories/GHSA-cjcg-cxmh-9wcr) - Praxis affected by HTTP/2 Bomb
- [CVE-2026-71416](https://nvd.nist.gov/vuln/detail/CVE-2026-71416) - Headroom vulnerable to Cross-Site WebSocket Hijacking (CSWSH)
- [CVE-2026-74904](https://nvd.nist.gov/vuln/detail/CVE-2026-74904) - SiYuan: 17 block metadata/content endpoints in kernel/api/block.go have zero publish-access filtering, reachable by anonymous publish-mode readers
- [CVE-2026-10032](https://nvd.nist.gov/vuln/detail/CVE-2026-10032) - @a2ui/web_core: `openUrl` permits `javascript:` URI execution via agent-supplied button actions
- [CVE-2026-74802](https://nvd.nist.gov/vuln/detail/CVE-2026-74802) - SiYuan: Cross-Site WebSocket Hijacking on the admin-only network proxy endpoint (`/ws/network/proxy`) via explicit `CheckOrigin: true` bypass
- [CVE-2026-104855](https://nvd.nist.gov/vuln/detail/CVE-2026-104855) - Wasmtime: Preemption and traps during bulk operations enable breaking internal VM state
- [GHSA-fj2x-mqqp-3v2w](https://github.com/advisories/GHSA-fj2x-mqqp-3v2w) - Trigger.dev: Trigger CLI debug deployment logs expose resolved environment secret values
- [CVE-2026-18140](https://nvd.nist.gov/vuln/detail/CVE-2026-18140) - aws-smithy-json: Uncontrolled recursion in the aws-smithy-json unknown-key skip path allows unauthenticated remote denial of service in smithy-rs generated servers
- [GHSA-v2f8-6655-7grj](https://github.com/advisories/GHSA-v2f8-6655-7grj) - Vibe-Trading FastAPI endpoints permit unauthenticated access, file upload, and an RCE chain
- [GHSA-5rmq-chc7-m22f](https://github.com/advisories/GHSA-5rmq-chc7-m22f) - Vibe-Trading file-read tools expose arbitrary server-readable files
- [GHSA-jqmf-mx4f-hfr6](https://github.com/advisories/GHSA-jqmf-mx4f-hfr6) - Vibe-Trading LLM-callable tools permit command execution, code injection, and SSRF
- [GHSA-4672-hwv6-gq62](https://github.com/advisories/GHSA-4672-hwv6-gq62) - Trigger.dev: Cross-environment deployment cancel
- [GHSA-9q4r-4842-93vw](https://github.com/advisories/GHSA-9q4r-4842-93vw) - Trigger.dev: Cross-tenant SQL injection in the TSQL query compiler (POST /api/v1/query) via unsanitized window-function name
- [GHSA-59h8-w5q6-mfmp](https://github.com/advisories/GHSA-59h8-w5q6-mfmp) - Trigger.dev: Unauthenticated Realtime Stream Data Injection via Run FriendlyId
- [GHSA-pqxw-g93w-hj9x](https://github.com/advisories/GHSA-pqxw-g93w-hj9x) - Trigger.dev Self-Hosted Deployment: Default Secrets allow Unauthenticated Infrastructure Compromise
- [CVE-2026-96780](https://nvd.nist.gov/vuln/detail/CVE-2026-96780) - figlet is vulnerable to denial of service via unbounded loop when whitespaceBreak is used with a small width
- [GHSA-gg6r-gp4c-89hp](https://github.com/advisories/GHSA-gg6r-gp4c-89hp) - Trigger.dev: V1 coordinator default-secret unauth Socket.IO
- [CVE-2026-77387](https://nvd.nist.gov/vuln/detail/CVE-2026-77387) - geopy: Regular Expression Denial of Service (ReDoS) in geopy.Point
- [GHSA-5wf9-h793-w73c](https://github.com/advisories/GHSA-5wf9-h793-w73c) - Xray-core: Pinning a CA certificate via pinnedPeerCertSha256 can lead to the success of MITM attacks
- [GHSA-q567-cr4x-96w4](https://github.com/advisories/GHSA-q567-cr4x-96w4) - Trigger.dev: Blind SSRF via alert-channel webhook
- [GHSA-pp95-gc86-jq6q](https://github.com/advisories/GHSA-pp95-gc86-jq6q) - Trigger.dev: Missing Authentication in Run Replay Action Allows Cross-Organization Task Execution (IDOR)
- [GHSA-xxv7-2vv3-h682](https://github.com/advisories/GHSA-xxv7-2vv3-h682) - Trigger.dev: Server-side request forgery via unvalidated webhook alert-channel URL
- [GHSA-qxpp-qjg8-x4jv](https://github.com/advisories/GHSA-qxpp-qjg8-x4jv) - Trigger.dev: Run replay injects a task run into an attacker-chosen environment (cross-tenant write)
