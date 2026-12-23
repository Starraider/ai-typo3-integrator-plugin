# Modules and governance

All modules live under **AI Foundation** (`t3af` / `t3af_dashboard`) in the
TYPO3 backend sidebar.

## Dashboard (`AI Foundation > Dashboard`)

Daily health overview: provider status indicators, default model, recent
requests, token volume, and cost trends.

- **Green:** Provider tested and healthy.
- **Yellow:** Not tested recently — run **Test connection**.
- **Red:** Connection failed — inspect key, model ID, outbound HTTPS, and **AI Logs**.

Chart.js analytics require optional `typo3/cms-dashboard`.

## AI Context (`AI Foundation > AI Context`)

Multi-profile brand voice engine injected into AI requests at runtime.

- Store company name, industry, target audience, brand voice, key messages,
  SEO keywords, forbidden words, compliance notes, and language style (for
  example German formal *Sie* vs concise English).
- Supports multiple profiles (useful for agencies/multi-site) and URL
  auto-research.
- Extracting text from uploaded PDF/DOCX brand documents requires optional
  `smalot/pdfparser` and `phpoffice/phpword`.

## AI Features (`AI Foundation > AI Features`)

Assigns per-task provider overrides (for example cheap/fast model for SEO meta
generation, stronger model for Pages/Content/Translation).

**Provider resolution order:**

1. Provider chosen interactively in the UI modal (if selected)
2. **Feature default** configured in **AI Features**
3. **Global default** provider in **AI Providers**

Notes:

- Feature cards appear only for installed child extensions (for example T3AI,
  T3AC, T3AS, T3AA). Leave feature defaults empty to inherit the global
  default.
- The **AI Agent** card in **AI Features** configures per-turn limits,
  conversation retention, and the conversation list.

## AI Prompts (`AI Foundation > AI Prompts`)

Central editable prompt catalog for connected extensions.

- Use **Reset to default** if prompt edits degrade results.
- Keep **AI Context** for *who you are* (brand voice) and **AI Prompts** for
  *what to do* (format, length, tone, exclusions).
- With no prompt-enabled child extension installed, this module has little
  effect.

## AI Permissions (`AI Foundation > AI Permissions`)

Admin-only 5-step guided wizard for safe delegated AI access:

1. **Modules** — AI Foundation tabs and child extension modules.
2. **Features** — Fine-grained capability/feature flags.
3. **Records** — Read vs read/write access on catalog records (providers,
   prompts, context profiles, logs).
4. **Limits** — Monthly credit caps, daily request caps, bulk/page batch
   limits, workspace enforcement, audit options.
5. **Review** — Preview merged `be_groups` values, then apply and flush caches.

**How it stores permissions:** Merges only AI-managed keys into standard
`be_groups` columns (`groupMods`, `custom_options`, `tables_select`,
`tables_modify`). Unrelated TYPO3 permissions stay intact.

**Custom permission option namespaces (`ext_localconf.php`):**

- `nst3af`: `capability_chat`, `capability_streaming`,
  `capability_embeddings`, `capability_vision`, `capability_completion`,
  `capability_tts`, `capability_image_generation`, `agent_enabled`
- `nst3af_tab`: `providers`, `ai_context`, `mcp_server`, `mcp_tools`,
  `ai_features`, `ai_usage`, `ai_prompts`, `ai_logs`, `ai_label`,
  `scheduler_cli`
- `T3Ai`: dynamically populated by child extensions
- `nst3af_ailabel`: `confirm`, `bulk`, `clear`, `folder_defaults`, `run_audit`

When no `nst3af:*` option is granted to any group, capability gating stays
permissive. Once assigned, non-admins are restricted to granted tabs/actions.

**Permission Matrix legend:** `Use / Read / On` (allowed), `Mgr`
(manage/read+write), `—` (not configured/off).

## Ask AI Agent

Page-scoped in-backend AI assistant working on the currently selected page.

- **Open:** top bar **Ask AI Agent** button or `Ctrl+Shift+K` (Windows/Linux) /
  `Cmd+Shift+K` (macOS).
