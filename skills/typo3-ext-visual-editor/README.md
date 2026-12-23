# TYPO3 Visual Editor Extension

This skill guides installing, configuring, template-integrating, styling,
operating, and troubleshooting the TYPO3 Visual Editor extension
(`friendsoftypo3/visual-editor`, `EXT:visual_editor`).

## What this skill solves

It brings Composer setup, backend permissions, TYPO3 v13/v14 Fluid integration,
container and Content Blocks support, frontend RTE styling, `--ve-*` edit cues,
CSP/multi-domain compatibility, and editor workflows (including side-by-side
multilingual editing) into one predictable workflow. It avoids mismatched v13/v14
ViewHelpers, uneditable images or Content Blocks fields, broken `contentsCss`
styling, and edits to `vendor/`.

## Use when

- Installing or configuring `friendsoftypo3/visual-editor` in a TYPO3 v13.4 or v14.3+ project.
- Making custom Fluid templates, `b13/container` grids, Content Blocks, images, or custom records inline-editable.
- Aligning frontend CSS with CKEditor styles or customizing `--ve-*` edit cues.
- Configuring `be_groups` (`web_edit`), `showHiddenRecordsOfTables`, multi-domain login, or strict CSP compatibility.
- Documenting or troubleshooting editor workflows such as Spotlight, workspaces/autosave, drag-and-drop copy/move, or side-by-side multilingual editing.

This skill does not cover classic backend-only Page module editing, standalone
CKEditor 5 preset authoring (`typo3-rte-ckeditor`), or generic Fluid templates
without `EXT:visual_editor`. The runtime workflow is in [SKILL.md](SKILL.md).

## Expected outputs

- Version-appropriate Composer, extension-config, permission, and CSP setup.
- Site-package Fluid updates using `<f:render.text>`, `<f:render.contentArea>` (v14.2+), `<f:mark.contentArea>` (v13/legacy), and `<f:image>`.
- Optional custom-record wrapping and `ModifyNewContentElementWizardUrlParameterEvent` listener guidance.
- Frontend RTE CSS alignment and `--ve-*` edit-cue customization notes.
- Editor onboarding guidance and verified `Web > Edit` plus unauthenticated frontend checks.

## Context requirements

Provide access to the target TYPO3 repository, `composer.json`/`composer.lock`,
owning site package, Fluid templates, CSS build setup, and site/CSP
configuration. Composer and PHP 8.2+ are required for installation. DDEV,
asset-build tools, and browser tests are used only when present in the project.
This repository ships the skill documentation, not a running TYPO3 instance.

## Installation

This skill is a portable Agent Skill inside `ai-typo3-integrator-plugin`,
located at `skills/typo3-ext-visual-editor/SKILL.md`. Follow the repository's
[plugin installation guide](../../plugin-installation.md) or
[individual skill installation guide](../../skill-installation.md). When
installing separately, copy the entire skill directory including `references/`.
It requires no client-specific metadata or MCP server.

## Example prompts

- "Install `friendsoftypo3/visual-editor` in our TYPO3 v14 DDEV project and wire our `PAGEVIEW` site package templates for inline editing."
- "Make our TYPO3 v13 site package using `lib.dynamicContent` and `b13/container` editable in `Web > Edit`."
- "Update our Content Blocks hero template so the headline, bodytext, and image can be edited inline with Visual Editor."
- "Our CKEditor `contentsCss` styles disappear inside Visual Editor and the edit overlays clash with our brand colors. How should we fix this?"
- "Explain how editors should use side-by-side multilingual editing, Spotlight, link clicking, and workspaces in `visual_editor` 1.8+."

## Validation

From the plugin root, with the authoring tools installed:

```bash
/path/to/new-skill/scripts/validate-skill.sh skills/typo3-ext-visual-editor --strict-portable
skills-ref validate skills/typo3-ext-visual-editor
python3 /path/to/agent-plugin-builder/scripts/validate_agent_plugin.py . --strict
```

Maintainer test cases and trigger queries live in
[evals/evals.json](evals/evals.json). Runtime acceptance checks and
troubleshooting are in [references/verification.md](references/verification.md).
Primary upstream references and version-drift notes are in
[references/sources.md](references/sources.md).

## Related skills

- `typo3-sitepackage`: owning site-package layout, TypoScript, and Fluid overrides.
- `typo3-fluid-patterns`: reusable Fluid templates and accessible markup.
- `typo3-ext-container`: `b13/container` CTypes, grids, and `ContainerProcessor`/`ContentAreaProcessor`.
- `typo3-content-blocks`: Content Blocks YAML schemas and templates.
- `typo3-rte-ckeditor`: standalone CKEditor 5 preset and toolbar configuration.
- `typo3-csp`: Content Security Policy rollout and hardening.
- `typo3-playwright-workflow`: browser-based frontend and edit-mode verification.

## License

Original skill documentation is licensed under CC-BY-4.0; see
[LICENSE](../../LICENSE). Upstream `friendsoftypo3/visual-editor` is licensed
under GPL-2.0-or-later; this skill does not vendor its PHP, JS, or template
files.
