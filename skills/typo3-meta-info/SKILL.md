---
name: typo3-meta-info
description: Generate SEO- and social-optimized TYPO3 page metadata for a given URL or page content in the requested language. Inspects the page to determine its subject matter and primary search keywords, then outputs copy-paste-ready values within recommended length limits in exact TYPO3 order (Title for search engines, Description for search engines, Open Graph Title, Open Graph Description, X / Twitter Title, X / Twitter Description, Abstract, Meta Keywords). Use when drafting or optimizing TYPO3 Page Properties SEO, Social Media, and Metadata fields; use typo3-rich-snippets for schema.org JSON-LD or typo3-xml-sitemap for sitemaps.
license: CC-BY-4.0
compatibility: Requires access to the target URL or user-provided page HTML/text. Python 3 is optional for deterministic length validation with scripts/check_meta_lengths.py.
---

# TYPO3 Meta Info

## Outcome

Inspect the target URL or provided page content, determine its subject matter and primary search keywords, and produce SEO- and social-optimized metadata in the requested language for all eight TYPO3 Page Properties fields in exact order, verified against min–max length limits, and formatted for one-click copy and paste.

## Field Order and Length Targets

Always produce all eight fields in this exact order:

| # | Output Label | TYPO3 Field | Min–Max | Sweet Spot & Focus |
| --- | --- | --- | --- | --- |
| 1 | Title for search engines | `seo_title` | 30–60 chars (≤ ~600 px) | 50–60 chars; front-load primary keyword; align with `<h1>`; budget for automatic site suffix |
| 2 | Description for search engines | `description` | 120–160 chars (≤ ~920 px) | 140–155 chars; core value/CTA in first 120 chars for mobile |
| 3 | Open Graph Title (for Facebook) | `og_title` | 30–65 chars | 40–60 chars; engaging social headline without redundant brand suffix |
| 4 | Open Graph Description | `og_description` | 65–200 chars | 110–160 chars; 1–2 crisp sentences for Facebook, LinkedIn, and chats |
| 5 | X / Twitter Title | `twitter_title` | 30–65 chars | 40–60 chars (hard cap 70); punchy headline without hashtag clutter |
| 6 | X / Twitter Description | `twitter_description` | 70–160 chars | 120–155 chars (hard cap 200); concise hook complementing the X title |
| 7 | Abstract | `abstract` | 100–250 chars | 140–200 chars; neutral factual summary for TYPO3 internal search and teasers |
| 8 | Meta Keywords | `keywords` | 5–8 unique comma-separated phrases; 40–180 chars (max 255) | Primary keyword first, then secondary/long-tail terms from page content |

## Workflow

1. **Inspect the URL or page content.** Read the live URL's rendered copy, HTML `<title>`, `<h1>`–`<h3>` headings, `<html lang>`, canonical URL, and existing meta/OG/Twitter tags—or inspect user-supplied HTML, Markdown, or draft text directly.

   If the URL is unreachable, login-gated, behind a CAPTCHA/anti-bot wall, or renders an empty shell without readable copy, stop and ask the user for the page text or HTML. Never guess content from the URL slug.

   Check whether the live `<title>` appends an automatic TYPO3 site suffix (such as ` - Brand` or ` | Brand` from `websiteTitle` or a title provider). Use the user's requested output language; if unspecified, use the page's primary language and state it.

   Completion: page topic, headings, output language, and any automatic title suffix are verified from actual content, or the user has been asked for unreadable content.

2. **Analyze subject matter, intent, and keywords.** Read [references/seo-metadata-guidelines.md](references/seo-metadata-guidelines.md) for anti-rewrite practices, pixel-width rules, social copywriting, multi-language localization, and TYPO3 `EXT:seo` behavior.

   Identify the core topic, search intent (informational, commercial, transactional, or navigational), 1 primary keyword, and 4–7 secondary/long-tail keywords grounded in the page and adapted to native search phrasing in the target language.

   Completion: topic, search intent, output language, and content-grounded target keywords are established.

3. **Draft all eight fields in exact order.** Write natural copy in the requested language grounded strictly in inspected page facts:
   - Align `Title for search engines` with `<h1>` and front-load the primary keyword; when an automatic site suffix is detected, keep `seo_title + suffix` within 60 chars (~600 px).
   - Put the core proposition or CTA inside the first 120 chars of `Description for search engines` for mobile visibility.
   - Tailor Open Graph and X / Twitter fields for social feeds without redundant brand suffixes or verbatim title repetition.
   - Keep `Abstract` factual and self-contained for TYPO3 internal search (`indexed_search`, `ke_search`, `solr`) and teasers rather than ad copy.
   - Format `Meta Keywords` as 5–8 deduplicated, comma-and-space-separated phrases ordered from primary to secondary.

   Completion: all eight fields exist in exact order, match the target language, fit their channel roles, and invent no unsupported claims.

4. **Verify lengths and formatting.** Run the bundled validator when Python 3 is available:

   ```bash
   python3 scripts/check_meta_lengths.py --file /path/to/meta.json
   ```

   Pass `--site-suffix " - Brand"` whenever TYPO3 appends a site suffix automatically. Revise any field failing min–max bounds, desktop pixel-width estimates, keyword counts, duplicate checks, or copy-paste hygiene (no outer quotes, extra whitespace, or title newlines). If Python 3 is unavailable, count characters explicitly and state that automated script validation was not run.

   Completion: all eight fields pass exact order, min–max length limits, and keyword hygiene checks.

5. **Deliver copy-and-paste output.** Present a brief **Content & Keyword Analysis** (source URL, output language, search intent, primary/secondary keywords, and any title-suffix note), followed by all eight fields in **exact order**. Place each field's label, TYPO3 column name, and verified character count in the heading, and put **only** the clean raw value inside its own fenced `text` code block:

   ````markdown
   ### 1. Title for search engines (`seo_title` — 54 chars, target 30–60)

   ```text
   Your clean copy-pasteable title without quotes
   ```
   ````

   Close with a brief note that major search engines such as Google ignore `<meta name="keywords">` for public ranking, while TYPO3 internal search or legacy integrations may use it.

   Completion: all eight fields appear in exact order inside individual clean fenced `text` blocks with verified character counts.

## Safety and Accuracy Boundaries

- Never guess metadata for unreachable, login-gated, paywalled, or CAPTCHA-blocked URLs; never bypass access controls or anti-bot gates.
- Never fabricate prices, certifications, locations, ratings, dates, or claims absent from the inspected content.
- Do not edit TYPO3 database records, TypoScript, TCA, or templates unless explicitly requested.

## Related Resources

- SEO, social card, multi-language, and TYPO3 `EXT:seo` reference: [references/seo-metadata-guidelines.md](references/seo-metadata-guidelines.md)
- Deterministic length and format validator: [scripts/check_meta_lengths.py](scripts/check_meta_lengths.py) (`python3 scripts/check_meta_lengths.py --help`)
- Adjacent skills: `typo3-rich-snippets` (schema.org JSON-LD), `typo3-xml-sitemap` (EXT:seo XML sitemaps)
