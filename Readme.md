<!--
  Profile README for github.com/adityatawde9699
  Banner assets live in ./assets (light + dark variants, switched by <picture>).
  Activity cards are served from a self-hosted github-readme-stats instance.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img alt="Aditya S. Tawde — AI Systems Builder. B.Tech AI &amp; Data Science, MGM University." src="./assets/header-dark.svg" width="100%">
</picture>

<br>

**I build systems, not demos.** I'm an undergraduate engineer working on AI that has to survive contact with real constraints: agents with durable memory and a permission model, local-first apps that keep data on the device, and inference small enough to run on a 4 GB laptop.

[LinkedIn](https://www.linkedin.com/in/aditya-s-tawde) &nbsp;·&nbsp; [Email](mailto:adityatawde9699@gmail.com) &nbsp;·&nbsp; [Portfolio](https://adityastawde.vercel.app/) &nbsp;·&nbsp; [GitHub](https://github.com/adityatawde9699)

<br>

## About

Third-year B.Tech student in Artificial Intelligence & Data Science (Fintech minor) at MGM University. Most of what I build is a complete system rather than a model in a notebook: an agent runtime with orchestration, tools and memory; a backend that enforces its own rules; a desktop app that works offline.

Building on a 4 GB laptop shaped how I build. Models load on demand and unload afterwards, the deterministic path stays fast, and the LLM is the expensive fallback, not the default. That's why I care about local execution, efficient inference, and architectures where privacy doesn't depend on trusting a server.

I'm still early. These projects are where I learn by shipping, measuring, and documenting what doesn't work yet.

<br>

## Selected work

<sub>Every repository below states what is implemented and what is still in progress. The summaries here follow those READMEs.</sub>

### [Amadeus AI](https://github.com/adityatawde9699/Amadeus-AI)
<sub><code>01</code> &nbsp; LOCAL-FIRST AGENT RUNTIME &nbsp;·&nbsp; FLAGSHIP</sub>

**A headless autonomous agent that plans, calls tools, reflects on failures, and remembers, running on your own machine.**

**Problem:** Most agent stacks are cloud-bound ReAct loops that lose state between runs and let the model call tools with no security layer.<br>
**Approach:** An explicit LangGraph execution graph (pausable, auditable, resumable from checkpoints) inside a Clean Architecture core, with every tool call routed through a policy engine.

- LLM fallback chain: local GGUF via `llama.cpp` → Groq → Gemini, with a `LOCAL_ONLY_MODE` that disables every cloud provider
- Around 70 built-in tools, each gated by risk level and permission profile. Fails closed, with human-in-the-loop confirmation for risky actions
- Hot-pluggable tools (drop a `.py` file into `plugins/`), PostgreSQL-backed episodic memory, hybrid BM25 + dense retrieval over local files
- One service behind three transports: FastAPI, Telegram, CLI

**Status:** Core runtime, policy engine, memory and transports are implemented and covered by CI. Currently working through an internal audit: per-user isolation, auth and prompt-injection hardening.

<sub>`Python` · `LangGraph` · `llama.cpp` · `FastAPI` · `SQLAlchemy` · `PostgreSQL` · `Redis` · `Docker`</sub>

<br>

### [Ledger](https://github.com/adityatawde9699/Leger)
<sub><code>02</code> &nbsp; AI-NATIVE PERSONAL FINANCE</sub>

**A personal finance platform where the deterministic features work without AI, and the AI features say which provider they used.**

**Problem:** Finance apps are either manual spreadsheets or black boxes that send every transaction to a model.<br>
**Approach:** Rules-first categorization with an LLM fallback through a multi-provider router, plus an explicit opt-out that keeps everything on the deterministic path.

- Transactions, accounts, budgets, goals, recurring-payment detection, CSV/PDF statement import
- Receipt extraction through a vision model, portfolio tracking across stocks, mutual funds, FDs and gold
- India-specific: category-based GST estimation and Tally XML export, plus an append-only audit log
- Installable PWA with offline support and a ⌘K command palette

**Status:** The features above are implemented, with a backend test suite in CI. The AI insight features (bill-negotiation suggestions, proactive insights) are LLM-generated advice, not automated actions.

<sub>`React` · `Vite` · `FastAPI` · `SQLAlchemy` · `PostgreSQL` · `Redis` · `Gemini / Groq`</sub>

<br>

### [Cognate](https://github.com/adityatawde9699/Cognate)
<sub><code>03</code> &nbsp; LOCAL-FIRST PLANNER &nbsp;·&nbsp; DESKTOP + PWA</sub>

**A planner that turns your task list into a day of time blocks, deterministically, on your own device.**

**Problem:** Planning apps either make you drag every block by hand or keep your schedule on someone else's server.<br>
**Approach:** A deterministic scheduler (Rust on desktop, TypeScript in the browser) that places tasks around deadlines, priority, duration and busy time, with storage in SQLite or IndexedDB.

- Auto-plan from tasks plus imported calendar busy time, with six views (Plan, Board, List, Table, Calendar, Timeline)
- Atomic task mutations with operation history, plus verified SQLite backups
- Optional end-to-end encrypted sync through a relay that stores only ciphertext
- Bring-your-own model for AI suggestions, including fully local Ollama

**Status:** Release candidates for Windows, macOS and Linux (unsigned builds). Sync, team sharing and live calendar OAuth exist but are still under production validation. The repo tracks every open gap in a public roadmap.

<sub>`Tauri 2` · `Rust` · `React` · `TypeScript` · `SQLite` · `IndexedDB`</sub>

<br>

### [Amadeus-chat](https://github.com/adityatawde9699/Amadeus-chat)
<sub><code>04</code> &nbsp; CLI ASSISTANT FOR LOW-RAM MACHINES</sub>

**A fire-and-forget CLI assistant whose idle footprint is a shell prompt, not a resident model.**

**Problem:** On a 4 GB laptop, a local model pinned in memory takes a large share of RAM before you've done any work, and most assistant tasks don't need it.<br>
**Approach:** Deterministic-first. Each `amadeus` command starts, does one job, and exits. A local GGUF model is loaded only for commit messages and research summaries, then released.

- Daily dashboard, task tracking, Markdown knowledge base with BM25L search, git assistant, web research, system maintenance
- No daemon, no database server. Every LLM feature falls back to deterministic output when no model is installed
- Benchmarked on a 3.7 GB-RAM Linux machine (methodology in the repo)

**Status:** Alpha, with a test suite and a conservative public roadmap.

<sub>`Python` · `llama-cpp-python` · `rank-bm25` · `psutil`</sub>

<br>

## Hackathons & experiments

| Project | What it is | Built for |
|:--|:--|:--|
| [InterView AI](https://github.com/adityatawde9699/System-32-Inter-View-AI) | Voice-first interview coach: Gemini generates questions from a résumé and job description, `faster-whisper` transcribes locally, and on-device signal processing scores pace, volume and filler words | Tech Spark Google Hackathon 2026 |
| [Amadeus-dreamflow](https://github.com/adityatawde9699/Amadeus-dreamflow) | App built and shipped during the buildathon | Dreamflow Buildathon 2025 |
| [Arth-Neeti](https://github.com/adityatawde9699/arth-neeti-game) | Turn-based financial-literacy game: 12 simulated months, 36+ scenarios, a stock market, a 300–900 credit score, Gemini-powered advice. Django + React, team of three | Innovate4FinLit (NCFE × Hack2skill) |
| [QueueBite](https://github.com/adityatawde9699/QueueBite) | Canteen pre-ordering with digital tokens, live order status over WebSockets and a staff Kanban dashboard. Django Channels + React | Academic project |

<br>

## Toolkit

<sub>Left column: used in the projects above. Right column: worked with, at a smaller scale.</sub>

| | Used in projects | Also worked with |
|:--|:--|:--|
| **Languages** | Python · TypeScript · JavaScript · SQL | Rust (via Tauri) · C++ |
| **AI / ML** | LLM integration · RAG · Transformers · scikit-learn | PyTorch · TensorFlow · OpenCV |
| **LLM infrastructure** | llama.cpp (GGUF) · LangGraph · Ollama · BM25 + vector retrieval | Qdrant |
| **Backend** | FastAPI · SQLAlchemy · PostgreSQL · SQLite · Redis · Django | Flask |
| **Frontend & desktop** | React · Vite · Tauri 2 · PWAs | — |
| **Engineering** | Linux · Git · Docker · GitHub Actions · pytest · REST API design | — |

<br>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats-woad-ten-19.vercel.app/api?username=adityatawde9699&show_icons=true&hide_rank=true&count_private=true&hide_border=false&bg_color=0A0A0A&border_color=262626&title_color=E5E5E5&text_color=A3A3A3&icon_color=B4D455&cache_seconds=21600">
  <img height="165" alt="GitHub contribution statistics for adityatawde9699" src="https://github-readme-stats-woad-ten-19.vercel.app/api?username=adityatawde9699&show_icons=true&hide_rank=true&count_private=true&hide_border=false&bg_color=FFFFFF&border_color=E5E5E5&title_color=171717&text_color=525252&icon_color=5B7F12&cache_seconds=21600">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats-woad-ten-19.vercel.app/api/top-langs/?username=adityatawde9699&layout=compact&langs_count=6&hide_border=false&bg_color=0A0A0A&border_color=262626&title_color=E5E5E5&text_color=A3A3A3&cache_seconds=21600">
  <img height="165" alt="Most-used languages across adityatawde9699's public repositories" src="https://github-readme-stats-woad-ten-19.vercel.app/api/top-langs/?username=adityatawde9699&layout=compact&langs_count=6&hide_border=false&bg_color=FFFFFF&border_color=E5E5E5&title_color=171717&text_color=525252&cache_seconds=21600">
</picture>

<br>

## Currently exploring

Advanced PyTorch &nbsp;·&nbsp; agentic architectures &nbsp;·&nbsp; efficient LLM inference &nbsp;·&nbsp; model optimization &nbsp;·&nbsp; MLOps &nbsp;·&nbsp; distributed systems

<br>

---

*Build it. Measure it. Make it run on the machine you actually have.*
