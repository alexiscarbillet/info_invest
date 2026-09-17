# Daily CVE Alerts - 2026-09-17

Found **33** new CVE(s) across Azure, GCP, and GitHub since the previous check.

## Azure
No new CVEs detected.

## GCP
No new CVEs detected.

## GitHub
- [CVE-2026-92773](https://nvd.nist.gov/vuln/detail/CVE-2026-92773) - Trigger.dev before 4.6.0 fails to verify that an authenticated user controls a GitHub App installation before binding it to their organization. Attackers can cl...
- [CVE-2026-92802](https://nvd.nist.gov/vuln/detail/CVE-2026-92802) - kan through 0.6.0 fails to properly validate board creation permissions in the GitHub project import endpoint, allowing guests to create boards despite lacking ...
- [CVE-2026-85469](https://nvd.nist.gov/vuln/detail/CVE-2026-85469) - A flaw was found in quay-builder-qemu. A remote attacker could exploit this by compromising the upstream `Noelware/docker-manifest-action` used in the release w...
- [CVE-2026-86039](https://nvd.nist.gov/vuln/detail/CVE-2026-86039) - libp2p: PeerStore accepts attacker-signed PeerRecords for a victim peer ID and stores certified attacker addresses
- [CVE-2026-75523](https://nvd.nist.gov/vuln/detail/CVE-2026-75523) - Steeltoe.Management.Endpoint: HttpExchanges URI masking leaks query-string secrets
- [CVE-2026-75831](https://nvd.nist.gov/vuln/detail/CVE-2026-75831) - Grav: Stored XSS via Markdown audio/video media <source> URL
- [CVE-2026-86038](https://nvd.nist.gov/vuln/detail/CVE-2026-86038) - libp2p: Gossipsub StrictSign accepts attacker-signed messages as a victim RSA peer ID
- [CVE-2026-72832](https://nvd.nist.gov/vuln/detail/CVE-2026-72832) - Grav: Stored XSS via quoted-attribute bypass in detectXss
- [CVE-2026-85717](https://nvd.nist.gov/vuln/detail/CVE-2026-85717) - AsyncHttpClient re-sends client-wide realm credentials to a cross-origin redirect target
- [CVE-2026-85720](https://nvd.nist.gov/vuln/detail/CVE-2026-85720) - AsyncHttpClient sends origin credentials to the proxy on the plaintext CONNECT request
- [CVE-2026-85721](https://nvd.nist.gov/vuln/detail/CVE-2026-85721) - AsyncHttpClient's unbounded HTTP/1.1 response decompression enables a decompression-bomb denial of service
- [CVE-2026-85716](https://nvd.nist.gov/vuln/detail/CVE-2026-85716) - AsyncHttpClient doesn't verify SCRAM and Digest mutual-authentication responses
- [CVE-2026-85756](https://nvd.nist.gov/vuln/detail/CVE-2026-85756) - SSH.NET: ScpClient allows server-side RCE via default SCP path handling
- [CVE-2026-73245](https://nvd.nist.gov/vuln/detail/CVE-2026-73245) - Kestra: Unauthenticated management/actuator endpoints exposed on port 8081 (/env, /loggers) bypass API basic-auth
- [CVE-2026-69147](https://nvd.nist.gov/vuln/detail/CVE-2026-69147) - vLLM: Request-selected PyNvVideoCodec GPU decode bypasses static VRAM reservation
- [CVE-2026-69089](https://nvd.nist.gov/vuln/detail/CVE-2026-69089) - Grav: Path Traversal in ImageMedium::watermark() — arbitrary file disclosure via publicly-cached images
- [CVE-2026-69088](https://nvd.nist.gov/vuln/detail/CVE-2026-69088) - Grav: Incomplete callable validation in blueprint dynamic fields allows arbitrary static method invocation and file disclosure
- [CVE-2026-85732](https://nvd.nist.gov/vuln/detail/CVE-2026-85732) - oras-go: Blind SSRF via unvalidated Link header URL in pagination allows internal network probing
- [CVE-2026-85731](https://nvd.nist.gov/vuln/detail/CVE-2026-85731) - oras-go: Arbitrary file write outside file.Store root via symlink-chain bypass in tar extraction (pushDir)
- [CVE-2026-73247](https://nvd.nist.gov/vuln/detail/CVE-2026-73247) - Kestra: SSRF via Pebble http() function allows unauthenticated access to internal services & cloud metadata
- [CVE-2026-65608](https://nvd.nist.gov/vuln/detail/CVE-2026-65608) - Grav: FlexDirectory::dynamicDataField() executes arbitrary callables from blueprint data with no validation
- [CVE-2026-86043](https://nvd.nist.gov/vuln/detail/CVE-2026-86043) - Skipper has OPA body-authz bypass: truncated_body mitigation fails open on chunked/HTTP-2 (incomplete fix GHSA-8qqm-fp2q-v734)
- [CVE-2026-77412](https://nvd.nist.gov/vuln/detail/CVE-2026-77412) - RabbitMQ amqp091-go: Denial of Service via Malicious Field Length in AMQP Client
- [CVE-2026-77411](https://nvd.nist.gov/vuln/detail/CVE-2026-77411) - RabbitMQ amqp091-go: Protocol Desynchronization and Frame Injection via Integer Overflow in readLongstr
- [CVE-2026-77410](https://nvd.nist.gov/vuln/detail/CVE-2026-77410) - RabbitMQ amqp091-go: Resource Exhaustion (OOM) via Unbounded Body Buffer Allocation
- [CVE-2026-77408](https://nvd.nist.gov/vuln/detail/CVE-2026-77408) - RabbitMQ amqp091-go: Silent Data Truncation and State Corruption via Shortstr Integer Overflow
- [CVE-2026-77407](https://nvd.nist.gov/vuln/detail/CVE-2026-77407) - RabbitMQ amqp091-go: Plaintext Credential Exposure via Exported PLAIN Authentication Struct Fields
- [CVE-2026-77406](https://nvd.nist.gov/vuln/detail/CVE-2026-77406) - RabbitMQ amqp091-go: Consumer Message Flooding via Signed-to-Unsigned Integer Casting in Qos Configuration
- [CVE-2026-77405](https://nvd.nist.gov/vuln/detail/CVE-2026-77405) - RabbitMQ amqp091-go: Missing Explicit TLS Minimum Version Configuration In URI Parser
- [CVE-2026-77404](https://nvd.nist.gov/vuln/detail/CVE-2026-77404) - RabbitMQ amqp091-go: Connection Configuration Overwrite via Unsanitized TLS Path Parameter Injection
- [CVE-2026-77403](https://nvd.nist.gov/vuln/detail/CVE-2026-77403) - RabbitMQ amqp091-go: Denial of Service via Sub-Spec Frame Size Negotiation
- [CVE-2026-86071](https://nvd.nist.gov/vuln/detail/CVE-2026-86071) - Junrar: LocalFolderExtractor mkdir escape allows directory creation outside extraction root
- [CVE-2026-77401](https://nvd.nist.gov/vuln/detail/CVE-2026-77401) - Zope AccessControl vulnerable to information disclosure through Python string `format` and `format_map` functions
