# MCP Server, CLI, and developer integration

## Enable MCP Server and run health checks

1. Open **AI Foundation > MCP Server > Advanced**.
2. Enable **Enable MCP server** (`enableMcpServer`).
3. Select a **Workspace** in the top-right dropdown (`0` = Live, `1+` = Draft;
   draft requires `typo3/cms-workspaces`).
4. Flush TYPO3 caches (`./vendor/bin/typo3 cache:flush`).
5. Verify the HTTP endpoints:

```bash
BASE=https://your-site.com

# Expect: 401 (auth required = middleware online and healthy)
curl -sS -o /dev/null -w "%{http_code}\n" "$BASE/mcp"

# Expect: HTTP 200 JSON metadata
curl -sS "$BASE/.well-known/oauth-authorization-server/mcp"
curl -sS "$BASE/.well-known/oauth-protected-resource/mcp"
```

Note: HTTP `503` means `enableMcpServer` is disabled; HTTP `401` is **expected**
without credentials.

## MCP modes (`mcpMode`)

Switch in the **MCP Server** top bar, then reconnect your MCP client so tool
definitions refresh:

- **`Context` (default for Cursor / Claude Desktop):** External client generates
  content; TYPO3 MCP tools read/write pages, records, and files.
- **`Native`:** TYPO3 generates content server-side using your configured **AI
  Providers**, **AI Context**, and governance rules.

## Connection methods

### Method 1 — Remote HTTP Streamable (OAuth 2.1 + PKCE or Bearer)

Recommended for production, Cursor global config, Claude Desktop, and n8n.

- **Cursor global (`~/.cursor/mcp.json`):**

```json
{
  "mcpServers": {
    "typo3": {
      "url": "https://your-site.com/mcp"
    }
  }
}
```

- **Claude Desktop (OAuth 2.1 + PKCE):** Add a connector in **Customize >
  Connectors** pointing to `https://your-site.com/mcp`, then approve OAuth in
  the browser.
- **n8n (Bearer token):** In **MCP Server > n8n**, click **Create n8n token**
  (shown once). Configure the **MCP Client** node with Endpoint
  `https://your-site.com/mcp`, Transport **HTTP Streamable**, Authentication
  **Bearer Auth**, and paste the token.
- **Other clients:** Use **Create personal token** (shown once) or OAuth.
- **MCP Inspector (testing):**

```bash
npx @modelcontextprotocol/inspector@latest --transport http --server-url https://your-site.com/mcp
```

  On local DDEV HTTPS, export `NODE_EXTRA_CA_CERTS` pointing at your mkcert
  root CA if Node rejects the certificate.

**OAuth redirect URI allow-list (`oauthDefaultRedirectUris`):**
- Empty textarea: no allow-list enforced (dynamic registration accepts any valid URI).
- One URI per line: exact match (e.g., `https://claude.ai/api/mcp/auth_callback`).
- Prefix rule ending in `*`: e.g., `cursor://*`, `http://127.0.0.1:*`.
- URIs with `user@` userinfo are always rejected; overly broad rules like
  `https://*` are ignored.

### Method 2 — `mcp-remote` bridge (stdio-only clients to HTTP)

In **MCP Server > Local Setup (mcp-remote)**, click **Create mcp-remote Token**:

```json
{
  "mcpServers": {
    "typo3-remote": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://your-site.com/mcp?token=YOUR_64_CHAR_TOKEN"
      ]
    }
  }
}
```

Treat URL tokens like passwords — never commit them to Git or share them in
screenshots.

### Method 3 — Local TYPO3 CLI (direct stdio)

> **Command name warning:** In `ns_t3af` `2.0.10`, the real command name is
> **`t3af:mcp:serve`** (aliases: `mcp:server`, `nst3af:mcp:serve`). Do **not**
> use `ns_t3af:mcp:serve` (typo found in an older upstream doc snippet).

**Cursor project config (`.cursor/mcp.json`) with DDEV:**

```json
{
  "mcpServers": {
    "TYPO3 DDEV": {
      "command": "ddev",
      "args": [
        "exec",
        "php",
        "vendor/bin/typo3",
        "t3af:mcp:serve",
        "--no-startup-message",
        "--user=admin",
        "--workspace=1"
      ],
      "cwd": "/absolute/path/to/typo3-project"
    }
  }
}
```

- `cwd` **must** be the absolute path to the DDEV project root.
- `--no-startup-message` keeps stderr banners off stdout (MCP reserves stdout
  for JSON-RPC).
- Adjust `--user` (`-u`) and `--workspace` (`-w`, `0` = Live).

**One-shot stdio verification (pipe test):**

```bash
printf '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1.0"}}}\n' \
  | ddev exec php vendor/bin/typo3 t3af:mcp:serve --no-startup-message -u admin -w 0
```

