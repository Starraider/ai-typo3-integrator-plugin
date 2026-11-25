# SEO Metadata Guidelines for TYPO3 Pages

Use this reference when drafting or reviewing the eight TYPO3 Page Properties metadata fields produced by `typo3-meta-info`.

## TYPO3 Page Properties Mapping

TYPO3's core `EXT:seo` (`typo3/cms-seo`) and `pages` TCA expose these fields across three tabs in **Page Properties**:

| Order | Output Label | `pages` Column | Backend Tab | Default Frontend Usage |
| --- | --- | --- | --- | --- |
| 1 | Title for search engines | `seo_title` | SEO | HTML `<title>` tag (falls back to `title` if empty) |
| 2 | Description for search engines | `description` | SEO | `<meta name="description">` |
| 3 | Open Graph Title (for Facebook) | `og_title` | Social Media | `<meta property="og:title">` (falls back to `seo_title`/`title`) |
| 4 | Open Graph Description | `og_description` | Social Media | `<meta property="og:description">` |
| 5 | X / Twitter Title | `twitter_title` | Social Media | `<meta name="twitter:title">` (X falls back to `og:title`) |
| 6 | X / Twitter Description | `twitter_description` | Social Media | `<meta name="twitter:description">` (X falls back to `og:description`) |
| 7 | Abstract | `abstract` | Metadata | Internal TYPO3 search (`indexed_search`, `ke_search`, `solr`), teaser lists, menus, RSS; occasionally `<meta name="abstract">` |
| 8 | Meta Keywords | `keywords` | Metadata | Internal TYPO3 search or legacy templates; ignored by Google and Bing for public ranking |

## Pixel Width vs. Character Count

Search engines truncate snippets by rendered pixel width rather than raw character count:

- **Google Title Link:** roughly **600 px** on desktop (~50–60 average characters) and **~500–580 px** on mobile.
- **Google Meta Description:** roughly **920 px** on desktop (~150–160 characters) and **~680 px** on mobile (~115–125 characters).
- Wide characters (`W`, `M`, `G`, `O`, uppercase acronyms, German `Ä`/`Ö`/`Ü`) consume significantly more horizontal width than narrow characters (`i`, `l`, `t`, `f`, `1`).
- Prefer natural mixed case over ALL CAPS in titles and descriptions; ALL CAPS widens glyphs and triggers earlier truncation.

## Field-by-Field Optimization Rules

### 1. Title for search engines (`seo_title`)

- **Length:** **30–60 characters** (sweet spot **50–60 characters**, ≤ ~600 px rendered).
- **Automatic TYPO3 site-name suffix:** Many TYPO3 sites configure `websiteTitle` in `config/sites/<site>/config.yaml` or a custom `PageTitleProvider` / `config.pageTitleFormat` that appends ` - Brand` or ` | Brand` to `seo_title`. Inspect the page's live `<title>` tag:
  - If a suffix such as ` | Acme Corp` (12 chars) is automatically appended, budget `seo_title` to **≤ 48 chars** so the combined `<title>` stays within 60 chars and does not repeat the brand twice.
  - Mention the detected suffix and combined length in your summary so editors know why `seo_title` omits the brand name.
- **Avoiding Google title rewrites (Google Search Central):**
  - Align closely with the page's visible `<h1>` and core topic.
  - Front-load the primary keyword naturally in the first 3–5 words.
  - Avoid boilerplate titles (`Home`, `Products`, `Overview`), duplicate titles across pages, excessive punctuation, or keyword stuffing (`TYPO3 Agency | Best TYPO3 Agency | Cheap TYPO3`).
  - Use a clean separator (`–`, `-`, or `:`) rather than stacked pipes (`|`).

### 2. Description for search engines (`description`)

- **Length:** **120–160 characters** (sweet spot **140–155 characters**, ≤ ~920 px desktop).
- **Mobile 120-character rule:** Put the core benefit, answer, or value proposition inside the **first 120 characters** so mobile SERP truncation never cuts off the main point.
- **CTR & rewrite resistance:**
  - Meta descriptions do not directly determine rankings, but they drive Click-Through Rate (CTR) and reduce Google snippet rewrites when they directly match user search intent.
  - Use active voice, specific facts from the page (what it covers, who it helps, concrete outcomes), and a subtle, natural call to action where appropriate.
  - Include the primary keyword and one related term naturally—never list keywords or use generic site-wide boilerplate.
  - Avoid raw double quotes (`"`) inside descriptions if templates do not reliably escape attributes, or ensure clean plain text.

### 3. Open Graph Title (for Facebook) (`og_title`)

