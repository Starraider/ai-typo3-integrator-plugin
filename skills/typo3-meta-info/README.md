# TYPO3 Meta Info

Generate SEO- and social-optimized metadata for a TYPO3 page from its URL or content, in the requested language, obeying recommended minimum and maximum lengths and formatted for effortless copy and paste into TYPO3 Page Properties.

## What this skill solves

Writing complete, well-sized metadata across TYPO3's SEO, Social Media, and Metadata tabs is repetitive and error-prone: titles get truncated in Google SERPs when an automatic site suffix is overlooked, mobile search descriptions cut off past 120 characters, social cards repeat search boilerplate, and manual character counting drifts. This skill inspects the actual page content, extracts grounded keywords, and produces all eight fields in the exact TYPO3 editing order with verified lengths.

## Use when

- Generating SEO, Open Graph, X / Twitter, Abstract, and Meta Keywords metadata for a live TYPO3 URL or draft page.
- Optimizing existing TYPO3 Page Properties (`seo_title`, `description`, `og_title`, `og_description`, `twitter_title`, `twitter_description`, `abstract`, `keywords`) for better search visibility and click-through rate.
- Localizing page metadata into a requested language (for example English, German, or French) using native search terms rather than literal translation.

This skill does not generate schema.org JSON-LD (`typo3-rich-snippets`), configure XML sitemaps (`typo3-xml-sitemap`), or edit TYPO3 database records directly. The runtime workflow is in [SKILL.md](SKILL.md).

## Expected outputs

- A concise **Content & Keyword Analysis** (subject matter, search intent, output language, primary and secondary keywords, and any detected automatic TYPO3 site-name title suffix).
- All eight metadata fields in exact order—**Title for search engines**, **Description for search engines**, **Open Graph Title (for Facebook)**, **Open Graph Description**, **X / Twitter Title**, **X / Twitter Description**, **Abstract**, and **Meta Keywords**—each within its recommended min–max bounds and placed in its own clean fenced `text` block ready for one-click copy and paste into TYPO3.

## Context requirements

Provide a reachable page URL (public or accessible in the current environment) or paste the page's HTML/text copy, plus the desired output language if different from the page's own language. If the URL is login-gated, local/unreachable, or behind a CAPTCHA, the skill stops and asks for the page text instead of guessing. Python 3 is optional for deterministic length validation via `scripts/check_meta_lengths.py`.

## Installation

This skill is a portable Agent Skill inside `ai-typo3-integrator-plugin` and is discovered at `skills/typo3-meta-info/SKILL.md` by compatible plugin clients. Follow the repository's [plugin installation guide](../../plugin-installation.md) or [individual skill installation guide](../../skill-installation.md). Copy the complete `typo3-meta-info/` directory—including `references/` and `scripts/`—when installing individually. No client-specific metadata or MCP server is required.

## Example prompts

- "Generate SEO-optimized TYPO3 metadata in German for https://example.com/typo3-agentur/."
- "Inspect https://example.com/en/services/accessibility-audit and create all eight TYPO3 Page Properties metadata fields in English, ready to copy and paste."
- "Here is the draft copy for our upcoming product page (not published yet). Write TYPO3 SEO, Open Graph, X/Twitter, Abstract, and Meta Keywords fields in French."
- "Audit the existing title and meta tags on https://example.com/blog/typo3-v14-upgrade and draft improved TYPO3 metadata in English, accounting for our automatic ' | Acme' title suffix."

## Validation

Validate the skill structure and enclosing plugin from the repository root:

```bash
/path/to/new-skill/scripts/validate-skill.sh skills/typo3-meta-info --strict-portable
skills-ref validate skills/typo3-meta-info
python3 /path/to/agent-plugin-builder/scripts/validate_agent_plugin.py . --strict
```

To verify generated metadata lengths, field order, pixel-width estimates, and keyword hygiene deterministically:

```bash
python3 skills/typo3-meta-info/scripts/check_meta_lengths.py --help
```

Maintainer evaluation scenarios are stored in [evals/evals.json](evals/evals.json).

## Related skills

- [`typo3-rich-snippets`](../typo3-rich-snippets/README.md): schema.org JSON-LD structured data for TYPO3 pages.
- [`typo3-xml-sitemap`](../typo3-xml-sitemap/README.md): EXT:seo XML sitemap setup and speaking URL integration.
- [`typo3-route-enhancers`](../typo3-route-enhancers/README.md): speaking URLs and Extbase route enhancers.

## License

Licensed under [CC BY 4.0](../../LICENSE).