Expect one JSON-RPC line with `"serverInfo":{"name":"AI Foundation MCP Server",...}`.
Restart the stdio server after PHP code changes.

## MCP Tools and atomic batch writes

Browse and test tools in **AI Foundation > MCP Tools** (includes a live
Playground). Starter Core tools: `table_schema`, `pages_get`, `content_list`,
`write_table`.

- **`records_apply`:** Atomic multi-table DataHandler batch (`data`, `cmd`,
  `bulk`, `dryRun`, `requestId`, `fromFile`). Limit: 500 records per call.
  Always test destructive or large batches with `"dryRun": true` and in a draft
  workspace first.
- **`records_undo`:** Reverts a Live batch by `batchId` if no records changed
  afterward (in a workspace, use `workspace_discard`).
- `records_apply` and `records_undo` are intentionally exposed to external MCP
  clients only (hidden from **Ask AI Agent**).
- MCP writes are tagged as AI-involved in **AI Label** (source `mcp`) unless
  `mcpMarkWritesAsAi` is disabled.

## Verified CLI commands (`ns_t3af` `2.0.10`)

Verified from `#[AsCommand]` definitions in `Classes/Command/` and
`Classes/Mcp/Command/`:

| Command (aliases) | Purpose |
| --- | --- |
| `t3af:mcp:serve` (`mcp:server`, `nst3af:mcp:serve`) | Start stdio MCP server (`-u`, `-w`, `--no-startup-message`) |
| `t3af:mcp:cleanup` (`nst3af:mcp:cleanup`) | Delete expired OAuth tokens/codes, stale MCP sessions, expired `records_apply` request IDs, and agent undo entries past retention (**schedule via cron/Scheduler**) |
| `t3af:ai-logs:cleanup` (`nst3af:ai-logs:cleanup`, legacy `nst3ai:*`) | Delete AI `sys_log` entries older than `--days` (default `90`) |
| `t3af:agent:conversations:cleanup` | Soft-delete AI Agent conversations past `--days` (default `90`; hard-deleted 7 days later) |
| `t3af:agent:index-tools` | Rebuild/warm the AI Agent semantic tool embedding index |
| `t3af:agent:eval` | Replay routing fixtures or run live agent scenarios (`--live`) |
| `t3af:ailabel:audit` | Report-only AI Label audit (never writes labels) |
| `t3af:ailabel:export` | Export AI Label evidence as CSV or HTML |

> **Doc drift note:** `ns_t3af:cache:flush` appears in an upstream doc snippet
> but is **not** a registered command in `2.0.10`. Use
> `vendor/bin/typo3 cache:flush` (or `vendor/bin/typo3 cache:flush --group=nst3af`).

## Developer integration (`AiServiceInterface`)

Always inject **`NITSAN\NsT3AF\Api\AiServiceInterface`** — never the concrete
`AiService`, provider adapters, or repositories. Declare
`"nitsan/ns-t3af": "^2.0"` in child extension `composer.json`.

Methods:

- `complete(string $prompt, AiOptions $options = new AiOptions()): AiResponse`
- `stream(string $prompt, AiOptions $options = new AiOptions()): \Generator`
- `embed(string|array $text, AiOptions $options = new AiOptions()): EmbeddingResponse`
- `provider(?string $identifier = null, ?int $pageId = null): Provider`

```php
<?php

declare(strict_types=1);

namespace Vendor\MyExt\Service;

use NITSAN\NsT3AF\Api\AiOptions;
use NITSAN\NsT3AF\Api\AiServiceInterface;

final class SeoDescriptionGenerator
{
    public function __construct(
        private readonly AiServiceInterface $aiService,
    ) {}

    public function generate(string $prompt, int $pageUid): string
    {
        $response = $this->aiService->complete(
            $prompt,
            new AiOptions(
                extensionKey: 'my_ext',
                featureKey: 'seo.meta_description',
                featureLabel: 'SEO meta description',
                requestSource: 'backend_module',
                contentEntityType: 'pages',
                contentEntityUid: $pageUid,
                pageId: $pageUid,
            ),
        );

        return $response->content;
    }
}
```

Other optional `AiOptions` arguments: `providerIdentifier`, `modelId`,
`temperature`, `systemPrompt`, `maxTokens`, `timeoutSeconds`, `jsonSchema`, and
`extra` (e.g., `messages`, `skipBrandContext`, `brandContextScope`).

Companion APIs: `AiToolCallingServiceInterface`, `TtsServiceInterface`,
`ImageGenerationServiceInterface`. Extension DI tags: `nst3af.adapter`,
`mcp.tool`, `t3af.prompt_catalog_provider`, `t3af.ai_access_catalog_provider`.