- **Length:** **30–65 characters** (sweet spot **40–60 characters**; Facebook truncates around ~88 chars, LinkedIn and messaging apps around ~65–70 chars).
- **Social focus:** Write for passive scrollers in Facebook, LinkedIn, Slack, WhatsApp, and Discord feeds—slightly more conversational, curiosity- or benefit-driven than a search query title.
- **No brand suffix:** Social cards display the domain or `og:site_name` alongside the card, so repeating `| Brand Name` wastes headline space.

### 4. Open Graph Description (`og_description`)

- **Length:** **65–200 characters** (sweet spot **110–160 characters**; compact mobile feeds often truncate around 110–160 chars, while larger cards show up to ~200–300 chars).
- **Social focus:** Write 1–2 engaging, natural sentences that expand on `og_title` without repeating it word-for-word. Highlight why the link is worth reading or sharing right now.

### 5. X / Twitter Title (`twitter_title`)

- **Length:** **30–65 characters** (sweet spot **40–60 characters**; X enforces a hard **70-character** limit).
- **Feed fit:** Keep it crisp, scannable, and direct for fast-moving timelines. Omit brand suffixes, clickbait exaggeration, and hashtag clutter (hashtags belong in the post text, not card titles).

### 6. X / Twitter Description (`twitter_description`)

- **Length:** **70–160 characters** (sweet spot **120–155 characters**; X enforces a hard **200-character** limit).
- **Feed fit:** Pair a concrete takeaway or sharp hook with `twitter_title`. Avoid duplicating `twitter_title` verbatim or stuffing hashtags/URLs inside the description.

### 7. Abstract (`abstract`)

- **Length:** **100–250 characters** (sweet spot **140–200 characters**).
- **Role in TYPO3:** Unlike `description` (which sells the click in search results), TYPO3's `abstract` field typically feeds:
  - Internal site search snippets (`indexed_search`, `ke_search`, `solr`)
  - Page teaser cards, subpage menus (`MenuProcessor`), and RSS/Atom feeds
  - Editorial summaries in backend lists
- **Writing style:** Write 1–2 neutral, self-contained, factual sentences summarizing what the page contains. Avoid promotional CTAs like "Click here" or "Learn more now" that look awkward inside an internal teaser card or search result excerpt.

### 8. Meta Keywords (`keywords`)

- **Length & count:** **5–8 comma-and-space-separated** keywords or short phrases; **40–180 characters** total (hard database/editorial ceiling **≤ 255 characters**).
- **Ordering & hygiene:**
  - Start with the primary target keyword, followed by secondary terms and natural long-tail or semantic phrases grounded in the page.
  - Use clean comma + space formatting (`primary keyword, secondary phrase, related topic`).
  - No duplicates (case-insensitive), no trailing comma, no keyword stuffing, and no terms unsupported by the page content.
- **Honest SEO context:** Google and Bing ignore `<meta name="keywords">` for public search ranking. Keep the field focused and accurate because TYPO3 internal search (`indexed_search`, `solr`, `ke_search`), content tagging, or legacy templates may still consume it.

## Multi-Language & Localization Rules

When generating metadata in a requested language—especially when the requested language differs from the source page's language:

1. **Adapt keywords to native search behavior.** Use the terms real users search in that language rather than literal translations (for example, in German, consider standard compounds and local search phrasing such as `Barrierefreiheit` vs. `Accessibility`, or `Datenschutz` vs. `Privacy`).
2. **Match audience register.** Respect language conventions such as German formal `Sie` vs. informal `du` based on the site's tone (default to the tone evidenced by the source brand/page, or formal `Sie` for B2B/institutional German sites when no tone signal exists).
3. **Watch character expansion.** German, French, and Spanish translations often expand 15–30% compared to English. Tighten phrasing naturally instead of letting lengths spill past maximums; avoid breaking German compound words awkwardly.
4. **Keep consistent language across all eight fields.** Every field—including `Abstract` and `Meta Keywords`—must be in the requested language, retaining only untranslated proper nouns, product names, or standard technical terms used by native searchers.

## Content Inspection & Edge Cases

- **Thin or visual-only pages:** If a page has minimal copy (for example a portfolio gallery or landing hero), ground the metadata strictly in the headings, labels, navigation context, and visible text; flag the thin-content limitation instead of inventing services or claims.
- **Single-Page Applications / JS-rendered pages:** If a raw HTTP fetch returns an empty app container (`<div id="app"></div>`) without visible text, use a rendered page inspection tool if available, or ask the user for the rendered text/HTML.
- **Unreachable, localhost, intranet, login-gated, or CAPTCHA-blocked URLs:** Never guess content from the URL path. Explain why the URL could not be inspected and ask the user to paste the page content, draft copy, or exported HTML.
- **Existing metadata audit:** When the page already defines `<title>`, `description`, or social tags, compare them briefly against the new draft in the summary if helpful (for example noting that an existing title was truncated or duplicated across pages).
