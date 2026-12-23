---
name: typo3-ext-image-autoresize
description: Audit project image size requirements and install, configure, use, and troubleshoot the TYPO3 Resize Images Automatically extension (causal/image_autoresize, EXT:image_autoresize). Always investigate maximum rendered image dimensions, DPR, crop variants, and special folders before setting max_width, max_height, or max_size. Use for Composer or Extension Manager setup, TYPO3 v12/v13/v14 compatibility, config/image_autoresize.config.php, FlexForm rule sets, format conversion, metadata preservation, imageautoresize:batchresize CLI and Scheduler runs, PSR-14 events, and troubleshooting. Do not use for Fluid template markup alone (typo3-fluid-patterns), favicons and app manifests (typo3-favicon-manifest), OG/SEO meta tags (typo3-meta-info), backend ACL editing (typo3-ext-visual-permissions), or frontend inline editing (typo3-ext-visual-editor).
license: CC-BY-4.0
compatibility: Requires a TYPO3 v12, v13, or v14 project with PHP 8.1-8.6 (ext-exif, ext-json, iptcparse), ImageMagick or GraphicsMagick configured in TYPO3 GFX settings, FAL Local storage, and Composer or the Extension Manager. Follow the target project's DDEV wrappers when present.
---

# TYPO3 Image Autoresize

Install, configure, operate, and troubleshoot `causal/image_autoresize`
(`EXT:image_autoresize`) so oversized image uploads are automatically scaled
down (and optionally converted) without wasting disk space or breaking
editorial layouts. Never configure maximum dimensions blindly: investigate the
project's actual maximum rendered image requirements first, then translate
those findings into `config/image_autoresize.config.php` and targeted rule
sets.

## Workflow

1. **Establish the project baseline and compatibility.** Inspect repository
   instructions, `composer.json`/`composer.lock`, installed TYPO3 (`^12 || ^13
   || ^14`) and PHP (`>=8.1.0 <=8.6.99`) versions, PHP `ext-exif`, `ext-json`,
   and `iptcparse` availability, `$GLOBALS['TYPO3_CONF_VARS']['GFX']`
   (ImageMagick/GraphicsMagick and `imagefile_ext`), FAL storage drivers
   (`Local` only — remote drivers are skipped), whether
   `typo3/cms-extensionmanager` is installed, and CLI wrappers (`ddev` only when
   the project uses DDEV). If `causal/image_autoresize` is already installed,
   inspect `vendor/causal/image_autoresize/` before applying version-specific
   guidance.
   **Complete when:** TYPO3/PHP versions, graphics processor, PHP extensions,
   FAL local storages, Extension Manager presence, and CLI wrapper are verified.

2. **Investigate required maximum image sizes before configuring limits.**
   *Mandatory gate before writing `max_width`, `max_height`, or `max_size`.*
   Read [project image size audit](references/project-image-size-audit.md).
   Scan Fluid templates and Content Blocks (`f:image`, `f:uri.image`, `f:media`,
   `srcset`, `<picture>`, `cropVariant`), TypoScript/Site Sets (`maxW`, `maxH`,
   lightbox, responsive images, `og:image`, extension image caps), TCA and
   Content Block `cropVariants`, CSS/SCSS/Tailwind layout containers and hero
   rules (including DPR factor), and `fileadmin/` folder purpose (editorial vs
   press/print/downloads/templates/logos). Inventory existing oversized files
   read-only where accessible and produce the **Image Size Audit Report** with
   proposed general limits, folder/group rule sets, and exclusions.
   **Complete when:** every proposed `max_width`, `max_height`, `max_size`,
   exception rule set, and excluded folder is backed by inspected project
   evidence (and confirmed with the user if trade-offs exist, such as print vs
   web originals or 1x vs 2x Retina budgets).

3. **Install the extension and write `config/image_autoresize.config.php`.**
   Read [setup and configuration](references/setup-and-configuration.md).
   Install `causal/image_autoresize` (underscore, not hyphen) via Composer or
   the Extension Manager, flush TYPO3 caches, and persist the audited settings
   in `config/image_autoresize.config.php` (never
   `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']`). Respect exact parsing rules:
   FAL `<storageUid>:/<path>/` syntax for `directories`, avoid the `B` suffix
   on `threshold` (it parses to `0`), and treat `max_size` as pixel area
   (`width × height`, decimal `M` megapixels), not file size.
   **Complete when:** the package is installed, caches are cleared, and
   `config/image_autoresize.config.php` validates with PHP syntax checks and
   reflects the audited limits.

