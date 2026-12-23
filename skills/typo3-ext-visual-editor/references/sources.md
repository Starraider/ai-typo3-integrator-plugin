# Sources and version discipline

Research date: **2026-12-23**.

## Primary sources

- [FriendsOfTYPO3/visual_editor README](https://github.com/FriendsOfTYPO3/visual_editor/blob/main/README.md) — installation, configuration, template integration, editor tips, CSS `--ve-*` customization, and PSR-14 event.
- [FriendsOfTYPO3/visual_editor `composer.json`](https://github.com/FriendsOfTYPO3/visual_editor/blob/main/composer.json) — package name, TYPO3/PHP version constraints, PSR-4 namespace, license, and suggested `wapplersystems/multisite-belogin`.
- [TYPO3 Extension Repository: `visual_editor`](https://extensions.typo3.org/extension/visual_editor) — extension overview, compatibility, and release details.
- [TYPO3 News: CMS World Premiere — Side-by-Side Multilingual Frontend Editing](https://news.typo3.com/article/cms-world-premiere-side-by-side-multilingual-frontend-editing) — `visual_editor` 1.8.0 side-by-side multilingual editing workflow (published 2026-07-21).
- [TYPO3 Core Fluid ViewHelper `<f:render.text>`](https://docs.typo3.org/other/typo3/view-helper-reference/main/en-us/typo3/fluid/latest/Render/Text.html) — TCA-backed text/textarea/richtext rendering, arguments, and supported record types.
- [TYPO3 Core Fluid ViewHelper `<f:render.contentArea>`](https://docs.typo3.org/other/typo3/view-helper-reference/main/en-us/typo3/fluid/latest/Render/ContentArea.html) — native v14.2+ content area rendering for `PAGEVIEW` / `PageContentFetchingProcessor`.

## Version-drift rules

- Treat the installed `vendor/friendsoftypo3/visual-editor/` (or project path
  repository) package as the source of truth for exact PHP classes, Fluid
  ViewHelpers, `ext_conf_template.txt` options, and `--ve-*` CSS custom
  properties.
- Public `main` documentation may describe features newer than the locked
  release in the target project (for example, side-by-side multilingual editing
  requires 1.8.0+ / TYPO3 v14, and `<f:render.contentArea>` / `<f:render.text>`
  require TYPO3 v14.2+).
- Do not copy `composer.json` constraints or PHP event signatures blindly
  across major versions; reconcile against the target project's lockfile.
