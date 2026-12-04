<!--
  Profile README for github.com/adityatawde9699
  Static art: assets/header-*.svg, assets/projects/*.svg, assets/toolkit-*.svg
  Live stats: assets/generated/*.svg, rebuilt daily by .github/workflows/profile-stats.yml
  Images use absolute raw URLs because <picture> sources are not rewritten like relative <img> paths.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/header-dark.svg">
  <img alt="Aditya S. Tawde — AI Systems Builder. B.Tech AI &amp; Data Science, MGM University." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/header-light.svg" width="100%">
</picture>

<br>

**I build systems, not demos.** I'm an undergraduate engineer working on AI that has to survive real constraints: agents with durable memory and a permission model, local-first apps that keep data on the device, and inference small enough to run on a 4 GB laptop.

[LinkedIn](https://www.linkedin.com/in/aditya-s-tawde) &nbsp;/&nbsp; [Email](mailto:adityatawde9699@gmail.com) &nbsp;/&nbsp; [Portfolio](https://adityastawde.vercel.app/)

<br>

## About

Third-year B.Tech student in AI & Data Science (Fintech minor) at MGM University. I build complete systems rather than models in notebooks: agent runtimes with orchestration, tools and memory; backends that enforce their own rules; desktop apps that work offline.

Building on a 4 GB laptop shaped how I work. Models load on demand and unload afterwards, the deterministic path stays fast, and the LLM is the expensive fallback, not the default. These projects are where I learn by shipping, measuring, and writing down what doesn't work yet.

<br>

## Selected work

<a href="https://github.com/adityatawde9699/Amadeus-AI"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/amadeus-ai-dark.svg"><img width="49%" alt="Amadeus AI: headless agent runtime with LangGraph orchestration, a fail-closed tool policy engine and local-first LLMs." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/amadeus-ai-light.svg"></picture></a>
<a href="https://github.com/adityatawde9699/Ledger"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/ledger-dark.svg"><img width="49%" alt="Ledger: personal finance where rules run first and AI is optional, disclosed, and can be switched off." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/ledger-light.svg"></picture></a>
<a href="https://github.com/adityatawde9699/Cognate"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/cognate-dark.svg"><img width="49%" alt="Cognate: deterministic day planner in Rust. Local-first, offline, with optional end-to-end encrypted sync." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/cognate-light.svg"></picture></a>
<a href="https://github.com/adityatawde9699/Amadeus-chat"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/amadeus-chat-dark.svg"><img width="49%" alt="Amadeus-chat: one-shot CLI assistant for 4 GB laptops. The local model loads only when needed, then unloads." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/amadeus-chat-light.svg"></picture></a>
<a href="https://github.com/adityatawde9699/Sonara"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/sonara-dark.svg"><img width="98.6%" alt="Sonara: local document-to-speech reader. Reads PDFs, EPUBs and Word files aloud with local voices and read-along highlighting. Desktop app, v2.2.2." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/projects/sonara-light.svg"></picture></a>

<sub>Engineering notes. Each repo separates what's implemented from what's in progress, and these follow it.</sub>

<details>
<summary><b>Amadeus AI</b>: problem, approach, status</summary>

<br>

**Problem:** Most agent stacks are cloud-bound ReAct loops that lose state between runs and let the model call tools with no security layer.<br>
**Approach:** An explicit LangGraph execution graph (pausable, auditable, resumable from checkpoints) inside a Clean Architecture core, with every tool call routed through a policy engine.

- LLM fallback chain: local GGUF via `llama.cpp` → Groq → Gemini, plus `LOCAL_ONLY_MODE` to disable every cloud provider
- Around 70 built-in tools, each gated by risk level and permission profile. Fails closed, with human-in-the-loop confirmation for risky actions
- Hot-pluggable tools (`plugins/`), PostgreSQL-backed episodic memory, hybrid BM25 + dense retrieval over local files
- One service behind FastAPI, Telegram and CLI transports

**Status:** Core runtime, policy engine, memory and transports are implemented and covered by CI. Currently working through an internal audit: per-user isolation, auth and prompt-injection hardening.

</details>

<details>
<summary><b>Ledger</b>: problem, approach, status</summary>

<br>

**Problem:** Finance apps are either manual spreadsheets or black boxes that send every transaction to a model.<br>
**Approach:** Rules-first categorization with an LLM fallback through a multi-provider router, plus an opt-out that keeps everything on the deterministic path.

- Transactions, accounts, budgets, goals, recurring-payment detection, CSV/PDF statement import
- Receipt extraction through a vision model, portfolio tracking across stocks, mutual funds, FDs and gold
- India-specific: category-based GST estimation, Tally XML export, append-only audit log
- Installable PWA with offline support and a ⌘K command palette

**Status:** Implemented, with a backend test suite in CI. Bill-negotiation suggestions and proactive insights are LLM-generated advice, not automated actions.

</details>

<details>
<summary><b>Cognate</b>: problem, approach, status</summary>

<br>

**Problem:** Planning apps either make you drag every block by hand or keep your schedule on someone else's server.<br>
**Approach:** A deterministic scheduler (Rust on desktop, TypeScript in the browser) places tasks around deadlines, priority, duration and busy time. Data stays in SQLite or IndexedDB.

- Auto-plan from tasks plus imported calendar busy time, with six views (Plan, Board, List, Table, Calendar, Timeline)
- Atomic task mutations with operation history, plus verified SQLite backups
- Optional end-to-end encrypted sync through a relay that stores only ciphertext
- Bring-your-own model for AI suggestions, including fully local Ollama

**Status:** Release candidates for Windows, macOS and Linux (unsigned). Sync, team sharing and live calendar OAuth exist but are still under production validation, tracked in a public roadmap.

</details>

<details>
<summary><b>Amadeus-chat</b>: problem, approach, status</summary>

<br>

**Problem:** On a 4 GB laptop, a local model pinned in memory takes a large share of RAM before you've done any work, and most assistant tasks don't need it.<br>
**Approach:** Deterministic-first. Each `amadeus` command starts, does one job, and exits. A local GGUF model loads only for commit messages and research summaries, then is released.

- Daily dashboard, tasks, Markdown knowledge base with BM25L search, git assistant, web research, system maintenance
- No daemon, no database server. LLM features fall back to deterministic output when no model is installed
- Benchmarked on a 3.7 GB-RAM Linux machine (methodology in the repo)

**Status:** Alpha, with a test suite and a conservative public roadmap.

</details>

<details>
<summary><b>Sonara</b>: problem, approach, status</summary>

<br>

**Problem:** Text-to-speech readers either upload your documents to a cloud voice or read them as one flat stream, mangling abbreviations, numbers and scanned pages.<br>
**Approach:** A Tauri 2 desktop shell (Rust owns windows, workers, library and desktop integration) around a React interface, driving a Python speech pipeline with local Piper or Kokoro voices. A narration planner keeps the source text and offsets intact while building a separate spoken-text layer.

- Opens PDF (with OCR for scanned pages), EPUB, Word, Markdown and text. Listening starts after the first passage while the rest is prepared
- Read-along highlighting of the passage and word, on the text or on the original PDF page, with saved positions and a library
- Deterministic English narration rules for titles, units, currency, years and Roman numerals, with a side-by-side preview before synthesis
- Optional assistant that answers questions about the open document with cited passages, through embedded llama.cpp, a managed `llama-server`, Ollama, or a remote provider you configure
- Locked-down boundary: the UI has no filesystem access, and audio is served over loopback with a per-launch token

**Status:** v2.2.2. Installers for Linux and Apple Silicon macOS ship with checksums, SBOMs and provenance attestations; a Windows build exists but is not yet published. Used and verified on Ubuntu only. CPU benchmarks are in the repo; listening quality has not been rated by listeners yet.

</details>

<br>

## Hackathons & experiments

| Project | What it is | Context |
|:--|:--|:--|
| [InterView AI](https://github.com/adityatawde9699/System-32-Inter-View-AI) | Voice-first interview coach: Gemini generates questions from a résumé and job description, `faster-whisper` transcribes locally, and on-device signal processing scores pace, volume and filler words | Tech Spark Google Hackathon 2026 |
| [Amadeus-dreamflow](https://github.com/adityatawde9699/Amadeus-dreamflow) | App built and shipped during the buildathon | Dreamflow Buildathon 2025 |
| [Arth-Neeti](https://github.com/adityatawde9699/arth-neeti-game) | Turn-based financial-literacy game: 12 simulated months, 36+ scenarios, a stock market, a 300–900 credit score, Gemini-powered advice. Django + React, team of three | Innovate4FinLit (NCFE × Hack2skill) |
| [SwarmGuard](https://github.com/adityatawde9699/SwarmGuard) | Deterministic research MVP for multi-agent safety: a provenance graph over delegated tasks detects refusal laundering and blind decomposition, then an observe/enforce policy gate blocks prohibited actions | Research |
| [LunaMatch](https://github.com/adityatawde9699/LunaMatch) | Registration of Chandrayaan-2 OHRC, TMC-2 and IIRS imagery: learned and classical matchers propose correspondences, RANSAC verifies them, sub-pixel optimisation refines them | Smart India Hackathon 2026 (SIH26166) |
| [Nirman](https://github.com/adityatawde9699/Nirman) | Industrial approval and compliance orchestrator, as a working demo with no government connections. FastAPI + Next.js | Smart India Hackathon 2026 (SIH26130) |
| [FlowSync AI](https://github.com/adityatawde9699/FlowSyncAI) | Traffic simulator that tests whether incident-aware, decentralised signal control beats fixed-time, actuated and Max Pressure controllers on paired seeds. SUMO + FastAPI | Seva First Innovation Challenge 2026 |
| [NeuroX](https://github.com/adityatawde9699/NeuroX) | Voice-first cognitive support prototype for older adults with dementia in North East India: offline-first Android app, caregiver dashboard, FastAPI backend. Supportive only, not diagnostic | Prototype |
| [ClimaX](https://github.com/adityatawde9699/ClimaX) | Environmental monitoring dashboard: sensor data, citizen reports with evidence uploads, risk-driven incidents and intervention tracking. FastAPI + PostGIS + Next.js | Prototype |
| [Indus](https://github.com/adityatawde9699/indus/tree/master/Industrial-Equipment-Failure-Prediction) | Predictive maintenance on the AI4I 2020 dataset: cost-sensitive models for a 1:28 class imbalance, a tuned decision threshold instead of 0.5, leakage-safe physics features, SHAP explanations and a Streamlit dashboard | Data science course project |
| [Coffee'n me](https://github.com/adityatawde9699/Coffee-n-me) | Long-form blogging platform: GitHub/Google sign-in, TipTap editor with Cloudinary uploads, static and ISR reader pages with tag-based cache invalidation, server-side HTML sanitisation. Next.js 15 + Prisma + Postgres. [Live site](https://coffeenme.vercel.app/) | Personal build |
| [QueueBite](https://github.com/adityatawde9699/QueueBite) | Canteen pre-ordering with digital tokens, live order status over WebSockets and a staff Kanban dashboard. Django Channels + React | Academic project |

<br>

## Toolkit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/toolkit-dark.svg">
  <img width="100%" alt="Toolkit. Used in projects: Python, TypeScript, JavaScript, SQL; Transformers, scikit-learn, RAG, LLM integration; llama.cpp, LangGraph, Ollama, BM25 and vector retrieval; FastAPI, SQLAlchemy, PostgreSQL, SQLite, Redis, Django; React, Vite, Tauri 2, PWA; Linux, Git, Docker, GitHub Actions, pytest. Also worked with: Rust (via Tauri), C++, PyTorch, TensorFlow, OpenCV, Qdrant, Flask." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/toolkit-light.svg">
</picture>

<br><br>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/generated/activity-dark.svg">
  <img width="100%" alt="GitHub activity over the last 12 months: contributions, commits, pull requests, repositories, stars and a contribution calendar." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/generated/activity-light.svg">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/generated/languages-dark.svg">
  <img width="100%" alt="Most-used languages across public repositories, by code size." src="https://raw.githubusercontent.com/adityatawde9699/adityatawde9699/main/assets/generated/languages-light.svg">
</picture>

<br>

## Currently exploring

Advanced PyTorch &nbsp;·&nbsp; agentic architectures &nbsp;·&nbsp; efficient LLM inference &nbsp;·&nbsp; model optimization &nbsp;·&nbsp; MLOps &nbsp;·&nbsp; distributed systems

<br>

---

*Build it. Measure it. Make it run on the machine you actually have.*
