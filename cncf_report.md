# CNCF Project: Backstage
**Generated:** 2026-07-22

PROJECT_NAME: Backstage

---

### **Overview: The Central Nervous System of Platform Engineering**

As we move further into 2026, the industry has shifted its focus from "infrastructure-as-code" to "developer-experience-as-a-service." At the heart of this transformation is **Backstage**, a CNCF Graduated project originally created by Spotify. 

Backstage is an open platform for building developer portals. It unifies your software catalog, documentation, and deployment tooling into a single "glass pane." Instead of developers hunting through Jenkins jobs, AWS consoles, and Confluence pages, Backstage provides a standardized interface for everything a developer needs to build, monitor, and maintain their services.

### **Core Architecture**

Backstage is built on a modular, plugin-based architecture, which is why it has become the de facto standard for Internal Developer Platforms (IDPs).

1.  **Backstage Software Catalog:** A centralized system that keeps track of ownership and metadata for all software (services, websites, libraries, data pipelines). It uses YAML descriptors (`catalog-info.yaml`) stored alongside the code to maintain a "source of truth."
2.  **Software Templates (The Scaffolder):** This allows platform engineers to define "Golden Paths." A developer can click a button, fill in a form, and the Scaffolder will create a new repository, set up CI/CD pipelines, and register the service in the catalog automatically.
3.  **TechDocs:** A "docs-like-code" solution where documentation lives in Markdown files in the repo but is rendered centrally in the portal.
4.  **Backstage Search:** A powerful discovery engine powered by Lunr, Elasticsearch, or OpenSearch that indexes the catalog, plugins, and TechDocs.
5.  **The New Backend System:** Since early 2025, Backstage has transitioned to a new "declarative" backend system that uses dependency injection to manage plugin lifecycle and configuration, significantly reducing the amount of boilerplate code required to maintain a portal.

---

### **The Last 6 Months: Key Updates (Jan 2026 – July 2026)**

The first half of 2026 has been a turning point for Backstage, focusing on "The Autonomous Portal" and performance at scale.

#### **1. Release of Backstage 2.0: The Declarative Revolution (March 2026)**
The most significant milestone was the official release of Backstage 2.0. This update finalized the migration to the **New Backend System**.
*   **What changed:** Previously, adding a plugin required manual code changes in the backend files (`packages/backend/src/index.ts`). With 2.0, plugins are now fully declarative. You can add, configure, and swap modules via the `app-config.yaml` file without touching the underlying TypeScript code.
*   **Impact:** This has reduced the maintenance overhead for Platform Teams by roughly 40%, making upgrades seamless.

#### **2. Native AI Integration: The "Backstage AI Assistant" (May 2026)**
In May, the CNCF community merged the core `plugin-ai-assistant`. This isn't just a chatbot; it's a deep integration into the Catalog and TechDocs.
*   **Technical Detail:** It uses RAG (Retrieval-Augmented Generation) to index your organization's specific TechDocs and Catalog metadata.
*   **Capability:** Developers can now ask, *"Who owns the authentication service and why is the staging build failing?"* The assistant identifies the owner from the Catalog and pulls recent logs from the integrated CI/CD plugin to provide an answer.

#### **3. Scaffolder Support for WebAssembly (Wasm) Actions (June 2026)**
The Scaffolder received a major technical upgrade. Previously, custom "actions" (like calling a specific internal API during bootstrapping) had to be written in Node.js and compiled into the Backstage backend.
*   **Update:** The Scaffolder now supports executing **Wasm-based actions**. 
*   **Benefit:** Platform engineers can write bootstrapping logic in Go, Rust, or Python, compile it to Wasm, and run it securely within the Backstage runtime without needing to rebuild the entire portal image.

#### **4. Multi-Entity Dynamic Graphs (June 2026)**
The Catalog's relationship engine was overhauled. As organizations reached 10,000+ entities, the standard relationship graph became unreadable.
*   **The Change:** Introduced a new **Graph Query Language (GQL)** specifically for the Backstage Catalog. This allows for complex filtering of dependencies (e.g., "Show me all services using Java 11 that are owned by Team Alpha and have an active PagerDuty incident").

#### **5. "Portal-as-a-Library" Graduation (July 2026)**
Backstage has officially separated its "Core" from its "Plugins." This allows organizations to use Backstage as a headless library. If a company wants to build a completely custom React frontend but leverage the Backstage Catalog and Scaffolder logic, they can now do so without the heavy overhead of the default Backstage UI scaffolding.

---

### **Why It Matters Today (2026-07-22)**

We are currently seeing the "Great Consolidation" in cloud-native tech. Companies are no longer satisfied with just having Kubernetes; they need to manage the complexity of thousands of microservices. 

By integrating **OpenTelemetry** for observability, **Argo CD** for deployments, and **Kyverno** for policy (all projects we've covered in recent months) into a single Backstage interface, organizations are finally achieving the "Golden Path" to production. Backstage 2.0’s focus on declarative configuration and AI-assisted discovery makes it the indispensable layer sitting on top of the CNCF stack.