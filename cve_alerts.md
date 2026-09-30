# Daily CVE Alerts - 2026-09-30

Found **34** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
- [CVE-2026-93853](https://nvd.nist.gov/vuln/detail/CVE-2026-93853) - Unverified ownership in Barman snapshot backup deletion allows a principal who can write the backup catalog to cause Barman to delete unrelated cloud snapshots....

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-102906](https://nvd.nist.gov/vuln/detail/CVE-2026-102906) - A vulnerability was identified in 0xshariq github-mcp-server up to 52e764a7d66eac1726fce02ca7bb5a638571801a. This issue affects the function child_process.exec ...
- [CVE-2026-102510](https://nvd.nist.gov/vuln/detail/CVE-2026-102510) - Integer Overflow, Improper Validation of Array Index, Uncontrolled Recursion and Memory Allocation with Excessive Size Value in the Go implementation of Apache ...
- [CVE-2026-102511](https://nvd.nist.gov/vuln/detail/CVE-2026-102511) - Improper Verification of Source of a Communication Channel in the ADS discovery of the Go implementation of Apache PLC4X (PLC4Go) allows an attacker able to sen...
- [CVE-2026-101918](https://nvd.nist.gov/vuln/detail/CVE-2026-101918) - PyJWT: Unauthenticated RecursionError DoS in pre-verification payload parse (PyJWKClient.get_signing_key_from_jwt / verify_signature=False)
- [CVE-2026-101896](https://nvd.nist.gov/vuln/detail/CVE-2026-101896) - Angular Server-Side Rendering (SSR): Denial of Service via Numeric URL Matrix Parameters
- [CVE-2026-97711](https://nvd.nist.gov/vuln/detail/CVE-2026-97711) - Serialize JavaScript: Cross-site scripting (XSS) via unescaped </script> in serialized function bodies
- [GHSA-p98j-92pf-mc4p](https://github.com/advisories/GHSA-p98j-92pf-mc4p) - DOMPurify: IN_PLACE: node-removing afterSanitize hook leaves detached subtree event handlers armed, causing DOM XSS
- [CVE-2026-91777](https://nvd.nist.gov/vuln/detail/CVE-2026-91777) - jackson-databind quadratic forward-reference completion
- [CVE-2026-91776](https://nvd.nist.gov/vuln/detail/CVE-2026-91776) - jackson-databind retains every unknown raw type ID
- [GHSA-97jj-33gv-5xf9](https://github.com/advisories/GHSA-97jj-33gv-5xf9) - league/commonmark: DisallowedRawHtml bypassed when a disallowed tag name ends the raw-HTML literal
- [GHSA-3q6v-r5mr-hxv8](https://github.com/advisories/GHSA-3q6v-r5mr-hxv8) - league/commonmark: Quadratic-time denial of service in the GitHub Flavored Markdown Table extension block-start scan
- [CVE-2026-101916](https://nvd.nist.gov/vuln/detail/CVE-2026-101916) - @grpc/grpc-js: In certain configurations, getAuthContext can return unauthorized certificates as though they were authorized
- [CVE-2026-101915](https://nvd.nist.gov/vuln/detail/CVE-2026-101915) - @grpc/grpc-js: The server transmits some error messages thrown by method handlers to the client in status messages
- [CVE-2026-101904](https://nvd.nist.gov/vuln/detail/CVE-2026-101904) - Axios: Header Injection via Inherited headers After Minimal Interceptor
- [CVE-2026-101900](https://nvd.nist.gov/vuln/detail/CVE-2026-101900) - Axios: Fetch Adapter Header Injection via Inherited FormData getHeaders
- [CVE-2026-101905](https://nvd.nist.gov/vuln/detail/CVE-2026-101905) - Axios: Node HTTP adapter prototype-pollution gadget allows request socket hijack via inherited createConnection
- [CVE-2026-101899](https://nvd.nist.gov/vuln/detail/CVE-2026-101899) - Axios: CIDR-form NO_PROXY entries are ignored, causing proxy exclusion bypass for internal IP ranges
- [CVE-2026-101907](https://nvd.nist.gov/vuln/detail/CVE-2026-101907) - Axios: maxRedirects: 0 is not enforced by the fetch adapter, allowing redirect-based SSRF
- [CVE-2026-101908](https://nvd.nist.gov/vuln/detail/CVE-2026-101908) - Axios: Prototype pollution gadget in fetch adapter can alter outbound requests
- [CVE-2026-101902](https://nvd.nist.gov/vuln/detail/CVE-2026-101902) - Axios: Prototype-Pollution Gadget in the Default Instance Allows Inherited Object.prototype.method to Override HTTP Method
- [CVE-2026-101903](https://nvd.nist.gov/vuln/detail/CVE-2026-101903) - Axios: ReDoS in fromDataURI data: URL parser freezes the Node event loop (DoS)
- [CVE-2026-101906](https://nvd.nist.gov/vuln/detail/CVE-2026-101906) - Axios: ReDoS (O(N²)) in shouldBypassProxy host normalization, reachable via untrusted redirect Location
- [CVE-2026-101909](https://nvd.nist.gov/vuln/detail/CVE-2026-101909) - Axios: Prototype Pollution Gadget in axios toFormData Options
- [CVE-2026-101898](https://nvd.nist.gov/vuln/detail/CVE-2026-101898) - Axios: HTTP/2 adapter bypasses configured DNS lookup and proxy controls
- [CVE-2026-101901](https://nvd.nist.gov/vuln/detail/CVE-2026-101901) - Axios: Denial of Service via Unhandled 'error' Event in HTTP/2 ClientHttp2Session Initialization
- [CVE-2026-97688](https://nvd.nist.gov/vuln/detail/CVE-2026-97688) - urllib3: Chunked Deflate streaming can enter an infinite loop
- [GHSA-vcvr-r3jv-pc5j](https://github.com/advisories/GHSA-vcvr-r3jv-pc5j) - Next.js: Remote Code Execution in next/og ImageResponse
- [CVE-2026-97689](https://nvd.nist.gov/vuln/detail/CVE-2026-97689) - urllib3: HTTPResponse.stream()/read_chunked() buffers an unbounded chunk-size line into memory
- [CVE-2026-97687](https://nvd.nist.gov/vuln/detail/CVE-2026-97687) - urllib3: HTTPS proxy TLS configuration may be ignored or overridden
- [GHSA-96h4-vgxj-gvm2](https://github.com/advisories/GHSA-96h4-vgxj-gvm2) - Nest: Unbounded memory growth in the NestJS TCP microservice transport
- [GHSA-9c5c-9qcx-q35q](https://github.com/advisories/GHSA-9c5c-9qcx-q35q) - @nestjs/platform-fastify: Path-scoped middleware bypass via absolute-form request targets
- [GHSA-prgh-xp8r-p3m5](https://github.com/advisories/GHSA-prgh-xp8r-p3m5) - Nodemailer addressparser: O(n^2) on comment-joined addresses enables a remote DoS (reachable via mailparser)
- [CVE-2026-102270](https://nvd.nist.gov/vuln/detail/CVE-2026-102270) - PyJWT: ReDoS vulnerability when calling the `is_pem_format` function.
