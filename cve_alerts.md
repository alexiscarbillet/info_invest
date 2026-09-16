# Daily CVE Alerts - 2026-09-16

Found **32** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
- [CVE-2026-86465](https://nvd.nist.gov/vuln/detail/CVE-2026-86465) - Apache Airflow Akeyless provider: the Akeyless secrets backend's team-scope guard can be bypassed with a user-controlled key. In a multi-team deployment, a Dag ...
- [CVE-2026-86466](https://nvd.nist.gov/vuln/detail/CVE-2026-86466) - Apache Airflow FAB provider: the Authentik OAuth path in the FAB auth manager does not validate the issuer or audience claims of the id_token it accepts. An att...

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-58502](https://nvd.nist.gov/vuln/detail/CVE-2026-58502) - githubtoplanguages generates a user's top GitHub languages as an SVG. The .github/workflows/discord-issue.yml workflow runs when an issue is opened or closed an...
- [CVE-2026-92381](https://nvd.nist.gov/vuln/detail/CVE-2026-92381) - A weakness has been identified in PbootCMS up to 3.2.22. This affects the function decode_string of the file apps/admin/controller/content/ContentController.php...
- [CVE-2026-68904](https://nvd.nist.gov/vuln/detail/CVE-2026-68904) - node-opcua: TCP Socket Leak (FIN-WAIT-2) via keepalive reconnection cycle - Resource Exhaustion
- [CVE-2026-61593](https://nvd.nist.gov/vuln/detail/CVE-2026-61593) - djust has Cross-Site Request Forgery on the Server-Sent-Events transport: a cross-origin page can drive a victim-authenticated SSE session
- [CVE-2025-59953](https://nvd.nist.gov/vuln/detail/CVE-2025-59953) - LMdeploy has Remote Code Execution by Pickle Deserialization via zmq_rpc.call_and_response() in InterLM/lmdeploy
- [CVE-2026-61595](https://nvd.nist.gov/vuln/detail/CVE-2026-61595) - djust: Multi-tenant isolation fails open on the WebSocket/SSE path, disclosing other tenants' data
- [CVE-2026-61598](https://nvd.nist.gov/vuln/detail/CVE-2026-61598) - djust: Client mass-assignment of arbitrary view attributes via the default dj-model update_model handler
- [CVE-2026-81192](https://nvd.nist.gov/vuln/detail/CVE-2026-81192) - OpenTelemetry.Resources.Host vulnerable to arbitrary code execution via local PATH hijacking on macOS
- [CVE-2026-61590](https://nvd.nist.gov/vuln/detail/CVE-2026-61590) - djust's observability endpoints are network-exposed: the localhost gate is an opt-in middleware the docs omit, and the views enforce only DEBUG
- [CVE-2026-61560](https://nvd.nist.gov/vuln/detail/CVE-2026-61560) - @zereight/mcp-gitlab: Unauthenticated arbitrary file read via `upload_markdown` enables PAT exfiltration and full account takeover
- [CVE-2026-61559](https://nvd.nist.gov/vuln/detail/CVE-2026-61559) - @zereight/mcp-gitlab Vulnerable to Server-Side Request Forgery
- [CVE-2026-61568](https://nvd.nist.gov/vuln/detail/CVE-2026-61568) - @zereight/mcp-gitlab: DNS rebinding reaches local Streamable HTTP MCP transport
- [GHSA-5648-rgj9-v224](https://github.com/advisories/GHSA-5648-rgj9-v224) - @zereight/mcp-gitlab has multiple safety-control bypasses: execute_graphql read-only + allow-list bypass, unauthenticated transports, session-exhaustion DoS
- [CVE-2026-61554](https://nvd.nist.gov/vuln/detail/CVE-2026-61554) - emp3r0r has an unauthenticated HTTP Polling DoS
- [CVE-2026-88975](https://nvd.nist.gov/vuln/detail/CVE-2026-88975) - Http4s: Ember HTTP/2 buffers a frame's declared payload before checking SETTINGS_MAX_FRAME_SIZE
- [CVE-2026-61544](https://nvd.nist.gov/vuln/detail/CVE-2026-61544) - libp2p-quic: Remote panic via certificate expiry race during QUIC handshake
- [CVE-2026-69201](https://nvd.nist.gov/vuln/detail/CVE-2026-69201) - Http4s: ResourceService and Webjar Service path escape via percent-encoded separators
- [CVE-2026-69218](https://nvd.nist.gov/vuln/detail/CVE-2026-69218) - Http4s Ember HTTP/2: unbounded continuation frame accumulation
- [CVE-2026-69216](https://nvd.nist.gov/vuln/detail/CVE-2026-69216) - Http4s: Ember chunk parser lenience (TE.TE request smuggling)
- [CVE-2026-69215](https://nvd.nist.gov/vuln/detail/CVE-2026-69215) - Http4s: CookieJar middleware matches by substring, leaking cookies cross-origin
- [CVE-2026-69214](https://nvd.nist.gov/vuln/detail/CVE-2026-69214) - Http4s: CookieJar middleware accepts arbitrary Set-Cookie domain
- [CVE-2026-69213](https://nvd.nist.gov/vuln/detail/CVE-2026-69213) - Http4s Ember HTTP/2 has an unbounded outbound frame queue
- [CVE-2026-69208](https://nvd.nist.gov/vuln/detail/CVE-2026-69208) - Http4s: DigestAuth nonce map grows unbounded
- [CVE-2026-69206](https://nvd.nist.gov/vuln/detail/CVE-2026-69206) - Http4s: DigestAuth allows replay of captured requests
- [CVE-2026-69205](https://nvd.nist.gov/vuln/detail/CVE-2026-69205) - Http4s Ember Transfer-Encoding value parsing (TE.CL / TE.0 request smuggling)
- [CVE-2026-69204](https://nvd.nist.gov/vuln/detail/CVE-2026-69204) - Http4s Ember accepts Transfer-Encoding combined with Content-Length (CL.TE request smuggling)
- [CVE-2026-69203](https://nvd.nist.gov/vuln/detail/CVE-2026-69203) - Http4s Ember HTTP/2 does not enforce SETTINGS_MAX_CONCURRENT_STREAMS
- [CVE-2026-69202](https://nvd.nist.gov/vuln/detail/CVE-2026-69202) - Http4s Ember HTTP/2: unbounded inbound body buffering
- [GHSA-rf68-8gjr-36q7](https://github.com/advisories/GHSA-rf68-8gjr-36q7) - Nezha: OAuth2 redirect_uri Host header injection regression when dashboard_host is empty
- [CVE-2026-32599](https://nvd.nist.gov/vuln/detail/CVE-2026-32599) - Netmaker has a boolean‑based SQL Injection
