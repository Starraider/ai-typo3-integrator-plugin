# Sources and version discipline

Research date: **2026-12-23**.

## Primary sources

- [Official documentation (`docs.typo3.org`)](https://docs.typo3.org/p/causal/image_autoresize/main/en-us/Introduction/Index.html) — overview, installation, general settings, options, rule sets, batch processing, user manual, developer manual, and changelog.
- [TYPO3 Extension Repository (`image_autoresize`)](https://extensions.typo3.org/extension/image_autoresize) — package metadata, compatibility summary, and release history.
- [GitHub repository (`xperseguers/t3ext-image_autoresize`)](https://github.com/xperseguers/t3ext-image_autoresize) — source code inspected at `master` / `2.5.5`:
  - `composer.json`, `ext_localconf.php`, `Configuration/Services.php`
  - `Configuration/FlexForms/Rulesets.xml`
  - `Resources/Private/image_autoresize.config.php.sample`
  - `Classes/Controller/ConfigurationController.php`
  - `Classes/Service/ImageResizer.php`
  - `Classes/Command/BatchResize.php`
  - `Classes/EventListener/CoreResourceStorageEventListener.php`
  - `Classes/EventListener/ExtensionManagerEventListener.php`
  - `Classes/Utility/FAL.php`, `Classes/Tca/Graphics.php`
  - `Classes/Event/ImageResizedEvent.php`, `Classes/Event/ProcessConfigurationEvent.php`, `Classes/Event/ProcessDefaultConfigurationEvent.php`

## Version-drift rules

- Treat the installed `vendor/causal/image_autoresize/` package in the target
  project as the source of truth for exact defaults, CLI signature, FlexForm
  fields, PSR-14 events, and TYPO3 constraints.
- Note that upstream RST docs diverge from code on at least two points in
  `2.5.5`:
  - `BatchResize.php` accepts **positional arguments** (`defaultDirectories`,
    `excludeDirectories`), not `--defaultDirectories` / `--excludeDirectories`
    options.
  - `ImageResizer::expandValuesInRuleset()` multiplies the `'B'` suffix on
    `threshold` by `0`, so plain integer bytes, `K`, or `M` must be used.
- Re-check those items whenever upgrading past `2.5.5`.
