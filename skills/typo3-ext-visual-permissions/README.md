# TYPO3 Visual Permissions Extension

This skill guides installing, configuring, using, and troubleshooting the TYPO3
Visual Permissions extension (`wazum/visual-permissions`,
`EXT:visual_permissions`).

## What this skill solves

It brings TYPO3 v13/v14 compatibility checks, Composer/Extension Manager setup,
nested `ExtensionConfiguration` settings, two-sided (**Preview** / **Assign**)
card workflows across all five permission areas, subgroup inheritance
inspection, **View as** testing, `be.userManagement` sudo mode, `WriteGuard`
read-only behavior, and clean-uninstall guidance into one predictable workflow.
It prevents common mistakes such as flat dotted keys in `settings.php`, trying
to disallow inherited fields on the wrong group, confusing `WriteGuard` blocks
with bugs, or confusing `visual_permissions` with `visual_editor`.

## Use when

- Installing or configuring `wazum/visual-permissions` in a TYPO3 v13.4 or v14.3+ project.
- Customizing `animation`, `shortcut.toggle`, `shortcut.switchUser`, or `shortcut.show` in Extension Configuration or `config/system/settings.php`.
- Managing `be_groups` permissions in context for **Modules**, **Page mounts**, **File mounts** and **File operations**, **Records and fields** (`CType`, `doktype`, table reach), and **Other permissions**.
- Tracing subgroup inheritance (**Subgroups that allow it** / **Show group**) and cross-group grants (**Other groups that allow it**).
- Testing effective permissions with **View as …** or troubleshooting `WriteGuard`, unseen mounted pages, sudo mode, or FormEngine integration issues.

This skill does not cover inline frontend content editing
(`typo3-ext-visual-editor`), frontend user/group registration
(`typo3-frontend-registration`), or generic backend ACL design without
`EXT:visual_permissions`. The runtime workflow is in [SKILL.md](SKILL.md).

## Expected outputs

- Compatibility check (`TYPO3 ^13.4 || ^14.3`, `PHP ^8.2`, `typo3/cms-beuser`) and Composer or Extension Manager installation steps.
- Valid nested `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_permissions']` settings.
- Accurate guidance across all five permission areas, draft-then-apply rules, and standard `be_groups`/`sys_filemounts` storage.
- Clear explanation of admin-only isolation, `be.userManagement` sudo mode, and `WriteGuard` behavior.
- Admin onboarding notes (including **View as**) and verified acceptance/troubleshooting results.

## Context requirements

Provide access to the target TYPO3 project, `composer.json`/`composer.lock`,
and `config/system/settings.php` (or Extension Configuration). Composer and
PHP 8.2+ are required for Composer installation, and a backend administrator
account is required to use Visual Permissions at runtime. DDEV wrappers are used
only when the project uses DDEV. This repository ships skill documentation, not
a running TYPO3 instance.

## Installation

This skill is a portable Agent Skill inside `ai-typo3-integrator-plugin`,
located at `skills/typo3-ext-visual-permissions/SKILL.md`. Follow the
repository's [plugin installation guide](../../plugin-installation.md) or
[individual skill installation guide](../../skill-installation.md). When
installing separately, copy the entire skill directory including `references/`.
It requires no client-specific metadata or MCP server.

## Example prompts

- "Install `wazum/visual-permissions` in our TYPO3 v14 DDEV project, disable card flip animations, and remap the toggle shortcut to `p` in `settings.php`."
- "Use Visual Permissions to grant our Editors group Read & Write access to `tt_content`, allow specific `CType` values, and explain what each field verdict square means."
- "Set up Page mounts, File mounts, and global File operations with `visual_permissions`, and explain why our mounted page is not visible to editors."
- "We get `'Records are not saved while permissions are edited'` whenever we try to save a content element, and one field cannot be disallowed. How do we resolve both?"
- "Write a short admin onboarding guide for `wazum/visual-permissions` 0.3.x covering toolbar controls, two-sided cards, **Other permissions**, and **View as**."

## Validation

From the plugin root, with the authoring tools installed:

```bash
/path/to/new-skill/scripts/validate-skill.sh skills/typo3-ext-visual-permissions --strict-portable
skills-ref validate skills/typo3-ext-visual-permissions
python3 /path/to/agent-plugin-builder/scripts/validate_agent_plugin.py . --strict
```

Maintainer test cases and trigger queries live in
[evals/evals.json](evals/evals.json). Acceptance checks and symptom-based
diagnostics are in [references/verification.md](references/verification.md).
Primary upstream references and version-drift notes are in
[references/sources.md](references/sources.md).

## Related skills

- `typo3-ext-visual-editor`: frontend inline content editing (`friendsoftypo3/visual-editor`, distinct from `wazum/visual-permissions`).
- `typo3-sitepackage`: owning site-package structure, TypoScript, and Fluid templates.
- `typo3-content-blocks`: Content Blocks schemas whose TCA fields appear inside **Records and fields**.
- `typo3-ddev-worktree`: isolated DDEV worktrees for safely evaluating alpha extensions.
- `typo3-playwright-workflow`: browser-based verification of backend permission workflows.

## License

Original skill documentation is licensed under CC-BY-4.0; see
[LICENSE](../../LICENSE). Upstream `wazum/visual-permissions` is licensed under
GPL-2.0-or-later; this skill does not vendor its PHP, TypeScript, CSS, or
template files.
