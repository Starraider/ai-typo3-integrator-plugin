# TYPO3 AI Foundation (`nitsan/ns-t3af`)

This skill guides installing, configuring, operating, and troubleshooting the
TYPO3 AI Foundation extension (`nitsan/ns-t3af`, `EXT:ns_t3af`), including
LLM provider setup with **OpenRouter** (`symfony.openrouter`) as the
recommended default.

## What this skill solves

It consolidates compatibility checks, MCP package conflict removal, stable
Composer/TER installation, OpenRouter-first multi-LLM provider setup, all
**AI Foundation** backend modules (including **AI Permissions**, **Ask AI
Agent**, and EU AI Act Art. 50 **AI Label**), native MCP Server setup
(OAuth 2.1, Bearer, `mcp-remote`, stdio CLI), verified CLI/Scheduler commands,
and `AiServiceInterface` extension integration into one predictable workflow.
It prevents verified `2.0.10` pitfalls such as looking for LLM keys or
`enableMcpServer` in classic `ext_conf_template.txt`, using the doc typo
`ns_t3af:mcp:serve` instead of `t3af:mcp:serve`, expecting `privacy_level` to
redact outbound prompts, or assuming `Matter of public interest = Yes` alone
shows an AI Label badge.

## Use when

- Installing or updating `nitsan/ns-t3af` in a TYPO3 v13.4 or v14.3+ project
  (or planning legacy `v1.x` compatibility on TYPO3 12.4).
- Setting up an LLM provider in **AI Foundation > AI Providers**, defaulting to
  **OpenRouter** (`symfony.openrouter`), or configuring OpenAI, Anthropic,
  Gemini, Mistral, Azure, local Ollama, OpenAI-compatible gateways, or optional
  T3Planet Credits.
- Configuring **AI Context**, **AI Features** per-task routing, **AI Prompts**,
  **AI Permissions**, **Ask AI Agent**, **AI Label**, or **AI Usage & Logs**.
- Enabling and connecting the built-in MCP Server from Cursor, Claude Desktop,
  n8n, `mcp-remote`, MCP Inspector, or local stdio CLI.
- Scheduling maintenance commands (`t3af:mcp:cleanup`, `t3af:ai-logs:cleanup`,
  `t3af:agent:conversations:cleanup`) or integrating a custom TYPO3 extension
  with `AiServiceInterface`.

This skill does not cover general backend user group ACL editing with
`wazum/visual-permissions` (`typo3-ext-visual-permissions`), standalone
SEO/Open Graph metadata authoring (`typo3-meta-info`), frontend inline content
editing (`typo3-ext-visual-editor`), or generic site-package scaffolding
(`typo3-sitepackage`). The runtime workflow is in [SKILL.md](SKILL.md).

## Expected outputs

- Verified baseline report (TYPO3/PHP versions, `ext-curl`, `ext-sodium`, DB,
  `typo3/cms-scheduler`, optional `workspaces`/`dashboard`, MCP conflicts, and
  DDEV wrapper).
- Stable Composer/TER installation steps, clean DB schema check, and
  configuration storage map.
- Step-by-step LLM provider configuration (defaulting to **OpenRouter** with
  scoped key, valid vendor-prefixed `model_id`, explicit capabilities, **Test
  connection**, and single **Default** row).
- Configuration guidance for **AI Context**, **AI Features**, **AI Prompts**,
  **AI Permissions**, **Ask AI Agent**, **AI Label** (Site Set + `@import` +
  Media vs Text rules), and **AI Usage & Logs**.
- Working MCP Server configuration (HTTP health checks, OAuth/Bearer/stdio
  snippets, `t3af:mcp:serve` pipe test), verified CLI commands, or
  `AiServiceInterface` PHP integration code.
- Acceptance checks, symptom-based troubleshooting, and explicit reporting of
  any runtime checks that could not be executed locally.

## Context requirements

Provide access to the target TYPO3 project, `composer.json`/`composer.lock`,
site configuration/Site Sets (for MCP URLs or AI Label), and (for runtime
checks) a TYPO3 v13.4 or v14.3+ environment with PHP 8.2–8.5, `ext-curl`,
`ext-sodium`, `typo3/cms-scheduler`, and MySQL 8.0+ or MariaDB 10.3+. Outbound
HTTPS is required for cloud providers (including OpenRouter); DDEV wrappers are
used only when the project uses DDEV. This repository ships skill
documentation, not a running TYPO3 instance.

## Installation

This skill is a portable Agent Skill inside `ai-typo3-integrator-plugin`,
located at `skills/typo3-ai-t3af/SKILL.md`. Follow the repository's
[plugin installation guide](../../plugin-installation.md) or
[individual skill installation guide](../../skill-installation.md). When
installing separately, copy the entire skill directory including `references/`.
It requires no client-specific metadata or MCP server.

## Example prompts

- "Install `nitsan/ns-t3af` in our TYPO3 v14 DDEV project and set up OpenRouter as the default LLM provider."
- "Configure OpenRouter in `ns_t3af` with chat and vision capabilities, route SEO tasks to a cheaper model in **AI Features**, and set up a formal German brand profile in **AI Context**."
- "Connect Cursor IDE to our TYPO3 DDEV project via the `ns_t3af` MCP stdio server, test it from the terminal, and also show how to connect n8n over HTTP."
- "Set up **AI Permissions** so our Editors group can use **Ask AI Agent** safely, and explain why **AI Label** badges are not showing on the frontend after setting 'Matter of public interest = Yes'."
- "Show me how to inject `AiServiceInterface` with `AiOptions` into a custom TYPO3 extension service to generate SEO descriptions through AI Foundation."

## Validation

From the plugin root, with the authoring tools installed:

```bash
/path/to/new-skill/scripts/validate-skill.sh skills/typo3-ai-t3af --strict-portable
skills-ref validate skills/typo3-ai-t3af
python3 /path/to/agent-plugin-builder/scripts/validate_agent_plugin.py . --strict
```

Maintainer test cases and trigger queries live in
[evals/evals.json](evals/evals.json). Acceptance checks and symptom-based
diagnostics are in [references/verification.md](references/verification.md).
Primary upstream references and version-drift notes are in
[references/sources.md](references/sources.md).

## Related skills

- `typo3-ext-visual-permissions`: visual editing of general TYPO3 `be_groups` permissions (`wazum/visual-permissions`).
- `typo3-sitepackage`: site-package structure, `Services.yaml`, and custom extensions integrating `AiServiceInterface`.
- `typo3-site-sets`: Site Set dependencies and `@import` rules used when enabling `nitsan/ns-t3af-label`.
- `typo3-meta-info`: standalone SEO and Open Graph metadata authoring without T3AF.
- `typo3-ddev-worktree`: isolated DDEV worktrees for safely testing AI extensions and MCP writes.

## License

Original skill documentation is licensed under CC-BY-4.0; see
[LICENSE](../../LICENSE). Upstream `nitsan/ns-t3af` is licensed under
GPL-2.0-or-later; this skill does not vendor its PHP, TypeScript, CSS, or
template files.
