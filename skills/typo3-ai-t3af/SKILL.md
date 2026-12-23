---
name: typo3-ai-t3af
description: Install, configure, operate, and troubleshoot the TYPO3 AI Foundation extension (nitsan/ns-t3af, EXT:ns_t3af), including LLM provider setup with OpenRouter (symfony.openrouter) as the recommended default, alternative providers (OpenAI, Anthropic, Gemini, Mistral, Azure, Ollama, OpenAI-compatible, or T3Planet Credits), AI Context brand profiles, AI Features per-task routing, AI Prompts, AI Permissions, Ask AI Agent, AI Label (EU AI Act Art. 50), built-in MCP Server and Tools (OAuth 2.1, Bearer, mcp-remote, stdio CLI), CLI/Scheduler maintenance, and AiServiceInterface integration. Do not use for general backend ACL editing (typo3-ext-visual-permissions), standalone SEO/OG metadata authoring (typo3-meta-info), frontend inline editing (typo3-ext-visual-editor), or site-package scaffolding (typo3-sitepackage).
license: CC-BY-4.0
compatibility: Requires a TYPO3 v13.4 or v14.3+ project (v1.x for legacy TYPO3 12.4) with PHP 8.2–8.5, ext-curl, ext-sodium, typo3/cms-scheduler, MySQL 8.0+/MariaDB 10.3+, and Composer or TER. Outbound HTTPS is needed for cloud providers (including OpenRouter) unless running Ollama locally. Follow the target project's DDEV wrappers when present.
---

# TYPO3 AI Foundation (`nitsan/ns-t3af`)

Install, configure, operate, and troubleshoot `nitsan/ns-t3af` (`EXT:ns_t3af`,
AI Foundation for TYPO3). The extension is free (`GPL-2.0-or-later`), needs no
license key, runs self-hosted BYOK by default (recommended default:
**OpenRouter** via `symfony.openrouter`), and serves as both a standalone MCP/AI
platform and the base layer for T3Planet AI child extensions.

## Workflow

1. **Establish the project baseline and compatibility.** Inspect repository
   instructions, `composer.json`/`composer.lock`, TYPO3 (`^13.4 || ^14.3` for
   v2.x; `12.4` requires legacy v1.x), PHP (`8.2–8.5`, `ext-curl`,
   `ext-sodium`), database (MySQL 8.0+ / MariaDB 10.3+), required
   `typo3/cms-scheduler`, optional `typo3/cms-workspaces` (without it,
   MCP/Agent writes go straight to Live) and `typo3/cms-dashboard` (Chart.js
   charts), conflicting MCP packages (`marekskopal/typo3-mcp-server`,
   `hn/typo3-mcp-server`), CLI wrapper (`ddev` only when the project uses
   DDEV), and `vendor/nitsan/ns-t3af/` if already installed.
   **Complete when:** versions, PHP extensions, DB, optional packages, MCP
   conflicts, and CLI wrapper are verified from the project.

2. **Install `nitsan/ns-t3af` and verify module availability.** Read
   [installation and baseline](references/installation-and-baseline.md). Remove
   any conflicting MCP server package, install stable `nitsan/ns-t3af` (`^2.0`,
   never `dev-*` in production `composer.lock`) via Composer (or TER in
   classic mode), run `vendor/bin/typo3 extension:setup` and
   `vendor/bin/typo3 cache:flush`, verify database schema is clean, and confirm
   **AI Foundation > Dashboard** loads in the backend.
   **Complete when:** `ns_t3af` is active with a clean schema, stable lock
   entry, and visible **AI Foundation** module group.

3. **Configure an LLM provider (default: OpenRouter).** Read
   [LLM providers and OpenRouter](references/llm-providers-and-openrouter.md).
   When no vendor is specified, default to **OpenRouter** (`symfony.openrouter`,
   bundled via `symfony/ai-open-router-platform`, endpoint
   `https://openrouter.ai/api/v1`). Create a scoped API key with spend caps,
   add the row in **AI Foundation > AI Providers** (or **Quick Setup**), set a
   valid vendor-prefixed `model_id` (for example `openrouter/free` for smoke
   tests, or `openai/gpt-4o-mini`, `google/gemini-2.5-flash`,
   `anthropic/claude-sonnet-4`), tick required capabilities (`chat`,
   `streaming`, plus `vision`/`embeddings` when needed), run **Test
   connection**, and mark one row **Default**. Use alternative adapters or
   optional **T3Planet Credits** when requested. Configure providers in **AI
   Foundation > AI Providers** (sodium `enc:v1:`), not classic Extension
   Configuration.
   **Complete when:** the provider passes **Test connection** with expected
   capabilities and exactly one enabled row is marked **Default**.

