# Verification and troubleshooting

## Acceptance checks

Run checks against development or staging first. Prefix CLI commands with
`ddev` / `ddev exec` only when the project uses DDEV.

| Check | Acceptance criterion |
| --- | --- |
| Baseline & conflicts | TYPO3 `^13.4 \|\| ^14.3` (or `12.4` on `v1.x`), PHP `8.2–8.5`, `ext-curl`, `ext-sodium`, `typo3/cms-scheduler` active; no `marekskopal/typo3-mcp-server` or `hn/typo3-mcp-server` |
| Install & schema | Stable `nitsan/ns-t3af` `^2.0` tag in `composer.lock` (no `dev-*`), `extension:setup` + `cache:flush` succeed, DB analyzer clean, **AI Foundation > Dashboard** visible |
| Provider (default OpenRouter) | `symfony.openrouter` (or requested adapter) configured in **AI Foundation > AI Providers**, **Test connection** returns HTTP `200` / green, required capabilities ticked, exactly one **Default** row |
| AI Context & Features | Brand profile saved in **AI Context** (if requested); **AI Features** overrides match cost/quality plan (or inherit global default) |
| AI Permissions & Agent | Restricted editor group sees only granted tabs/features after cache flush; **Ask AI Agent** shows preview-then-apply and respects workspace |
| AI Label (if used) | Site Set `nitsan/ns-t3af-label` **and** `@import` (or static template) included; drawer **What a visitor will see** matches expected frontend output |
| MCP HTTP (if enabled) | `GET /mcp` without auth returns `401`; both `/.well-known/oauth-*-/mcp` endpoints return JSON `200`; token/OAuth works in target client |
| MCP stdio (if used) | Pipe `initialize` test to `t3af:mcp:serve --no-startup-message` returns valid JSON-RPC `serverInfo`; Cursor `.cursor/mcp.json` uses absolute `cwd` |
| CLI & Scheduler | `t3af:mcp:cleanup` (and log/conversation cleanup if desired) scheduled or verified via `typo3 list t3af` |
| Security hygiene | No API keys, bearer tokens, or `?token=` URLs committed to Git; `privacy_level` limitation understood; MCP writes tested in draft workspace or `dryRun: true` |

Report changed files, active provider/model IDs (never keys), MCP mode/status,
and any runtime checks that could not be executed locally.

## Symptom-based troubleshooting

| Symptom | First check / resolution |
| --- | --- |
| Composer conflict with `typo3-mcp-server` | Remove `marekskopal/typo3-mcp-server` (`ms_mcp_server`) or `hn/typo3-mcp-server` (`mcp_server`) before installing `nitsan/ns-t3af` |
| **AI Foundation** backend module missing | Confirm `ns_t3af` and `typo3/cms-scheduler` are active; run `vendor/bin/typo3 extension:setup` and `vendor/bin/typo3 cache:flush` |
| `ext-sodium` missing / install fails | Enable PHP `sodium` extension in CLI and web SAPI (required for API key encryption) |
| `Cannot decrypt API key for provider "..."` | Database was synced from an environment with a different TYPO3 `encryptionKey`. Re-enter the environment-specific API key in **AI Foundation > AI Providers** and re-test |
| OpenRouter `401` / `402` / `403` / `429` | `401`: invalid/revoked key. `402`: insufficient credits or key spend cap hit. `403`: org/workspace budget limit. `429`: rate limit or free-tier daily quota (e.g., `openrouter/free`). |
| Valid API key, but **Test connection** rejects `model_id` | `SymfonyAiBridgeAdapter` validates `model_id` against the provider's catalog or live `/models` list. Use a valid vendor-prefixed slug (e.g. `openai/gpt-4o-mini` or `openrouter/free`). |
| Chat works, but vision or embeddings are blocked | Explicitly tick `vision` (and pick a vision-capable model) or `embeddings` (and set `embedding_model_id`) on the provider row |
| Outbound HTTPS fails behind corporate proxy | Set `$GLOBALS['TYPO3_CONF_VARS']['HTTP']['proxy']` in `config/system/additional.php` |
| Ollama connection fails inside DDEV/Docker | `localhost:11434` points at the PHP container itself. Use `http://host.docker.internal:11434` or the Ollama Docker service name |
| `ns_t3af:mcp:serve` or `ns_t3af:cache:flush` not found | Upstream doc typos in `2.0.10`. Use **`t3af:mcp:serve`** (aliases `mcp:server`, `nst3af:mcp:serve`) and **`vendor/bin/typo3 cache:flush`** (or `--group=nst3af`) |
| `GET /mcp` returns `503` | `enableMcpServer` is turned off. Enable it in **AI Foundation > MCP Server > Advanced** and flush caches |
| `GET /mcp` returns `401` | **Expected** when unauthenticated — proves the MCP middleware is reachable |
| Cursor stdio shows disconnected / fails to find DDEV | Set absolute `cwd` in `.cursor/mcp.json`, include `--no-startup-message`, and run the one-shot JSON-RPC `initialize` pipe test |
| AI Label badge missing despite "Matter of public interest = Yes" | Check: (1) TypoScript included (Site Set `nitsan/ns-t3af-label` **plus** `@import`, or static template), (2) **AI involvement** is `AI generated`/`AI modified`, (3) record is **Confirmed**, (4) for text, a **named human reviewer** *suppresses* the badge. Preview in drawer first. |
| Expecting `privacy_level` to redact prompts sent to OpenRouter | It does **not** — `privacy_level` and `nst3af.privacyLevel` control **local request log telemetry only** |
| MCP/Agent edits appear directly on Live | `typo3/cms-workspaces` is not installed, or workspace UID `0` (Live) is selected in the MCP dropdown / `-w 0` |
| Dashboard charts are empty or broken JS import | Install/activate suggested `typo3/cms-dashboard` (provides Chart.js import map) |
