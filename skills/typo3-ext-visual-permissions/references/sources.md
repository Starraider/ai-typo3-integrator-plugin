# Sources and version discipline

Research date: **2026-12-23**.

## Primary sources

- [wazum/visual-permissions GitHub repository](https://github.com/wazum/visual-permissions) — source code, `composer.json`, `ext_emconf.php`, `ext_localconf.php`, `ext_conf_template.txt`, `Configuration/Backend/AjaxRoutes.php`, `Configuration/RequestMiddlewares.php`, `CONTRACT.md`, `CHANGELOG.md`, and `Resources/Private/Language/locallang.xlf` (verified at `0.3.1` alpha).
- [wazum/visual-permissions README](https://github.com/wazum/visual-permissions/blob/main/README.md) — feature overview, installation, toolbar shortcuts, and extension settings.
- [wazum/visual-permissions Getting Started guide](https://github.com/wazum/visual-permissions/blob/main/Documentation/Getting-started.md) — step-by-step walk-through of two-sided cards, **Allow fields**, field cards, mounts, and **View as**.
- [TYPO3 News: Visual Permissions — Manage TYPO3 Permissions Where They Apply](https://news.typo3.com/article/visual-permissions-manage-typo3-permissions-where-they-apply) — background on the TYPO3 Community Budget-funded extension and problem statement.
- [TYPO3 Extension Repository: `wazum/visual-permissions`](https://extensions.typo3.org/package/wazum/visual-permissions) — package listing reference.

## Version-drift rules

- Treat the installed `vendor/wazum/visual-permissions/` package (or local path
  repository) as the source of truth for exact PHP classes, AJAX routes,
  `ext_conf_template.txt` options, UI labels, and TYPO3 constraints.
- Because the extension is in `alpha` (`0.3.1` at research time), UI labels,
  button names (for example **Allow fields** replacing `"Assign permissions"` in
  `0.3.0`), and compatibility ranges may change quickly in subsequent releases.
- Reconcile settings and troubleshooting steps against the project's locked
  version in `composer.lock` rather than assuming `main` branch behavior.
