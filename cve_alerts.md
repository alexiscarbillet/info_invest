# Daily CVE Alerts - 2026-09-22

Found **13** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
No new CVEs detected.

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-86059](https://nvd.nist.gov/vuln/detail/CVE-2026-86059) - Dokploy is a free, self-hostable Platform as a Service (PaaS). Prior to 0.29.13, Dokploy organization members without Git provider access can retrieve plaintext...
- [CVE-2026-56682](https://nvd.nist.gov/vuln/detail/CVE-2026-56682) - 9Router has a Login Brute-Force Lockout Bypass via Spoofable X-9r-Real-Ip Header
- [CVE-2026-56681](https://nvd.nist.gov/vuln/detail/CVE-2026-56681) - 9Router has an Authentication Bypass in Public LLM API via Spoofable X-9r-Real-Ip Header
- [CVE-2026-61612](https://nvd.nist.gov/vuln/detail/CVE-2026-61612) - @aborruso/ckan-mcp-server has SSRF via DNS-name → internal IP — incomplete fix of CVE-2026-53509
- [CVE-2026-58272](https://nvd.nist.gov/vuln/detail/CVE-2026-58272) - Sync-in Server has Username/Login Enumeration via Timing Side-Channel on POST /api/auth/login (incomplete fix of the prior timing-attack advisory)
- [CVE-2026-58270](https://nvd.nist.gov/vuln/detail/CVE-2026-58270) - Sync-in Server has a ReDoS via Unsanitized Regex in Sync Diff `pathFilters`
- [CVE-2026-58269](https://nvd.nist.gov/vuln/detail/CVE-2026-58269) - Sync-in Server has a complete 2FA Bypass via `POST /api/auth/token`
- [CVE-2026-58271](https://nvd.nist.gov/vuln/detail/CVE-2026-58271) - @sync-in/server vulnerable to TOTP Brute-Force via `POST /api/app/sync/register`
- [CVE-2026-61647](https://nvd.nist.gov/vuln/detail/CVE-2026-61647) - @roomi-fields/notebooklm-mcp has a path traversal in vault.batch tool that allows arbitrary file write outside intended vault directory
- [CVE-2026-61628](https://nvd.nist.gov/vuln/detail/CVE-2026-61628) - nginx ignition has Unauthenticated Admin Account Creation via Onboarding Race Condition
- [CVE-2026-61629](https://nvd.nist.gov/vuln/detail/CVE-2026-61629) - nginx ignition has  ParseAcceptLanguage `_` separator bypass that enables ~75x CPU amplification via Accept-Language header in i18nMiddleware
- [CVE-2026-61630](https://nvd.nist.gov/vuln/detail/CVE-2026-61630) - nginx ignition has TOTP Reuse During Validity Window
- [GHSA-jhjp-4c2q-xmx4](https://github.com/advisories/GHSA-jhjp-4c2q-xmx4) - k8saudit shipped rules do not detect privileged/sensitive settings on init or ephemeral containers
