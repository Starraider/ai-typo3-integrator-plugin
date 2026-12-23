---
name: typo3-ext-visual-editor
description: Install, configure, integrate templates, style, use, or troubleshoot the TYPO3 Visual Editor extension (friendsoftypo3/visual-editor, EXT:visual_editor). Use for Composer setup, Web > Edit permissions, TYPO3 v13/v14 Fluid integration (f:render.text, f:render.contentArea, f:mark.contentArea, f:image, b13/container, Content Blocks, custom record wrappers), frontend RTE CSS and --ve-* edit cues, CSP and multi-domain login, editor workflows including side-by-side multilingual editing, workspaces/autosave, Spotlight, and diagnostics. Do not use for classic backend-only Page module editing, standalone CKEditor/RTE preset authoring (typo3-rte-ckeditor), or generic Fluid templating without EXT:visual_editor.
license: CC-BY-4.0
compatibility: Requires access to a TYPO3 v13.4 or v14.3+ project and its site package; installation requires Composer and PHP 8.2+. Follow the target project's DDEV, asset-build, and browser-test tooling when present.
---

# TYPO3 Visual Editor

Install, configure, integrate, style, and troubleshoot
`friendsoftypo3/visual-editor` (`EXT:visual_editor`) so editors can edit text,
rich text, images, and content elements directly in the rendered frontend. Keep
all site-specific templates, CSS, and configuration in the owning site package
or project config; never edit `vendor/`.

## Workflow

1. **Establish the project baseline and TYPO3 version.** Read repository
   instructions, `composer.json`/`composer.lock`, installed TYPO3 (`^13.4.22`
   vs `^14.3.0`) and PHP versions, page renderer (`PAGEVIEW` +
   `PageContentFetchingProcessor` vs `FLUIDTEMPLATE` / `lib.dynamicContent`),
   owning site package, `fluid_styled_content`/`Camino`, `b13/container`,
   `friendsoftypo3/content-blocks`, multi-domain sites, CSP configuration, and
   command wrappers (`ddev` only when used). Inspect the installed
   `visual_editor` source and README before applying version-specific APIs.
   **Complete when:** TYPO3 version, renderer, site package, companion
   extensions, and command wrappers are confirmed from the project.

2. **Install the extension and configure prerequisites.** Read
   [setup and configuration](references/setup-and-configuration.md). Install
   `friendsoftypo3/visual-editor`, clear TYPO3 caches, verify `be_groups`
   access to `Web > Edit` (`web_edit`) plus page/field permissions, set
   `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_editor']['showHiddenRecordsOfTables']`
   when non-`tt_content` tables must show hidden records in edit mode, consider
   `wapplersystems/multisite-belogin` for multi-domain logins, and keep strict
   CSP policies intact.
   **Complete when:** the package is installed, caches are cleared, backend
   permissions and extension settings match the project, and CSP remains strict.

3. **Integrate Fluid templates, containers, images, and custom records.** Read
   [template integration](references/template-integration.md). Render TCA-backed
   text/textarea/richtext fields with `<f:render.text>` using database column
   names (including Content Blocks vendor prefixes). Use
   `<f:render.contentArea contentArea="{content.main}" />` on TYPO3 v14.2+ or
   `<f:mark.contentArea>` (`colPos`, plus `txContainerParent` for
   `b13/container`) on TYPO3 v13/legacy renderers. Render editable images with
   `<f:image>` backed by `sys_file_reference`. Wrap custom non-`tt_content`
   records with `stdWrap.wrapContentElementsWithVeWrapper` and add their
   tables to `showHiddenRecordsOfTables` when needed. Use
   `ModifyNewContentElementWizardUrlParameterEvent` only when frontend route
   context must reach the New Content Element Wizard.
   **Complete when:** every requested editable field, column, container, image,
   and custom record uses the version-appropriate markup and resolves cleanly.

4. **Align frontend CSS, RTE styles, and `--ve-*` edit cues.** Read
   [styling and theming](references/styling-and-theming.md). Mirror custom
   CKEditor `contentsCss` rules into the site's frontend CSS so inline RTE
   output matches the live page. Customize edit overlays via `--ve-*` CSS
   custom properties in the site package. Check layout rules so
   `<ve-content-element>` wrappers, action bars, and drop indicators are not
   broken by direct-child selectors, `overflow: hidden`, or stacking contexts.
   **Complete when:** inline rich text matches frontend styling, edit cues fit
   the design system, and controls remain unclipped.

5. **Enable and document editor workflows.** Read
   [editor usage](references/editor-usage.md). Document `Web > Edit`, inline
   text/RTE/image editing, opening links inside editable text
   (`Ctrl`/`Cmd` + click or middle mouse button), drag-and-drop move vs
   `Ctrl` + drop copy, inline add/delete controls, Spotlight and "show empty"
   toggles, workspace/autosave behavior, and side-by-side multilingual editing
   (TYPO3 v14 / `visual_editor` 1.8.0+).
   **Complete when:** editor instructions match enabled features, workspace
   policy, and the project's TYPO3 version.

6. **Verify edit mode, frontend regression, and report evidence.** Follow
   [verification and troubleshooting](references/verification.md). Build
   changed assets, flush TYPO3 caches, verify `Web > Edit` interactions and
   unauthenticated frontend output (no VE chrome leakage, strict CSP intact),
   and report changed paths, effective settings, editor notes, and any
   unavailable runtime checks.
   **Complete when:** each changed flow has runtime evidence or a clearly
   stated untested limitation.

## Safety

Never edit `vendor/` or extension source files as the customization mechanism.
Obtain authorization before installing packages outside requested scope,
changing production records, or running destructive operations. Never weaken a
Content Security Policy to `unsafe-inline` for scripts. Respect TYPO3 backend
group, page, and TCA field permissions.

## Resources

- [Setup and configuration](references/setup-and-configuration.md): requirements, Composer install, `showHiddenRecordsOfTables`, permissions, multi-domain login, CSP, and workspaces.
- [Template integration](references/template-integration.md): `f:render.text`, `f:render.contentArea`, `f:mark.contentArea`, `b13/container`, Content Blocks, `f:image`, custom tables, and PSR-14 event.
- [Styling and theming](references/styling-and-theming.md): frontend CSS vs `contentsCss`, `--ve-*` tokens, and `<ve-content-element>` layout resilience.
- [Editor usage](references/editor-usage.md): `Web > Edit` shortcuts, drag-and-drop, Spotlight, workspaces/autosave, and side-by-side multilingual editing.
- [Verification and troubleshooting](references/verification.md): acceptance checks and symptom-based diagnostics.
- [Sources](references/sources.md): primary links and version-drift rules.
- [README](README.md): human overview, examples, installation, and validation.
- [Evaluation suite](evals/evals.json): maintainer test scenarios and trigger queries.
