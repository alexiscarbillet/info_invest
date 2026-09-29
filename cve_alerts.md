# Daily CVE Alerts - 2026-09-29

Found **30** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
No new CVEs detected.

## GCP
No new CVEs detected.

## GitHub
- [GHSA-rcw4-f5rp-g42v](https://github.com/advisories/GHSA-rcw4-f5rp-g42v) - adm-zip: Decompression-bomb protection (fix for CVE-2026-39244) can be bypassed by declaring uncompressed size as 0
- [CVE-2026-102282](https://nvd.nist.gov/vuln/detail/CVE-2026-102282) - adm-zip extraction preserves SUID/SGID bits from untrusted ZIPs -> local privilege escalation
- [CVE-2026-102279](https://nvd.nist.gov/vuln/detail/CVE-2026-102279) - Laravel: XSS in Debug Page Information
- [GHSA-8vvx-rff5-p5rq](https://github.com/advisories/GHSA-8vvx-rff5-p5rq) - Nodemailer: Nested structured recipient arrays bypass the parser depth limit and cause stack exhaustion DoS
- [CVE-2026-102274](https://nvd.nist.gov/vuln/detail/CVE-2026-102274) - PyJWT: Malformed RSA JWK aborts parsing of an entire JWK Set
- [CVE-2026-18149](https://nvd.nist.gov/vuln/detail/CVE-2026-18149) - undici vulnerable to Denial of Service via orphaned RetryHandler response body
- [CVE-2026-18540](https://nvd.nist.gov/vuln/detail/CVE-2026-18540) - undici vulnerable to downstream response splitting via retry interceptor
- [CVE-2026-19534](https://nvd.nist.gov/vuln/detail/CVE-2026-19534) - undici vulnerable to Denial of Service via unrequested WebSocket subprotocol
- [CVE-2026-84890](https://nvd.nist.gov/vuln/detail/CVE-2026-84890) - undici vulnerable to Denial of Service via unbounded decompression of compressed responses
- [CVE-2026-84933](https://nvd.nist.gov/vuln/detail/CVE-2026-84933) - undici vulnerable to cross-user cookie disclosure via Set-Cookie caching in shared caches
- [CVE-2026-84947](https://nvd.nist.gov/vuln/detail/CVE-2026-84947) - undici vulnerable to response truncation via oversized chunked responses in the dump interceptor
- [CVE-2026-84961](https://nvd.nist.gov/vuln/detail/CVE-2026-84961) - undici vulnerable to TLS certificate validation bypass via dropped connect options in BalancedPool
- [CVE-2026-85008](https://nvd.nist.gov/vuln/detail/CVE-2026-85008) - undici vulnerable to caching and replay of unsafe HTTP method responses
- [CVE-2026-85152](https://nvd.nist.gov/vuln/detail/CVE-2026-85152) - undici vulnerable to cross-origin cache poisoning via missing origin isolation in interceptors
- [CVE-2026-85014](https://nvd.nist.gov/vuln/detail/CVE-2026-85014) - undici vulnerable to Denial of Service via WebSocketStream unclean close
- [CVE-2026-102601](https://nvd.nist.gov/vuln/detail/CVE-2026-102601) - Flysystem: WhitespacePathNormalizer's control-character (CorruptedPathDetected) check is bypassed by malformed UTF-8 in the path, affecting every adapter
- [GHSA-6h2x-m376-mqjq](https://github.com/advisories/GHSA-6h2x-m376-mqjq) - joi: Quadratic regular-expression backtracking in `Joi.string().isoDate()`
- [CVE-2026-102672](https://nvd.nist.gov/vuln/detail/CVE-2026-102672) - Electron: Local race condition in Squirrel.Mac update installation on macOS
- [CVE-2026-102673](https://nvd.nist.gov/vuln/detail/CVE-2026-102673) - Electron drops inherited HTML sandbox restrictions for popups opened through OpenURLFromTab
- [CVE-2026-102674](https://nvd.nist.gov/vuln/detail/CVE-2026-102674) - Electron: Windows opened from a sandboxed top-level document do not inherit its sandbox restrictions
- [CVE-2026-102675](https://nvd.nist.gov/vuln/detail/CVE-2026-102675) - Electron: File and HTTP protocol handlers allow cross-origin reads without corsEnabled
- [CVE-2026-102676](https://nvd.nist.gov/vuln/detail/CVE-2026-102676) - Electron: <webview> can enable Node.js integration in Web Workers despite embedder restrictions
- [CVE-2026-102677](https://nvd.nist.gov/vuln/detail/CVE-2026-102677) - Electron: Sandboxed preload code cache can be poisoned by a compromised renderer
- [CVE-2026-81872](https://nvd.nist.gov/vuln/detail/CVE-2026-81872) - OpenTelemetry-Go: BatchProcessor can busy-spin when export buffer is full
- [CVE-2026-81869](https://nvd.nist.gov/vuln/detail/CVE-2026-81869) - OpenTelemetry-Go: UTF-8 replacement rune bypasses attribute length truncation
- [GHSA-253c-mchw-3w2r](https://github.com/advisories/GHSA-253c-mchw-3w2r) - markdown-it linkify: true has two quadratic paths, so a few hundred KB of markdown blocks the event loop for tens of seconds
- [GHSA-r3ph-w7gj-g6xm](https://github.com/advisories/GHSA-r3ph-w7gj-g6xm) - js-yaml: maxTotalMergeKeys does not limit CPU use for empty merge sources
- [CVE-2026-65954](https://nvd.nist.gov/vuln/detail/CVE-2026-65954) - PHPCSUtils: Remote code execution via eval() in AbstractArrayDeclarationSniff::getActualArrayKey()
- [CVE-2026-49265](https://nvd.nist.gov/vuln/detail/CVE-2026-49265) - Oauthlib: Timing Attack Vulnerability in PKCE code_verifier Comparison (CWE-208)
- [CVE-2026-49264](https://nvd.nist.gov/vuln/detail/CVE-2026-49264) - Oauthlib : Unsafe JSONP callback injection in RevocationEndpoint allows arbitrary JavaScript response generation
