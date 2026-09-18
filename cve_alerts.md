# Daily CVE Alerts - 2026-09-18

Found **45** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
- [CVE-2026-68791](https://nvd.nist.gov/vuln/detail/CVE-2026-68791) - Incorrect authorization in Azure Machine Learning allows an unauthorized attacker to disclose information over a network.
- [CVE-2026-69399](https://nvd.nist.gov/vuln/detail/CVE-2026-69399) - Azure Arc Elevation of Privilege Vulnerability
- [CVE-2026-70009](https://nvd.nist.gov/vuln/detail/CVE-2026-70009) - Improper limitation of a pathname to a restricted directory ('path traversal') in Azure Arc allows an unauthorized attacker to elevate privileges over a network...
- [CVE-2026-70200](https://nvd.nist.gov/vuln/detail/CVE-2026-70200) - Improper limitation of a pathname to a restricted directory ('path traversal') in Azure Logic Apps allows an unauthorized attacker to elevate privileges over a ...
- [CVE-2026-83944](https://nvd.nist.gov/vuln/detail/CVE-2026-83944) - Improper access control in Azure Logic Apps allows an unauthorized attacker to elevate privileges over a network.
- [CVE-2026-85889](https://nvd.nist.gov/vuln/detail/CVE-2026-85889) - Missing authentication for critical function in Azure AI Foundry allows an unauthorized attacker to elevate privileges over a network.
- [CVE-2026-85917](https://nvd.nist.gov/vuln/detail/CVE-2026-85917) - Server-side request forgery (ssrf) in Azure AI Foundry allows an unauthorized attacker to elevate privileges over a network.
- [CVE-2026-87701](https://nvd.nist.gov/vuln/detail/CVE-2026-87701) - Improper neutralization of special elements in output used by a downstream component ('injection') in Azure Cosmos DB allows an authorized attacker to elevate p...
- [CVE-2026-62874](https://nvd.nist.gov/vuln/detail/CVE-2026-62874) - Insufficient verification of data authenticity in Azure Billing allows an unauthorized attacker to elevate privileges over a network.
- [CVE-2026-83946](https://nvd.nist.gov/vuln/detail/CVE-2026-83946) - Improper neutralization of input during web page generation ('cross-site scripting') in Azure Portal allows an unauthorized attacker to perform spoofing over a ...
- [CVE-2026-85878](https://nvd.nist.gov/vuln/detail/CVE-2026-85878) - Improper authorization in Azure Database for PostgreSQL allows an authorized attacker to elevate privileges over a network.

## GCP
- [CVE-2026-89278](https://nvd.nist.gov/vuln/detail/CVE-2026-89278) - The GPTranslate – Multilingual AI Translation Agent for WordPress: Translate Your Site with AI plugin for WordPress is vulnerable to Sensitive Information Expos...
- [CVE-2026-81505](https://nvd.nist.gov/vuln/detail/CVE-2026-81505) - Convoy is a cloud native webhooks gateway. Prior to 26.6.8, Convoy's GET /api/v1/projects/{projectID}/sources/{sourceID} endpoint authorizes access to the proje...

## GitHub
- [CVE-2026-54752](https://nvd.nist.gov/vuln/detail/CVE-2026-54752) - NetBox Device Type Library is a collection of community-sourced device type definitions for import into NetBox. The validation test harness can deserialize pull...
- [CVE-2026-54916](https://nvd.nist.gov/vuln/detail/CVE-2026-54916) - NetBox Device Type Library is a collection of community-sourced device type definitions for import into NetBox. The absence of tests/init.py and the lack of --i...
- [CVE-2026-93559](https://nvd.nist.gov/vuln/detail/CVE-2026-93559) - A vulnerability was identified in Forget-C Jellyfish AI Short Drama Studio 0.1.0-alpha/0.2.0/0.3.0/0.3.1/0.3.2. This affects an unknown function of the file bac...
- [CVE-2026-91127](https://nvd.nist.gov/vuln/detail/CVE-2026-91127) - File Viewer: DOM XSS via unsafe hyperlink schemes in the legacy DOC renderer
- [CVE-2026-77301](https://nvd.nist.gov/vuln/detail/CVE-2026-77301) - adm-zip: Uncontrolled memory allocation via the declared uncompressed size (DoS)
- [CVE-2026-77339](https://nvd.nist.gov/vuln/detail/CVE-2026-77339) - Process Compose: Browser DNS rebinding lets websites control local process-compose MCP tools
- [CVE-2026-84992](https://nvd.nist.gov/vuln/detail/CVE-2026-84992) - md-editor-v3: XSS via fenced-code language rendering bypass
- [CVE-2026-63406](https://nvd.nist.gov/vuln/detail/CVE-2026-63406) - AnyCable: Telemetry Subsystem Contains Hardcoded Authentication Token and Transmits CLI Arguments Including Secrets
- [CVE-2026-63349](https://nvd.nist.gov/vuln/detail/CVE-2026-63349) - AnyIO run_process/open_process ignores extra_groups and can retain parent supplementary groups
- [CVE-2026-63374](https://nvd.nist.gov/vuln/detail/CVE-2026-63374) - AnyIO: TLSStream IDNA 2003 host name encoding enables potential TLS certificate spoofing
- [CVE-2026-64847](https://nvd.nist.gov/vuln/detail/CVE-2026-64847) - AnyIO process-pool workers can block indefinitely on undrained stderr
- [CVE-2026-63405](https://nvd.nist.gov/vuln/detail/CVE-2026-63405) - AnyCable: Pusher REST API Does Not Verify Request Body MD5 Enabling Signed-Request Replay with Arbitrary Body
- [CVE-2026-58197](https://nvd.nist.gov/vuln/detail/CVE-2026-58197) - ToolHive: containerized MCP servers can reach host services via host.docker.internal, enabling lateral movement
- [CVE-2026-61682](https://nvd.nist.gov/vuln/detail/CVE-2026-61682) - kcp front-proxy does not strip inbound X-Remote-* identity headers, allowing any authenticated client to inject groups/warrants and impersonate system:masters in any workspace
- [CVE-2026-61833](https://nvd.nist.gov/vuln/detail/CVE-2026-61833) - zot: Bearer authentication maps DELETE to push scope, allowing unauthorized deletion
- [CVE-2026-61795](https://nvd.nist.gov/vuln/detail/CVE-2026-61795) - Capsule: hostnameRegexHandler.OnUpdate validates stale (old) Tenant regex, allowing invalid AllowedHostnames regex to bypass webhook validation
- [CVE-2026-61672](https://nvd.nist.gov/vuln/detail/CVE-2026-61672) - Capsule: Tenant owner bypasses Capsule's forbidden namespace/service/node label and annotation enforcement
- [CVE-2026-61794](https://nvd.nist.gov/vuln/detail/CVE-2026-61794) - Capsule: Malformed ForbiddenAnnotations.Regex can bypass Tenant validation and trigger namespace admission panic
- [GHSA-39wr-7q6h-cf68](https://github.com/advisories/GHSA-39wr-7q6h-cf68) - LMDeploy has an SSRF bypass
- [CVE-2026-33625](https://nvd.nist.gov/vuln/detail/CVE-2026-33625) - LMDeploy vulnerable to arbitrary code execution via eval() of untrusted quant_dtype in model config loading
- [CVE-2025-66455](https://nvd.nist.gov/vuln/detail/CVE-2025-66455) - LMDeploy has Remote Code Execution by Pickle Deserialization via handle_zmq_recv in lmdeploy/lmdeploy/pytorch/disagg/conn/engine_conn.py
- [GHSA-jr78-w6w5-m8f8](https://github.com/advisories/GHSA-jr78-w6w5-m8f8) - Semantic MediaWiki'a missing authorization in the smwtask API module allows unauthenticated access to admin-only maintenance tasks
- [GHSA-9rcc-pmj8-ffhr](https://github.com/advisories/GHSA-9rcc-pmj8-ffhr) - Semantic MediaWiki's Special:FacetedSearch cstate hidden inputs enable reflected XSS (residual of CVE-2025-10354)
- [CVE-2026-77616](https://nvd.nist.gov/vuln/detail/CVE-2026-77616) - Semantic MediaWiki affected by reflected XSS in `Special:Ask` via a forged cursor pagination token
- [CVE-2026-77610](https://nvd.nist.gov/vuln/detail/CVE-2026-77610) - Semantic MediaWiki has a query debug output XSS (`DebugFormatter`)
- [CVE-2026-77609](https://nvd.nist.gov/vuln/detail/CVE-2026-77609) - Semantic MediaWiki has an open redirect in Special:URIResolver
- [CVE-2026-77607](https://nvd.nist.gov/vuln/detail/CVE-2026-77607) - Semantic MediaWiki affected by Special:Ask table `sep` parameter reflected XSS
- [CVE-2026-77608](https://nvd.nist.gov/vuln/detail/CVE-2026-77608) - Semantic MediaWiki has reflected XSS in `Special:SearchByProperty` (`property` and `value` parameters)
- [CVE-2026-77606](https://nvd.nist.gov/vuln/detail/CVE-2026-77606) - Semantic MediaWiki has reflected XSS in Special:Ask plain table headers
- [CVE-2025-61682](https://nvd.nist.gov/vuln/detail/CVE-2025-61682) - Semantic MediaWiki vulnerable to stored XSS through wikitext via improper use of non-reserved data attributes
- [CVE-2025-53837](https://nvd.nist.gov/vuln/detail/CVE-2025-53837) - org.xwiki.rendering:xwiki-rendering-xml has an Eval Injection issue
- [CVE-2026-77615](https://nvd.nist.gov/vuln/detail/CVE-2026-77615) - Opencast: Stored XSS in Paella player via WebVTT/DFXP caption cue text