- **Prerequisites:**
  1. Enabled provider that supports **tool calling**.
  2. Access: admins always have access; editors need **AI Agent access**
     (`nst3af:agent_enabled`).
  3. Normal TYPO3 permissions for the pages/records being edited.
- **Safety flow:**
  - Read tools run immediately.
  - Every write shows a card marked **Preview — nothing changed yet**.
  - Nothing persists until clicking **Apply** (**Cancel** discards; **Undo**
    reverts where supported).
  - **Delete** requires two clicks and cannot be undone.
  - Changes save to the **selected workspace** (Live = immediately public;
    draft = stays unpublished until published).
- **Admin tabs** (`AI Foundation > AI Agent`): Overview, Severity policy,
  Governance, Audit, Demand signals.

## AI Label (EU AI Act Art. 50)

> **Important:** AI Label provides **technical tooling** (coverage scores,
> review lists, visitor badges, IPTC/JSON-LD marking, evidence export). It does
> **not** certify legal compliance.

Tabs under **AI Foundation > AI Label**: **Overview**, **Media**, **Texts**,
and **Settings** (stored in `tx_nst3af_extension_setting`).

### Frontend TypoScript prerequisite

Visitor badges will **not** render until frontend TypoScript is included:

- **TYPO3 v13.4+ Site Set:** add `nitsan/ns-t3af-label` to your set's
  `dependencies` **and** `@import`
  `EXT:ns_t3af/Configuration/TypoScript/setup.typoscript` (listing the
  dependency alone does not load TypoScript).
- **Classic templates:** include static template **AI Foundation labels** under
  **Web > Template**.

Flush caches after changing Site Sets or TypoScript.

### Activation rules: Media vs Text

Setting **Matter of public interest = Yes** alone does **not** display a label.

| Rule | Media (`sys_file_metadata`) | Text (`pages`, `tt_content`, extra tables) |
| --- | --- | --- |
| Frontend TypoScript / Site Set | Required | Required |
| AI involvement (`AI generated` / `AI modified`) | Required (or `Always`) | Required |
| Matter of public interest = `Yes` | Not used | **Required gate** (`No` = hidden) |
| **Confirm** button | **Required** (unconfirmed never shows) | Required for deliberate disclosure |
| Named human reviewer | Does **not** hide label (Art. 50(4)) | **Suppresses** label when name is set (checked without name = incomplete) |
| Check drawer preview | Recommended before live check | Recommended before live check |

Custom templates can render badges with ViewHelpers (`<ail:label record="{data}" />`,
`<ail:label file="{image}" />`, `<ail:recordState>`, `<ail:fileState>`) or the
`nst3af-label` DataProcessor.

`EXTCONF` keys in `ext_localconf.php` (customize in `config/system/additional.php`):

- `$GLOBALS['TYPO3_CONF_VARS']['EXTCONF']['ns_t3af']['ailabelHoldList']` (default `['public_interest_text']`)
- `$GLOBALS['TYPO3_CONF_VARS']['EXTCONF']['ns_t3af']['ailabelAutoConfirmSources']` (default `[]`)
- `$GLOBALS['TYPO3_CONF_VARS']['EXTCONF']['ns_t3af']['ailabelFolderDefaults']` (default `[]`)

Extra record tables added under **AI Label > Settings** require running
**Maintenance > Analyze Database Structure** after saving.

## AI Usage, AI Logs, and privacy

- **AI Usage:** request count, input/output tokens, slicing by extension,
  feature, and period.
- **AI Logs:** per-request timestamp, user, extension, feature, provider,
  model, tokens, success/failure (default 90-day retention).
- **Local privacy:** local logs never store prompt or response text. Provider
  `privacy_level` and UserTSconfig `nst3af.privacyLevel` control **local
  telemetry only** — they do **not** strip or block content sent to the LLM
  provider.
- **Optional OpenAI org charts:** set `openai_admin_api_key` (not the chat key)
  in AI Foundation extension settings.
- **HTTP Basic Auth helper:** `basicAuthEnabled`, `basicAuthUsername`,
  `basicAuthPassword` for fetching protected URLs.
