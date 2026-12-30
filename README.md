<div align="center">
  <img src="./assets/hero.svg" alt="Alexander Davin Kristanto (@lw-xiong) — Polyglot Software & AI Infrastructure Engineer" width="100%" />
</div>

<br />

<p align="center">
  <strong>Polyglot software &amp; AI infrastructure engineer.</strong><br />
  Shipping developer tooling, high-performance gateways, native apps, and agent workflows<br />
  across <strong>Go, Rust, Python, C++, TypeScript, and Kotlin</strong>.
</p>

<p align="center">
  <a href="https://github.com/lw-xiong"><img src="https://img.shields.io/badge/GitHub-lw--xiong-0d1117?style=flat-square&logo=github&logoColor=e6edf3" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/alexander-davin-kristanto/"><img src="https://img.shields.io/badge/LinkedIn-lw--xiong-0d1117?style=flat-square&logo=linkedin&logoColor=58a6ff" alt="LinkedIn" /></a>
  <a href="https://x.com/lwxdev"><img src="https://img.shields.io/badge/X-lwxdev-0d1117?style=flat-square&logo=x&logoColor=e6edf3" alt="X" /></a>
  <a href="https://www.reddit.com/user/lwx_dev/"><img src="https://img.shields.io/badge/Reddit-u%2Flwx__dev-0d1117?style=flat-square&logo=reddit&logoColor=e06c4f" alt="Reddit" /></a>
</p>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/neofetch-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/neofetch-light.svg" />
    <img alt="lw-xiong neofetch profile card" src="./assets/neofetch-dark.svg" width="100%" />
  </picture>
</div>

<br />

## Selected Work

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/projects-bento-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/projects-bento-light.svg" />
    <img alt="Selected projects bento showcase" src="./assets/projects-bento-dark.svg" width="100%" />
  </picture>
</div>

<br />

| Project | What it does | Why it matters (measured) | Stack |
| :--- | :--- | :--- | :--- |
| **[Silica](https://github.com/lw-xiong/Silica)** | Native Obsidian alternative opening existing vaults unchanged directly from disk, paired with a LAN-synced Android companion. | `~10 ms` search across 20k notes · `1,008 / 1,009` Obsidian corpus match · all 652 CommonMark specs · **2 MCP servers**. | Rust, GPUI, Kotlin, MCP |
| **[blood-anything](https://github.com/lw-xiong/blood-anything)** | Deterministic record, generate, mutate, and gate toolkit for AI-assisted cross-language porting into Blood. | Listed in `awesome-blood` · **HOL score 92/100** · supports **13 languages** out of the box (Python, JS/TS, Go, C/C++, Rust, Ruby, Java, Bash, Lua, Perl, AWK). | Multi-lang, CLI, MCP |
| **[pycalc-pro](https://github.com/lw-xiong/pycalc-pro)** | High-performance math and physics compute engine designed to give small AI models reliable calculations. | Published on [PyPI](https://pypi.org/project/pycalc-pro/) · layered **C++ extension** with Python (Numba/NumPy) and optional GPU fallbacks. | Python, C++, GPU, PyPI |
| **[TingDongLe](https://github.com/lw-xiong/TingDongLe)** | Turns Chinese university PDFs into clean, column-ordered Markdown ready for LLM input. | Single `9.5 MB` binary (no Python, no network) · `<1 s` text PDFs at `~18 MB` RAM · opt-in OCR at `0.57 s/pg`, `89.9%` recall. | Rust, `rusto-rs` OCR |

## Open-Source & Production Engineering

- **[`9router-go`](https://github.com/luqman-v1/9router-go) — Core maintainer** *(Go, TypeScript, Postgres/SQLite)*

  <details>
  <summary>Selected contributions — click to expand</summary>

  - Built the **eval runner with golden-set suites** (`#2682`), complete with additive DB declarations and dashboard API routes.
  - Shipped **console log rotation, retention, tail & export** (`#2416`), unconditional **Bearer credential masking** (`#2417`), and opt-in **PII sanitization** (`#2418`).
  - Optimized prompt-cache hashing (`5 allocs → 2`, `-40%`), added per-model thinking overrides (`#2879`), and fixed dashboard security routing (`f3a986a`).

  </details>
- **[`superradcompany/microsandbox`](https://github.com/superradcompany/microsandbox)** *(Contributor — Python, Linux kernel syscalls)*
  - PR `#2243`: Fixed `ENOSYS` exit handling on Linux kernels `< 5.3` lacking `pidfd_open`, with a regression test pinning the errno mapping.

<br />

## Stack by Purpose

- **Languages:** Go, Rust, Python, C++, TypeScript/JavaScript, Kotlin, SQL, Bash/AWK (plus Ruby, Java, C, Lua, Perl via cross-language tooling)
- **Backend & Proxy Infra:** Go gateways, PostgreSQL/SQLite migrations, observability & log rotation, credential/PII redaction, allocation profiling
- **AI & Agent Tooling:** MCP servers, golden-set eval runners, local OpenAI-compatible endpoints, LLM PDF/OCR & porting pipelines
- **Desktop, Mobile & Compute:** GPUI native desktop apps, zero-dependency Kotlin Android clients with LAN sync, C++/Numba/GPU compute layers

<br />

## Currently

- Shipping proxy gateway reliability, observability, and eval tooling on **`9router-go`**.
- Expanding **`Silica`** (desktop + Android companion) and **`blood-anything`** multi-language backends.
- **Open to:** collaborating on desktop tooling

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="terminal footer" src="./assets/footer-dark.svg" width="100%" />
  </picture>
</div>