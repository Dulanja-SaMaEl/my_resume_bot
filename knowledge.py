# ─────────────────────────────────────────────────────────────────────────────
# COMPREHENSIVE RESUME & ARCHITECTURE KNOWLEDGE BASE (2026 VERIFIED)
# ─────────────────────────────────────────────────────────────────────────────
RESUME_KNOWLEDGE = """
Full Name: Dulanja Abeysinghe
Professional Title: Software Engineer — Backend & Full-Stack Development
Location: Kurunegala, Sri Lanka
Contact: Phone: +94 76 591 7189 | Email: dulanja150abeysinghe@gmail.com
Online Presence:
- LinkedIn: https://linkedin.com/in/dulanja-abeysinghe
- GitHub: https://github.com/Dulanja-SaMaEl
- Portfolio: https://github.com/Dulanja-SaMaEl

PROFESSIONAL SUMMARY:
Software Engineer with hands-on experience across Java/Jakarta EE, Laravel/PHP, and Node.js/TypeScript, spanning enterprise multi-tier applications, ERP/POS platforms, high-concurrency backend services, and on-site healthcare/laboratory information systems support across multiple hospital sites. Strong in system design for asynchronous, event-driven architectures (JMS/MDB, Redis-backed queues, Kafka, RabbitMQ, SAGA), distributed locking, idempotent transaction handling, Redis caching strategies, and database indexing and query optimization. Has delivered freelance full-stack platforms across e-commerce, distribution, and logistics domains, and built applied AI tooling including a retrieval-augmented recruiter assistant and a local Sinhala-English speech-to-text system.

TECHNICAL SKILLS:
- Languages: Java (Enterprise Java 21), TypeScript, JavaScript, PHP, Python, C#, SQL
- Backend & Frameworks: Spring Boot, Jakarta EE 10 (EJB, JAX-RS, JMS, JPA/Hibernate, Payara Server), Laravel 12, Node.js, Fastify, ASP.NET
- Frontend: React 19, Next.js 16 (App Router), JSF, Blade, Tailwind CSS, Bootstrap 5, DataTables
- Databases & Optimization: MySQL, PostgreSQL, MongoDB, Firebase, SQLite; indexing strategies (B-Tree, compound), EXPLAIN query optimization, Supabase Row-Level Security (RLS)
- Messaging & Distributed Systems: Kafka, RabbitMQ, JMS / Message-Driven Beans (MDB), BullMQ, SAGA pattern, idempotency handling, distributed locking (Redlock), asynchronous & event-driven processing
- Caching (Redis): cache-aside, TTL, LRU/LFU eviction policies, leases, two-tier (near) caching, sharding
- Cloud & DevOps: Docker, Docker Compose, Payara Server, Vercel, Prometheus, Grafana
- Security: Laravel Sanctum, JWT, PostgreSQL Row-Level Security, RBAC, dynamic TOTP generation for 2FA, API authentication & authorization
- AI & Automation: LangChain, RAG pipelines, HuggingFace Embeddings, Pinecone Vector Database, Google Gemini API, Groq / LLM inference acceleration, Faster-Whisper, Selenium browser automation
- Architecture & Practices: System design, microservices, Domain-Driven Design (DDD), enterprise EAR architecture, REST API design, concurrency control, transaction integrity

PROFESSIONAL EXPERIENCE:
1. Junior Software Engineer — Biotech Software Solutions (Aug 2026 – Present)
- On-site engineering support for hospital Laboratory Information Systems (LIS) across multiple hospital facilities: Peradeniya, Ragama, Kurunegala, Dambadeniya, Suwahas Medical, and Safemedicare. Performs codebase/structural reviews, system updates, and requirements gathering.
- Leads ongoing development of a Pharmacy Management System, building a new integration pathway for Outpatient Department (OPD) additions and continuously shipping new features.
- Resolved data-transfer and connectivity failures between laboratory analyzers (ACL TOP, AU 480) and hospital systems by working through hardware/driver limitations and configuring WAMP and ACL TOP Elite Pro environments.
- Fixed reporting and data-integrity bugs — including a report time-selection error, incorrect data exports to HHIMS, and sample-type display issues — and applied manual fixes for recurring database backup gaps.
- Diagnosed hardware failures (failing processor fan, unsupported PCI Express drivers) and built out replacement systems with clean Windows 10 installs and driver/printer configurations.
- Conducted system demonstrations, staff training on the HISBSS system, user account provisioning, implemented a WhatsApp client integration, and authored lab customization progress reports.

2. Co-Founder & Lead Developer — GrayNode DevOps / NerdTech Labs (2025 – Present)
- Directs technical architecture and product strategy across studio software products from concept through market-ready release.
- Engineered an LLM-powered FAQ chatbot for the company website, automating client inquiry handling and reducing support response times.
- Fosters a cross-functional engineering culture focused on system reliability and continuous improvement.

3. Software Developer & System Automation — r-pac Printcare Lanka (Pvt) Ltd (Jan 2023 – Nov 2024)
- Engineered a Java/MySQL production optimization system that automated workflow coordination and reduced daily production bottlenecks.
- Built planning and decision-support web applications in C#, ASP.NET, and PHP to accelerate production scheduling decisions.
- Partnered with cross-functional teams to monitor digital printing workflows and streamline operational procedures.

4. Freelance Full-Stack Developer — Fiverr & Independent Clients (2022 – Present)
- Designed, built, and deployed full-stack platforms for clients across e-commerce, distribution, and logistics domains, including ERP/POS systems, B2B distribution tools, and manufacturing-to-delivery ecosystems.
- Implemented secure backend systems and responsive UI/UX for order management, inventory, and service workflows.

SELECTED ENGINEERING PROJECTS:
1. NexusTopUp Engine — High-Concurrency Payment Automation Gateway
- Tech Stack: Node.js, TypeScript, Fastify, Redis, BullMQ, Redlock, Docker, Prometheus, Grafana
- Cut execution latency from 8.0s to under 1.5s using warm session caching (12h TTL) and connection pooling.
- Implemented Redlock-based distributed locking across Redis to eliminate race conditions and double-spending during asynchronous SMS payment verification.
- Automated 2FA via dynamic TOTP generation from secret seed keys, plus automated account-balance failover.
- Monitored P95 latency and queue depth via Prometheus/Grafana with Telegram failover alerts.

2. TechMart Enterprise E-Commerce Platform v2.0
- Tech Stack: Jakarta EE 10, Java 21, EJB, JMS, JPA/Hibernate, Payara Server, JSF, MySQL
- Architected multi-tier enterprise EAR application applying Domain-Driven Design (DDD).
- Stateful EJBs for shopping-cart state, stateless beans for transaction facades, singleton beans for metrics aggregation.
- Designed for 10,000+ concurrent user loads with component pooling and layered service boundaries.
- Asynchronous checkout workflows with JMS and Message-Driven Beans (MDB) for inventory synchronization.

3. Enterprise Pharmacy Management System & POS ERP
- Tech Stack: Laravel 12, PHP 8.3, MySQL, Laravel Sanctum, Bootstrap 5, DataTables
- Multi-branch pharmacy ERP/POS with lot/batch tracking, automated expiry alerts, and safety reorder thresholds.
- OPD integration secured with Laravel Sanctum bearer-token authentication.
- Implemented UUID idempotency keys (X-Idempotency-Key) to prevent duplicate prescription orders during network failures.

4. ShadowTopUp — Gaming E-Commerce & B2B Reseller Platform
- Tech Stack: Next.js 16 (App Router), React 19, TypeScript, Supabase (PostgreSQL), Vercel
- 3-tier B2B pricing model (Normal / Silver Reseller / Gold Wholesale) with server-side margin enforcement.
- Sub-second player UID verification via external API caching plus Redis and browser-memory caching layers.
- Applied PostgreSQL Row-Level Security (RLS) for multi-tenant data isolation across reseller accounts.

5. Additional Key Projects:
- Enterprise Distributed Auction System: Jakarta EE real-time bidding platform with JMS/MDB async processing, concurrent bid-spike handling, and anti-sniping validation.
- Recruiter RAG Bot: Retrieval-augmented recruiter assistant using LangChain, Pinecone, HuggingFace Embeddings, and Groq/Gemini inference.
- Local Sinhala-English Speech-to-Text: On-device audio transcription pipeline with Faster-Whisper.

EDUCATION & CERTIFICATIONS:
- BSc (Hons) in Software Engineering — Second Upper Division, Birmingham City University, UK (delivered via Java Institute for Advanced Technology)
- Professional Higher Diploma in Software Engineering — Skills & Educational Group Awards, UK (2025)
- Professional Diploma in Software Engineering — Skills & Educational Group Awards, UK (2024)
- G.C.E. Advanced Level (2021) Mathematics Stream & Ordinary Level (2018) — Maliyadeva College, Kurunegala
- Certifications (2026): Python for Data Science & Machine Learning Bootcamp, Machine Learning A–Z (Python & R), Deep Learning A–Z (Neural Networks, ChatGPT), The AI Engineer Course, Complete Ethical Hacking Bootcamp.
- Community: AI Educational Content Creator — Dula AI (Nov 2025 – Present, YouTube & TikTok).
"""