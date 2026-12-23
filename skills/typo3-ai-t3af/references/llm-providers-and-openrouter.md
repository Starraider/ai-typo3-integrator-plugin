# LLM providers and OpenRouter

AI Foundation manages LLM connections in **AI Foundation > AI Providers**
(`tx_nst3af_provider`). All API keys are encrypted at rest using PHP sodium
(`enc:v1:` prefix) with TYPO3's `encryptionKey`.

## Default recommendation: OpenRouter (`symfony.openrouter`)

When the user has not explicitly chosen another vendor, configure **OpenRouter**
as the default provider:

- **Zero extra packages:** `symfony/ai-open-router-platform` ships with
  `nitsan/ns-t3af` `2.0.x` and registers as `symfony.openrouter`.
- **Unified gateway:** Access OpenAI, Anthropic, Google Gemini, Mistral, and
  open-weight models through one key and one backend row (or multiple rows for
  per-feature routing).
- **Cost safety:** OpenRouter supports per-key credit limits and the
  `openrouter/free` router for zero-cost smoke tests.

### Step-by-step OpenRouter setup

1. **Create an OpenRouter API key** at `https://openrouter.ai/keys`.
   - Use **one key per environment** (dev, staging, production).
   - Set a **per-key spending limit** so a runaway task or leaked key cannot
     exhaust the account balance.
   - Store the `sk-or-v1-...` key in a password manager / secret vault, never in
     Git.

2. **Add the provider in TYPO3.** Open **AI Foundation > AI Providers** (or
   click **Quick Setup** in the module header) and choose **Add provider**.

3. **Fill in the provider fields (`tx_nst3af_provider`):**

| Field | Recommended value | Notes |
| --- | --- | --- |
| `identifier` | `openrouter-prod` (or `openrouter-dev`) | Unique slug for programmatic references (`AiOptions::$providerIdentifier`). |
| `title` | `OpenRouter (Production)` | Display name shown in backend dropdowns. |
| `adapter_type` | `symfony.openrouter` | Built-in Symfony AI OpenRouter bridge. |
| `endpoint_url` | `https://openrouter.ai/api/v1` | Default resolved by `SymfonyAiPlatformDiscovery`. `SymfonyAiBridgeAdapter::normalizeFactoryBaseUrl()` strips `/v1` when calling Symfony AI factories; `testConnection()` probes `GET <endpoint>/models` with `Authorization: Bearer <key>`. |
| `api_key` | `sk-or-v1-...` | Stored as sodium ciphertext (`enc:v1:`). |
| `model_id` | Vendor-prefixed OpenRouter slug | Examples below. Verify live slugs — `testConnection()` validates `model_id` against OpenRouter's live `/models` response. |
| `embedding_model_id` | Optional | Required if you tick `embeddings`; pick an embedding-capable model slug supported on OpenRouter. |
| `capabilities` | `chat`, `streaming` (defaults) | Tick `vision` explicitly if sending images (e.g., alt-text). Tick `embeddings`, `tts`, or `image_generation` only if the chosen model supports them. |
| `temperature` | `0.7` (default) | Range `0.0`–`2.0`. |
| `system_prompt` | Optional | Provider-level instruction prepended to requests. |
| `is_enabled` | `true` | Soft on/off toggle. |
| `is_default` | `true` on one row | Keep **exactly one** enabled default provider. |
| `priority` | `50` (default) | Ordering hint (`0`–`100`). |
| `be_groups` | Optional | Empty = available to all groups. |
| `privacy_level` | `standard` (default) | **Local log telemetry only** (`standard`, `reduced`, `none`). Does **not** redact data sent to OpenRouter. |
| `pricing_input_per_1m` / `pricing_output_per_1m` / `pricing_currency` / `cost_center` | Optional | Enables local cost tracking and budget reporting. |

### OpenRouter `model_id` choices

Verify exact current slugs against `https://openrouter.ai/models` (or the live
model list returned by **Test connection**):

| Use case | Example `model_id` |
| --- | --- |
| Zero-cost initial smoke test | `openrouter/free` (routes automatically to an available free model; subject to daily free-tier caps) |
| Cost-effective SEO / bulk tasks | `openai/gpt-4o-mini` or `google/gemini-2.5-flash` |
| Balanced content editing / Ask AI Agent | `anthropic/claude-sonnet-4` or `openai/gpt-4o` |

Note: Some models do not support tool calling or vision. For **Ask AI Agent**,
pick a tool-calling model; for image alt-text, pick a vision-capable model and
tick `vision`.

