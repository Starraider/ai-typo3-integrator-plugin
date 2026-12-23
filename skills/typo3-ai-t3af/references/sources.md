# Sources and version discipline

Research date: **2026-12-23**.

## Primary sources

- [TYPO3 Extension Repository (`ns_t3af`)](https://extensions.typo3.org/extension/ns_t3af) — package metadata, TER listing, and version history.
- [GitHub repository (`nitsan-technologies/ns_t3af`)](https://github.com/nitsan-technologies/ns_t3af) — source code and RST documentation inspected at `2.0.10`:
  - `composer.json`, `ext_emconf.php`, `ext_conf_template.txt`, `ext_localconf.php`, `README.md`
  - `Configuration/Services.yaml`, `Configuration/Backend/Modules.php`
  - `Classes/Provider/SymfonyAi/SymfonyAiPlatformDiscovery.php`, `Classes/Provider/SymfonyAi/SymfonyAiBridgeAdapter.php`, `Classes/Provider/SymfonyAi/SymfonyAiPlatform.php`, `Classes/Provider/OpenAiCompatible/OpenAiCompatibleAdapter.php`
  - `Classes/Api/AiServiceInterface.php`, `Classes/Api/AiOptions.php`
  - `Classes/Mcp/Command/McpServeCommand.php`, `Classes/Mcp/Command/CleanupCommand.php`
  - `Classes/Command/*.php` (`CleanAiLogsCommand`, `CleanAgentConversationsCommand`, `IndexAgentToolsCommand`, `EvalAgentCommand`, `AiLabelAuditCommand`, `AiLabelExportCommand`)
  - `Documentation/Installation/Index.rst`, `Documentation/Configuration/**`, `Documentation/Integrations/MCP*/Index.rst`, `Documentation/AskAiAgent/**`, `Documentation/DeveloperGuide/ExtensionIntegration/Index.rst`, `Documentation/Troubleshooting/**`
- [TYPO3 Documentation (`docs.typo3.org` — `nitsan/ns-t3af`)](https://docs.typo3.org/p/nitsan/ns-t3af/main/en-us/Introduction/Index.html) — official rendered extension manual.
- [T3Planet product page (`ai-foundation-fur-typo3`)](https://t3planet.de/ai-foundation-fur-typo3#c19749) — product overview, AI Universe child extensions, and BYOK positioning.
- [Packagist (`nitsan/ns-t3af`)](https://packagist.org/packages/nitsan/ns-t3af) — Composer package metadata and dependency constraints.
- [T3Planet Documentation hub](https://docs.t3planet.de/en/latest/) — ecosystem documentation.
- [OpenRouter documentation](https://openrouter.ai/docs) — OpenAI-compatible base URL (`https://openrouter.ai/api/v1`), API keys, `openrouter/free` routing, and HTTP `402`/`403`/`429` limits.

## Version-drift rules

- Treat the installed `vendor/nitsan/ns-t3af/` package in the target project as
  the source of truth for exact CLI command names, Symfony AI bridge versions,
  provider fields, and TYPO3 constraints.
- Verified doc-vs-code discrepancies in `nitsan/ns-t3af` `2.0.10`:
  1. `Documentation/Integrations/MCPServer/Index.rst` shows `ns_t3af:mcp:serve`,
     but `McpServeCommand` registers **`t3af:mcp:serve|mcp:server|nst3af:mcp:serve`**.
  2. `Documentation/Configuration/AIUsageAndLogs/Index.rst` shows
     `ns_t3af:cache:flush`, which is **not** registered in `2.0.10` — use
     `vendor/bin/typo3 cache:flush` (or `--group=nst3af`).
  3. `ext_conf_template.txt` contains **only** `t3planetCreditsDomain` and
     `t3planetApiToken`; LLM providers live in **AI Foundation > AI Providers**
     (`tx_nst3af_provider`) and MCP/AI Label/translation flags live in
     `tx_nst3af_extension_setting`.
- Re-check these items whenever upgrading past `2.0.10`.