4. **Configure AI Foundation modules and governance.** Read
   [modules and governance](references/modules-and-governance.md). Configure
   **AI Context** (brand profiles), **AI Features** (per-task overrides and AI
   Agent settings), **AI Prompts** (when child extensions provide catalogs),
   **AI Permissions** (5-step wizard merging AI-only keys into `be_groups`),
   **Ask AI Agent** (`Ctrl/Cmd + Shift + K`, preview-then-apply), **AI Label**
   (EU AI Act Art. 50; Site Set `nitsan/ns-t3af-label` plus `@import`, Media vs
   Text rules), and **AI Usage & Logs** (`privacy_level` affects local logs
   only).
   **Complete when:** requested modules are configured, restricted editor
   groups are scoped via **AI Permissions**, and **AI Label** TypoScript is
   wired where visitor badges are needed.

5. **Configure MCP Server, CLI/Scheduler, or custom extension integration.**
   Read [MCP and developer integration](references/mcp-and-developer-integration.md).
   Enable `enableMcpServer` in **AI Foundation > MCP Server > Advanced**,
   confirm `/mcp` returns HTTP `401` and OAuth discovery returns `200`, pick
   `Context` vs `Native` mode, connect clients (OAuth 2.1, Bearer,
   `mcp-remote`, or stdio using `t3af:mcp:serve` — not `ns_t3af:mcp:serve`),
   schedule cleanup commands (`t3af:mcp:cleanup`, `t3af:ai-logs:cleanup`,
   `t3af:agent:conversations:cleanup`), and integrate custom PHP code only via
   `NITSAN\NsT3AF\Api\AiServiceInterface` and `AiOptions`.
   **Complete when:** requested MCP transport passes a health/pipe test,
   cleanup tasks are scheduled as needed, and custom extensions inject
   `AiServiceInterface`.

6. **Verify and troubleshoot.** Follow
   [verification and troubleshooting](references/verification.md). Run
   acceptance checks for install, provider test, modules/permissions, MCP
   health or stdio `initialize` pipe test, and CLI tasks. Report changed files,
   active provider/model, MCP mode/status, and any untested runtime checks.
   **Complete when:** every affected check has runtime evidence or an explicit
   untested limitation.

## Safety

- Never edit `vendor/` or extension source files.
- Never commit API keys, bearer tokens, or `mcp-remote` URL tokens
  (`?token=...`) to Git or share them in logs or screenshots.
- Never ship `dev-*` branch pins for `nitsan/ns-t3af` in production
  `composer.lock`.
- Test MCP and AI Agent writes (`write_table`, `records_apply`) in a draft
  workspace (`typo3/cms-workspaces`, UID `1+`) and with `dryRun: true` before
  Live (`0`).
- `privacy_level` limits local request logging only — it does not redact
  outbound prompts. **AI Label** is technical tooling, not legal compliance
  certification.
- Cloning a database to an environment with a different TYPO3 `encryptionKey`
  breaks sodium `enc:v1:` API keys; re-save keys per environment.

## Resources

- [Installation and baseline](references/installation-and-baseline.md): compatibility matrix, prerequisites, MCP conflicts, Composer/TER install, config storage map, and child extensions.
- [LLM providers and OpenRouter](references/llm-providers-and-openrouter.md): OpenRouter default setup, capabilities, HTTP errors, alternative adapters, T3Planet Credits, proxy, and encryption key portability.
- [Modules and governance](references/modules-and-governance.md): Dashboard, AI Context, AI Features, AI Prompts, AI Permissions, Ask AI Agent, AI Label, and AI Usage & Logs.
- [MCP and developer integration](references/mcp-and-developer-integration.md): MCP Server modes, OAuth/Bearer/stdio configs, Core tools, `records_apply`, verified CLI commands, and `AiServiceInterface`.
- [Verification and troubleshooting](references/verification.md): acceptance checks and symptom-based diagnostics.
- [Sources](references/sources.md): primary links and `2.0.10` version-drift rules.
- [README](README.md): human overview, example prompts, installation, and validation.
- [Evaluation suite](evals/evals.json): maintainer test scenarios and trigger queries.