4. **Save and verify.**
   - Click **Test connection**.
   - Expect `Connected (HTTP 200)` with a green status badge.
   - Toggle **Default** on this row if it is the primary provider.

### OpenRouter HTTP status codes

| Status | Meaning / fix |
| --- | --- |
| `401` | Invalid or revoked OpenRouter API key. Re-generate and update the provider row. |
| `402` | Insufficient account credits or exhausted per-key credit cap. Top up or raise the key limit. |
| `403` | Organization/workspace budget cap exhausted or restricted model access. |
| `429` | Rate limit or free-model daily quota reached (for example 50 requests/day on free accounts, higher after credit history). Wait, switch to a paid model, or raise limits. |

### Fallback adapter option for OpenRouter

If a specific OpenRouter model or gateway feature conflicts with the Symfony AI
bridge, create a provider using `nst3af.openai_compatible` (**Custom / Other**)
with Endpoint URL `https://openrouter.ai/api/v1`, your `sk-or-v1-...` key, and
the same vendor-prefixed `model_id`.

## Capabilities reference

| Capability | Purpose | Strict check? |
| --- | --- | --- |
| `chat` | Standard text generation (`complete()`) | `chat` or `completion` allows `complete()` |
| `completion` | Legacy raw completion | Equivalent to `chat` for `complete()` |
| `embeddings` | Vector embeddings (`embed()`) for search/RAG | Set `embedding_model_id` |
| `vision` | Requests including images (alt-text, description) | Image requests blocked without it |
| `streaming` | Streaming chunks (`stream()`) | Streaming blocked without it |
| `tts` | Text-to-speech audio generation | Strictly checked; must be ticked explicitly |
| `image_generation` | Text-to-image generation | Strictly checked; must be ticked explicitly |

## Alternative adapters

| Adapter ID | Service | Default endpoint | Auth probe / notes |
| --- | --- | --- | --- |
| `symfony.openai` | OpenAI | `https://api.openai.com/v1` | Bearer token; default embed `text-embedding-3-small` |
| `symfony.anthropic` | Anthropic Claude | `https://api.anthropic.com/v1` | `x-api-key` + `anthropic-version: 2023-06-01` |
| `symfony.gemini` | Google Gemini | `https://generativelanguage.googleapis.com/v1` | Query param `?key=...`; default embed `gemini-embedding-001` |
| `symfony.mistral` | Mistral AI | `https://api.mistral.ai/v1` | Bearer token; default embed `mistral-embed` (good EU residency option) |
| `symfony.azure` | Azure OpenAI | *(required)* `https://<resource>.openai.azure.com` | `api-key`; `apiVersion` default `2024-10-21`; supports dual chat + embedding deployments |
| `symfony.ollama` | Local Ollama | `http://localhost:11434` | No API key needed; probes `/api/tags`. Inside Docker/DDEV, use `http://host.docker.internal:11434` (or container service URL) |
| `nst3af.openai_compatible` | Custom / Other | *(required)* | Bearer token; DeepSeek, Groq, xAI, LiteLLM, vLLM, or corporate gateways. Requires explicit Endpoint URL + API key |

## Optional: T3Planet Credits vs BYOK

- **Your Own API Keys (BYOK, default):** Prompts and responses go directly
  from your TYPO3 server to the provider you configured (e.g., OpenRouter). No
  T3Planet server is in the AI data path.
- **T3Planet Credits (optional):** Billable calls route through T3Planet using
  your shared credit balance. Configured via classic **Admin Tools > Settings >
  Extension Configuration > `ns_t3af`** (`t3planetCreditsDomain` and
  `t3planetApiToken`).

## Corporate proxy

If outbound HTTPS must pass through a proxy, configure TYPO3's HTTP proxy in
`config/system/additional.php`:

```php
$GLOBALS['TYPO3_CONF_VARS']['HTTP']['proxy'] = 'http://proxy.example.com:8080';
```

## Encryption key portability (DB sync warning)

Because `tx_nst3af_provider.api_key` is encrypted with TYPO3's
`$GLOBALS['TYPO3_CONF_VARS']['SYS']['encryptionKey']` via sodium (`enc:v1:`),
syncing a database from production to staging/DDEV (different `encryptionKey`)
triggers `Cannot decrypt API key for provider "..."`. Re-enter the
environment-specific API key in **AI Foundation > AI Providers** and re-run
**Test connection** (do **not** reuse production keys in dev).
