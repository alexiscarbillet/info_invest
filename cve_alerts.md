# Daily CVE Alerts - 2026-09-25

Found **32** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
- [CVE-2026-97636](https://nvd.nist.gov/vuln/detail/CVE-2026-97636) - Apache Airflow HashiCorp provider: the HashiCorp Vault secrets backend's team-scope guard can be bypassed with a user-controlled key. In a multi-team deployment...

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-97731](https://nvd.nist.gov/vuln/detail/CVE-2026-97731) - MinIO through 7aac2a2 does not verify that every x-amz-* header present on a request also appears in the client-supplied X-Amz-SignedHeaders list. extractSigned...
- [CVE-2026-92161](https://nvd.nist.gov/vuln/detail/CVE-2026-92161) - FriendsOfFlarum OAuth: Unauthenticated account takeover via unverified email trust in Discord OAuth provider
- [CVE-2026-57440](https://nvd.nist.gov/vuln/detail/CVE-2026-57440) - Mediawiki EmbedVideo Extension has stored XSS via malformed src url with $wgEmbedVideoRequireConsent disabled
- [CVE-2026-61823](https://nvd.nist.gov/vuln/detail/CVE-2026-61823) - code16 Sharp vulnerable to stored XSS via iframe srcdoc Attribute
- [CVE-2026-61825](https://nvd.nist.gov/vuln/detail/CVE-2026-61825) - code16/sharp has a stored XSS via data-html-content Sanitizer Bypass
- [CVE-2026-57232](https://nvd.nist.gov/vuln/detail/CVE-2026-57232) - Contao: Server-Side Request Forgery (SSRF) via Unvalidated RSS Feed URL in Feed Reader Module
- [CVE-2026-57179](https://nvd.nist.gov/vuln/detail/CVE-2026-57179) - social-auth-core has a Session Fixation issue
- [CVE-2026-57178](https://nvd.nist.gov/vuln/detail/CVE-2026-57178) - social-auth-core: VK App backend accepts unsigned callback data when auth_key is missing
- [CVE-2026-57177](https://nvd.nist.gov/vuln/detail/CVE-2026-57177) - social-auth-core has Login CSRF via Missing State Parameter in LoginRadius Backend
- [CVE-2026-57176](https://nvd.nist.gov/vuln/detail/CVE-2026-57176) - social-auth-core Vulnerable to Account Takeover via Identity Binding Flaw in Vend Backend
- [CVE-2026-57175](https://nvd.nist.gov/vuln/detail/CVE-2026-57175) - social-auth-core has an Improper Authentication issue
- [CVE-2026-55736](https://nvd.nist.gov/vuln/detail/CVE-2026-55736) - Ash: Private action arguments can be set by user input via string-keyed params and atomic changesets
- [CVE-2026-57171](https://nvd.nist.gov/vuln/detail/CVE-2026-57171) - Trestle is vulnerable to arbitrary file write via path traversal in author generate commands (Incomplete fix of CVE-2026-46345)
- [CVE-2026-57170](https://nvd.nist.gov/vuln/detail/CVE-2026-57170) - Trestle SSTI in Jinja2 include tags allows arbitrary code execution (Incomplete fix of CVE-2026-46439)
- [CVE-2026-59723](https://nvd.nist.gov/vuln/detail/CVE-2026-59723) - Cline: Cross-Origin WebSocket Hijacking in Cline Hub Dashboard (`/browser` endpoint)
- [CVE-2026-61815](https://nvd.nist.gov/vuln/detail/CVE-2026-61815) - zbateson/mail-mime-parser has CRLF header injection via attachment filename
- [CVE-2026-61816](https://nvd.nist.gov/vuln/detail/CVE-2026-61816) - zbateson/mail-mime-parser has uncontrolled resource consumption (CPU/memory DoS) parsing untrusted MIME
- [CVE-2026-59980](https://nvd.nist.gov/vuln/detail/CVE-2026-59980) - hpack: Unbounded variable integer decoding can cause run-away computation on malformed input
- [CVE-2026-61782](https://nvd.nist.gov/vuln/detail/CVE-2026-61782) - @rsdoctor/rspack-plugin has Unauthenticated HTTP API that Exposes Project Source Code and Build Metadata
- [CVE-2026-57231](https://nvd.nist.gov/vuln/detail/CVE-2026-57231) - Podman: Malformed Image can trick podman run into leaking host environment variables into the container
- [CVE-2026-56742](https://nvd.nist.gov/vuln/detail/CVE-2026-56742) - Cilium: Namespaced HTTPRoutes can redirect traffic to other namespaces
- [CVE-2026-61788](https://nvd.nist.gov/vuln/detail/CVE-2026-61788) - @bytebase/dbhub's read-only mode does not prevent database writes
- [CVE-2026-61742](https://nvd.nist.gov/vuln/detail/CVE-2026-61742) - DBHub HTTP transport DNS rebinding allows unauthenticated browser-origin SQL execution
- [CVE-2026-61741](https://nvd.nist.gov/vuln/detail/CVE-2026-61741) - http4s-scala-xml has an XML External Entity (XXE) processing issue
- [CVE-2026-61784](https://nvd.nist.gov/vuln/detail/CVE-2026-61784) - xhtml-purifier has HTML attribute-injection (sanitizer bypass) that leads to XSS
- [CVE-2026-56744](https://nvd.nist.gov/vuln/detail/CVE-2026-56744) - `@bsv/wallet-toolbox` / `-client` / `-mobile` don't verify storage-supplied recipient output scripts against caller-requested outputs in createAction
- [CVE-2026-56738](https://nvd.nist.gov/vuln/detail/CVE-2026-56738) - phpMyFAQ has SQL Injection in `StopWords::add()` — Unescaped Stop Word Insertion
- [CVE-2026-56737](https://nvd.nist.gov/vuln/detail/CVE-2026-56737) - phpMyFAQ's two-factor authentication login bypasses the password factor
- [CVE-2026-56736](https://nvd.nist.gov/vuln/detail/CVE-2026-56736) - phpMyFAQ has Stored XSS in Admin FAQ Editor via HTML Entity Bypass in Frontend FAQ Submission
- [GHSA-g28h-2cmm-rj9x](https://github.com/advisories/GHSA-g28h-2cmm-rj9x) - langchain-nvidia-ai-endpoints has local file disclosure through VLM image inputs
- [CVE-2026-57439](https://nvd.nist.gov/vuln/detail/CVE-2026-57439) - CyberChef: Prototype pollution in Series Chart operation