4. **Configure rule sets, metadata preservation, and PSR-14 extensibility.**
   Read [rule sets and extensibility](references/rulesets-and-extensibility.md).
   Order FlexForm `rulesets` from most specific to general, leave inherited
   fields empty, and remember that directory-only rule sets cannot repeat a
   directory string identical to general `directories` (it gets stripped via
   `array_diff_key`). Align `keep_metadata`, FAL
   `autoExtractMetadataEnabled()`, and optional `causal/extractor` integration
   with project privacy/EXIF requirements. Use PSR-14 events
   (`ProcessDefaultConfigurationEvent`, `ProcessConfigurationEvent`,
   `ImageResizedEvent`) in the site package when code-level overrides or
   post-processing are needed.
   **Complete when:** rule sets are ordered cleanly without shadowed or
   dropped directory rules, metadata policy matches project requirements, and
   any PSR-14 listeners are registered in `Configuration/Services.yaml`.

5. **Operate on-upload resizing and batch processing safely.** Read
   [batch processing and usage](references/batch-processing-and-usage.md).
   Confirm how uploads, replacements, and format conversions behave for editors
   (including transparent PNG and animated GIF skips, the `<10 KB` savings
   guard, and FAL record renames). Before running
   `imageautoresize:batchresize` against existing assets, confirm backups exist
   and pass **positional arguments** (`defaultDirectories`,
   `excludeDirectories`) — not `--defaultDirectories` / `--excludeDirectories`
   flags — excluding non-editor/template/print directories and noting that
   usergroup-restricted rule sets are skipped in CLI/Scheduler runs.
   **Complete when:** on-upload behavior is documented or tested, and any
   batch command or Scheduler task uses safe positional arguments, exclusions,
   and a verified backup.

6. **Verify and troubleshoot.** Follow
   [verification and troubleshooting](references/verification.md). Execute the
   acceptance checks for installation, config loading, upload resizing, EXIF
   orientation, threshold/savings guards, transparent PNG/animated GIF skips,
   format conversion, rule set precedence, and batch resizing. Diagnose issues
   against the troubleshooting table and report the audit summary, changed
   paths, effective configuration, and any checks that could not run locally.
   **Complete when:** every affected check has runtime evidence or an explicit
   untested limitation.

## Safety

- Never edit `vendor/` or extension source files as a customization mechanism.
- Never guess `max_width`, `max_height`, or `max_size` before completing Step 2;
  oversized-cut limits irreversibly degrade hero banners, crop sources, or
  print/press downloads.
- Before running `imageautoresize:batchresize` on an existing `fileadmin/`
  tree, confirm a current backup exists and explicitly exclude template, logo,
  and archival/print directories — batch resizing overwrites files in place.
- Remember that `image_autoresize` only processes **FAL LocalDriver** storages
  and **never** processes PDFs or SVGs.

## Resources

- [Project image size audit](references/project-image-size-audit.md): mandatory pre-configuration investigation commands, sizing formulas, portrait/landscape rules, and audit report template.
- [Setup and configuration](references/setup-and-configuration.md): prerequisites, Composer/EM install, `config/image_autoresize.config.php` parameter reference, and complete starter file.
- [Rule sets and extensibility](references/rulesets-and-extensibility.md): FlexForm evaluation order, deduplication pitfall, metadata/GDPR handling, PSR-14 events, and TYPO3 v14 notes.
- [Batch processing and usage](references/batch-processing-and-usage.md): upload/replace lifecycle, stats file, `imageautoresize:batchresize` positional CLI arguments, Scheduler setup, and safety checklist.
- [Verification and troubleshooting](references/verification.md): acceptance checks and symptom-based diagnostics.
- [Sources](references/sources.md): primary upstream links and version-drift rules.
- [README](README.md): human overview, example prompts, installation, and validation.
- [Evaluation suite](evals/evals.json): maintainer test scenarios and trigger queries.
