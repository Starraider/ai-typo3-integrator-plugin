# TYPO3 Image Autoresize Extension

This skill guides auditing project image size requirements and installing,
configuring, operating, and troubleshooting the TYPO3 Resize Images
Automatically extension (`causal/image_autoresize`, `EXT:image_autoresize`).

## What this skill solves

It enforces an evidence-based **project image size audit before setting
limits**, preventing destructive guesswork that degrades hero banners, crop
variants, or print downloads. It also captures the exact upstream behavior of
`causal/image_autoresize` `2.5.5`, preventing common mistakes such as installing
`causal/image-autoresize` (hyphen instead of underscore), placing config in
`$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']` instead of
`config/image_autoresize.config.php`, using the broken `'B'` suffix on
`threshold`, treating `max_size` as file size instead of pixel area, losing
directory-only rule sets to deduplication, or passing `--defaultDirectories`
flags instead of positional arguments to `imageautoresize:batchresize`.

## Use when

- Auditing a TYPO3 project's Fluid templates, TypoScript, Site Sets,
  `cropVariants`, CSS/SCSS/Tailwind containers, and `fileadmin/` folders to
  determine safe maximum upload dimensions.
- Installing or configuring `causal/image_autoresize` in a TYPO3 v12, v13, or
  v14 project (with or without `typo3/cms-extensionmanager`).
- Writing or reviewing `config/image_autoresize.config.php`, FlexForm
  `rulesets`, format `conversion_mapping`, or metadata/EXIF privacy settings.
- Extending configuration or post-resize behavior with PSR-14 events
  (`ProcessDefaultConfigurationEvent`, `ProcessConfigurationEvent`,
  `ImageResizedEvent`).
- Running `imageautoresize:batchresize` on CLI or Scheduler, or troubleshooting
  skipped images, portrait over-shrinking, transparent PNGs, animated GIFs, or
  ImageMagick/GraphicsMagick errors.

This skill does not cover standalone Fluid image/template markup
(`typo3-fluid-patterns`), favicons and app manifests
(`typo3-favicon-manifest`), SEO/OG meta tags (`typo3-meta-info`), backend ACL
editing (`typo3-ext-visual-permissions`), or frontend inline editing
(`typo3-ext-visual-editor`). The runtime workflow is in [SKILL.md](SKILL.md).

## Expected outputs

- Baseline compatibility report (TYPO3 v12–v14, PHP 8.1–8.6, `ext-exif`,
  `ext-json`, `iptcparse`, IM/GM, FAL `Local` storage, DDEV wrapper).
- An evidence-backed **Image Size Audit Report** proposing general limits,
  rule sets, and excluded folders before modifying configuration.
- Valid `config/image_autoresize.config.php` with audited dimensions,
  `threshold`, `max_size` (pixel area), `conversion_mapping`, metadata policy,
  and properly ordered FlexForm `rulesets`.
- Optional PSR-14 event listener scaffolding in the site package.
- Safe `imageautoresize:batchresize` commands (positional arguments, explicit
  exclusions, backup checklist) or Scheduler instructions, plus verification
  and troubleshooting evidence.

## Context requirements

Provide access to the target TYPO3 project, `composer.json`/`composer.lock`,
site-package templates/TypoScript/TCA/CSS, and (for runtime checks) a TYPO3
v12, v13, or v14 environment with PHP 8.1–8.6, `ext-exif`, `ext-json`,
`iptcparse`, ImageMagick or GraphicsMagick, and FAL Local storage. DDEV
wrappers are used only when the project uses DDEV. This repository ships skill
documentation, not a running TYPO3 instance.

## Installation

This skill is a portable Agent Skill inside `ai-typo3-integrator-plugin`,
located at `skills/typo3-ext-image-autoresize/SKILL.md`. Follow the
repository's [plugin installation guide](../../plugin-installation.md) or
[individual skill installation guide](../../skill-installation.md). When
installing separately, copy the entire skill directory including `references/`.
It requires no client-specific metadata or MCP server.

## Example prompts

- "Install `causal/image_autoresize` in our TYPO3 v14 DDEV project, but first audit our Fluid templates, TypoScript, cropVariants, and CSS to determine what maximum image sizes we actually need."
- "Create a `config/image_autoresize.config.php` for our site with `2560×2560` web defaults, `6M` pixel area cap, a `1:/press/` rule set allowing `4000×4000` with preserved metadata, and BMP/TIFF-to-JPG conversion."
- "We have thousands of legacy photos in `fileadmin/` from FTP uploads. Show me how to safely run `imageautoresize:batchresize` via CLI and Scheduler while excluding `1:/templates/`, `1:/logos/`, and `1:/press/`."
- "Images are still not resizing in our TYPO3 project: we put settings in `config/system/settings.php`, set `threshold` to `'400B'`, and `--excludeDirectories` fails on the CLI. Help diagnose and fix everything."
- "Write a TYPO3 PSR-14 event listener using `ProcessConfigurationEvent` or `ImageResizedEvent` in our site package to customize `image_autoresize` per environment."

## Validation

From the plugin root, with the authoring tools installed:

```bash
/path/to/new-skill/scripts/validate-skill.sh skills/typo3-ext-image-autoresize --strict-portable
skills-ref validate skills/typo3-ext-image-autoresize
python3 /path/to/agent-plugin-builder/scripts/validate_agent_plugin.py . --strict
```

Maintainer test cases and trigger queries live in
[evals/evals.json](evals/evals.json). Acceptance checks and symptom-based
diagnostics are in [references/verification.md](references/verification.md).
Primary upstream references and version-drift notes are in
[references/sources.md](references/sources.md).

## Related skills

- `typo3-fluid-patterns`: Fluid templates, responsive markup, and `f:image` patterns audited in Step 2.
- `typo3-content-blocks`: Content Block `cropVariants` and asset fields inspected during the audit.
- `typo3-sitepackage`: site-package location for PSR-14 event listeners and `Services.yaml`.
- `typo3-meta-info`: Open Graph and social image dimensions (`1200×630`) considered during the audit.
- `typo3-favicon-manifest`: favicons and app icons (out of scope for `image_autoresize`).

## License

Original skill documentation is licensed under CC-BY-4.0; see
[LICENSE](../../LICENSE). Upstream `causal/image_autoresize` is licensed under
GPL-2.0-or-later; this skill does not vendor its PHP, TCA, FlexForm, or
template files.
