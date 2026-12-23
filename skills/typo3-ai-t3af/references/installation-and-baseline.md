# Installation and baseline

## Compatibility matrix

| `nitsan/ns-t3af` | TYPO3 | PHP | Support level |
| --- | --- | --- | --- |
| `v2.x` (`2.0.10` verified) | `13.4` – `14.x` | `8.2` – `8.5` | Features, bugfixes, security updates |
| `v1.x` | `12.4` – `14.x` | `8.2` – `8.5` | Security updates only (legacy) |

AI Foundation (`ns_t3af`) is open source (`GPL-2.0-or-later`), free, and
requires **no license key**, no registration, and no domain limit.

## Prerequisites

- **TYPO3:** `^13.4 || ^14.3` for `v2.x`
- **PHP:** `>=8.2 <9` (8.3 recommended; `ext_emconf.php` caps `8.5.99`)
- **Required PHP extensions:** `ext-curl`, `ext-sodium` (API key encryption)
- **Composer:** `2.x` (strongly recommended over classic TER installs)
- **Database:** MySQL 8.0+ or MariaDB 10.3+
- **Required TYPO3 extensions:**
  - `typo3/cms-scheduler` (background AI jobs and scheduled cleanup tasks)
  - `nitsan/ns-license` (`^14.5.4`, pulled automatically by Composer; no
    license key is needed for `ns_t3af`)
- **Network:** Outbound HTTPS to configured cloud LLM providers (including
  OpenRouter); not required for local-only Ollama setups

## Hard conflicts (remove before installing)

`nitsan/ns-t3af` includes a native MCP server and conflicts with:

| Composer package | Classic extension key |
| --- | --- |
| `marekskopal/typo3-mcp-server` | `ms_mcp_server` |
| `hn/typo3-mcp-server` | `mcp_server` |

Remove conflicting packages from `composer.json` (and lock) before installing
`nitsan/ns-t3af`.

## Optional / suggested packages

| Package | Purpose |
| --- | --- |
| `typo3/cms-workspaces` | Draft workspaces (`1+`) for safe MCP and Ask AI Agent writes. **Without it, writes go directly to Live (`0`)** and workspace MCP tools do not run. |
| `typo3/cms-dashboard` | Required for Chart.js import map used by `dashboard-charts.js` on the AI Foundation Dashboard. |
| `smalot/pdfparser` | Extract text from PDF brand documents in **AI Context**. |
| `phpoffice/phpword` | Extract text from DOCX brand documents in **AI Context**. |
| `lochmueller/seal` | Vector store abstraction for upcoming RAG/embeddings features. |

Note: `nitsan/ns-t3af` `2.0.10` already requires `mcp/sdk`,
`symfony/ai-agent`, `symfony/ai-platform`, `symfony/ai-open-router-platform`,
`symfony/ai-open-ai-platform`, `symfony/ai-anthropic-platform`,
`symfony/ai-gemini-platform`, `symfony/ai-mistral-platform`,
`symfony/ai-azure-platform`, `symfony/ai-ollama-platform`,
`symfony/ai-generic-platform`, and `symfony/ai-store`.

## Composer installation (recommended)

Prefix commands with `ddev` (or `ddev exec`) only when the target project uses
DDEV.

```bash
composer require nitsan/ns-t3af:^2.0
./vendor/bin/typo3 extension:setup
./vendor/bin/typo3 cache:flush
```

With DDEV:

```bash
ddev composer require nitsan/ns-t3af:^2.0
ddev exec php vendor/bin/typo3 extension:setup
ddev exec php vendor/bin/typo3 cache:flush
```

### Production stability pinning

Always resolve a **stable Packagist tag** for production. Do not ship a
`composer.lock` pinning a `dev-*` branch:

```json
{
    "minimum-stability": "stable",
    "prefer-stable": true,
    "require": {
        "nitsan/ns-t3af": "^2.0"
    }
}
```

If `composer.lock` references a `dev-*` branch, update to a tagged release:

```bash
composer update nitsan/ns-t3af --with-dependencies
```

## Classic TER installation

1. In **Admin Tools > Extensions > Get Extensions**, search for `ns_t3af`
   (**T3AF**), install, and activate it (requires `scheduler` and `ns_license`
   dependencies).
2. Run **Admin Tools > Maintenance > Analyze Database Structure**.
3. Flush all TYPO3 caches.

In classic mode, `T3afPharBootstrap::register()` loads the bundled `t3af.phar`
so Symfony AI bridges remain discoverable. It is a no-op in Composer mode.

## Post-install verification

Confirm that:

- `ns_t3af` is active in **Admin Tools > Extensions**.
- **AI Foundation > Dashboard** appears in the backend sidebar.
- **Analyze Database Structure** reports no pending changes for `ns_t3af`.

If the module is missing, confirm `typo3/cms-scheduler` is active, then re-run
`extension:setup` and `cache:flush`.

## Configuration storage map (avoid classic config pitfalls)

| Area | Where it is configured | Storage |
| --- | --- | --- |
| LLM providers, API keys, models, capabilities, defaults | **AI Foundation > AI Providers** | `tx_nst3af_provider` (keys encrypted as sodium `enc:v1:`) |
| MCP switches (`enableMcpServer`, `mcpBasePath`, `mcpMode`, `oauthDefaultRedirectUris`, `requireAuth`, `accessTokenLifetime`, `mcpMarkWritesAsAi`) | **AI Foundation > MCP Server > Advanced** | `tx_nst3af_extension_setting` |
| AI Label appearance, machine-readable marking, auto-confirm | **AI Foundation > AI Label > Settings** | `tx_nst3af_extension_setting` |
| Translation helpers (`deepl_api_key`, `google_api_key`, `defaultModelForTranslation`), `openai_admin_api_key`, HTTP Basic Auth (`basicAuthEnabled`, `basicAuthUsername`, `basicAuthPassword`) | AI Foundation extension settings | `tx_nst3af_extension_setting` |
| Optional T3Planet Credits (`t3planetCreditsDomain`, `t3planetApiToken`) | **Admin Tools > Settings > Extension Configuration > `ns_t3af`** | `ext_conf_template.txt` |

In `2.0.10`, `ext_conf_template.txt` contains **only** the two optional
T3Planet Credits fields (`t3planetCreditsDomain` and `t3planetApiToken`). Do
not look there for LLM API keys or `enableMcpServer`.

## T3Planet AI Universe child extensions

`ns_t3af` works standalone (MCP server, Ask AI Agent, AI Label, provider
management) and also powers these optional child extensions:

| Extension | Description |
| --- | --- |
| **T3AI** (`ns_t3ai`) | AI Content Assistant for TYPO3 |
| **T3AC** (`ns_t3ac`) | AI Chatbot for TYPO3 |
| **T3AS** (`ns_t3as`) | AI Search for TYPO3 |
| **T3AA** (`ns_t3aa`) | AI Accessibility for TYPO3 |
| **T3AL** (`ns_t3al`) | AI XLIFF Localisation for TYPO3 |
| **T3AB** (`ns_t3ab`) | AI Extension Builder for TYPO3 |
