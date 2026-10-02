# Daily CVE Alerts - 2026-10-02

Found **33** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
No new CVEs detected.

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-103532](https://nvd.nist.gov/vuln/detail/CVE-2026-103532) - A vulnerability has been found in immich-app Immich up to 2.7.5. This affects the function checkSharedLinkAccess of the file server/src/utils/access.ts of the c...
- [CVE-2026-103497](https://nvd.nist.gov/vuln/detail/CVE-2026-103497) - In JetBrains YouTrack before 2026.2.19422 sSRF was possible via the GitHub VCS integration
- [CVE-2026-94620](https://nvd.nist.gov/vuln/detail/CVE-2026-94620) - Classroom 50 is a free and open-source tool for managing and grading programming assignments via GitHub. Prior to version 1.11.0, `gh teacher download` clones e...
- [GHSA-35mr-4567-66vg](https://github.com/advisories/GHSA-35mr-4567-66vg) - Dulwich: Infinite Loop Denial of Service (DoS) in Packfile Object Resolution
- [GHSA-8w8g-wq8h-fq33](https://github.com/advisories/GHSA-8w8g-wq8h-fq33) - Dulwich: Symlink write-through in checkout(paths=[]) via raw os.open bypasses all symlink protections
- [GHSA-5fqc-mrg8-w798](https://github.com/advisories/GHSA-5fqc-mrg8-w798) - Dulwich: Symlink directory traversal in filter-branch index_filter via cross-commit state persistence
- [GHSA-cm62-gvxx-vmxx](https://github.com/advisories/GHSA-cm62-gvxx-vmxx) - Dulwich: Symlink directory traversal in stash pop allows arbitrary file write via intermediate directory symlinks
- [GHSA-6g2r-675j-hx59](https://github.com/advisories/GHSA-6g2r-675j-hx59) - xxhash-rust: Safe xxh3 custom-secret API accepts too-short secret in release
- [CVE-2026-61586](https://nvd.nist.gov/vuln/detail/CVE-2026-61586) - Copernik XML Factory (stock JDK provider) has Improper restriction of XInclude resource resolution
- [CVE-2026-62314](https://nvd.nist.gov/vuln/detail/CVE-2026-62314) - Anubis: Policy bypass via client controlled X-Original-URI header
- [GHSA-c9xm-49cp-xcr9](https://github.com/advisories/GHSA-c9xm-49cp-xcr9) - rmcp OAuth client fetches server-controlled resource_metadata URLs
- [CVE-2026-73606](https://nvd.nist.gov/vuln/detail/CVE-2026-73606) - SiYuan: The reference filter for getRefIDs checks visibility but not the password tier, disclosing that password-protected documents reference a given block
- [GHSA-9cqf-hhrq-7v45](https://github.com/advisories/GHSA-9cqf-hhrq-7v45) - SiYuan: getAttributeViewSearchTarget returns database row content to anonymous readers with no publish-access check, reopening the class closed one day earlier at the adjacent route
- [CVE-2026-73609](https://nvd.nist.gov/vuln/detail/CVE-2026-73609) - SiYuan: getBookmarkLabels returns every bookmark label in the workspace to anonymous readers, with no publish-access filtering
- [CVE-2026-73605](https://nvd.nist.gov/vuln/detail/CVE-2026-73605) - SiYuan: getUniqueFilename passes an unvalidated client-supplied path to the filesystem, giving anonymous readers an existence oracle over the entire host filesystem
- [CVE-2026-73607](https://nvd.nist.gov/vuln/detail/CVE-2026-73607) - SiYuan: Outline state for any document, including documents forbidden to readers, is returned by /api/storage/getOutlineStorage with no access check
- [CVE-2026-92952](https://nvd.nist.gov/vuln/detail/CVE-2026-92952) - vm2: Incomplete nodejs.* symbol filtering lets sandbox override host WebStream state checks
- [CVE-2026-92948](https://nvd.nist.gov/vuln/detail/CVE-2026-92948) - vm2: NodeVM builtin allowlist bypass via node:test.run() execArgv allows sandbox escape
- [CVE-2026-92950](https://nvd.nist.gov/vuln/detail/CVE-2026-92950) - vm2 CLI provides no sandbox isolation - host-realm require() is reachable from sandboxed scripts
- [CVE-2026-92940](https://nvd.nist.gov/vuln/detail/CVE-2026-92940) - vm2 exposes host HTTPS credentials and TLS traffic through globalAgent
- [CVE-2026-92951](https://nvd.nist.gov/vuln/detail/CVE-2026-92951) - vm2 Custom Module Resolver Can Bypass the External Package Allowlist by Loading a Colliding Host Package
- [CVE-2026-92958](https://nvd.nist.gov/vuln/detail/CVE-2026-92958) - vm2: NodeVM builtin denylist bypass via fs/promises despite -fs, allowing host filesystem writes
- [CVE-2026-92957](https://nvd.nist.gov/vuln/detail/CVE-2026-92957) - vm2: NodeVM node:-prefixed negative builtin deny bypass exposes child_process
- [CVE-2026-92949](https://nvd.nist.gov/vuln/detail/CVE-2026-92949) - vm2: vm.freeze()/vm.readonly() bypass via accessor descriptor
- [CVE-2026-92935](https://nvd.nist.gov/vuln/detail/CVE-2026-92935) - vm2: NodeVM nesting guard accepts array-shaped require and permits host RCE
- [CVE-2026-92937](https://nvd.nist.gov/vuln/detail/CVE-2026-92937) - vm2: GHSA-m283-3h24-438v fix bypass leads to host RCE via call/apply indirection
- [CVE-2026-92938](https://nvd.nist.gov/vuln/detail/CVE-2026-92938) - vm2 allows a sandboxed plugin to execute native code through `node:sqlite`
- [CVE-2026-92939](https://nvd.nist.gov/vuln/detail/CVE-2026-92939) - vm2 crypto builtin loads attacker native code through setEngine
- [CVE-2026-92944](https://nvd.nist.gov/vuln/detail/CVE-2026-92944) - vm2 sandbox escape on Node.js 26 through a stale PromiseThenLookupChain protector
- [CVE-2026-92941](https://nvd.nist.gov/vuln/detail/CVE-2026-92941) - vm2 NodeVM can replace the host process TLS trust store
- [CVE-2026-92945](https://nvd.nist.gov/vuln/detail/CVE-2026-92945) - vm2: External module allowlist uses a raw prefix test, so a prefix-sharing sibling package is treated as allowlisted
- [CVE-2026-102830](https://nvd.nist.gov/vuln/detail/CVE-2026-102830) - JupyterLab: Cross-site scripting (XSS) in JupyterLab via crafted language package (jupyterlab.json)
- [CVE-2026-102904](https://nvd.nist.gov/vuln/detail/CVE-2026-102904) - JupyterLab: Argument injection in JupyterLab extension uninstall exposes server-readable files and internal URLs
