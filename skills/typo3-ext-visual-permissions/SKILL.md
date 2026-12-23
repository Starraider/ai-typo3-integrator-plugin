---
name: typo3-ext-visual-permissions
description: Install, configure, use, and troubleshoot the TYPO3 Visual Permissions extension (wazum/visual-permissions, EXT:visual_permissions) to view and edit backend user group permissions directly on the screens where they apply. Use for Composer or Extension Manager setup, TYPO3 v13/v14 requirements, animation and shortcut.* settings, toolbar group picker and two-sided card workflows (Modules, Page mounts, File mounts and file operations, Records and fields, Other permissions), subgroup inheritance inspection, View as user testing, sudo mode, and WriteGuard or FormEngine troubleshooting. Do not use for frontend inline content editing (typo3-ext-visual-editor), frontend user/group registration (typo3-frontend-registration), or generic backend ACL design without EXT:visual_permissions.
license: CC-BY-4.0
compatibility: Requires a TYPO3 v13.4 or v14.3+ project with typo3/cms-beuser and PHP 8.2+, Composer or the Extension Manager for installation, and a backend administrator account for runtime use. Follow the target project's DDEV wrappers when present.
---

# TYPO3 Visual Permissions

Install, configure, operate, and troubleshoot `wazum/visual-permissions`
(`EXT:visual_permissions`) so administrators can inspect and edit TYPO3 backend
user group (`be_groups`) permissions directly on the module menu, page tree,
folder tree, and record forms. Because the extension is currently `alpha` and
writes live backend permissions, test changes on development or staging first
and never edit `vendor/`.

## Workflow

1. **Establish the project baseline and compatibility.** Inspect repository
   instructions, `composer.json`/`composer.lock`, installed TYPO3 (`^13.4 ||
   ^14.3`) and PHP (`^8.2`) versions, whether `typo3/cms-beuser` is present,
   the target environment tier (dev/staging vs production), and command wrappers
   (`ddev` only when the project uses DDEV). If `wazum/visual-permissions` is
   already installed, inspect its `vendor/wazum/visual-permissions/` files
   (`composer.json`, `ext_conf_template.txt`, `README.md`) before applying
   version-specific guidance.
   **Complete when:** TYPO3 version, PHP version, `cms-beuser` availability,
   environment tier, and CLI wrapper are verified from the project.

2. **Install the extension and configure extension settings.** Read
   [setup and configuration](references/setup-and-configuration.md). Install
   `wazum/visual-permissions` via Composer (or the Extension Manager in classic
   installations), flush TYPO3 caches, and configure `animation`,
   `shortcut.toggle`, `shortcut.switchUser`, and `shortcut.show` via Extension
   Configuration or nested arrays in `config/system/settings.php` (never flat
   dotted keys).
   **Complete when:** the package is installed, caches are cleared, and any
   requested extension settings use valid nested keys.

3. **Inspect and edit backend group permissions in context.** Read
   [permission areas and workflows](references/permission-areas-and-workflows.md).
   Select a target group in the toolbar **Backend group** picker, toggle **Edit
   permissions** (`Ctrl/Cmd + Shift + U`), and work across the five two-sided
   (**Preview** / **Assign**) cards: **Modules**, **Page mounts**, **File
   mounts** (plus **Choose file operations**), **Records and fields** (table
   reach band, **Allow fields**, field verdict cards, explicit-allow values,
   and page types), and **Other permissions**. Stage edits as in-memory drafts
   and explicitly apply them; inspect **Subgroups that allow it** (**Show
   group**) and **Other groups that allow it** before changing inherited rights.
   **Complete when:** every requested permission change is applied to the
   intended owning `be_groups` record (or subgroup) with no unintended draft
   left unsaved.

4. **Enforce security boundaries, sudo mode, and `WriteGuard` behavior.** Read
   [security and architecture](references/security-and-architecture.md). Confirm
   that non-admin accounts receive no Visual Permissions UI or write access,
   complete TYPO3 `be.userManagement` sudo re-authentication for writes, keep
   in mind that `WriteGuard` blocks ordinary record saves while permission mode
   is active (while still allowing core **Permissions** module page-permission
   updates), and rely on standard `be_groups`/`sys_filemounts` storage for clean
   uninstallation.
   **Complete when:** admin-only isolation, sudo mode expectations, `WriteGuard`
   behavior, and uninstall safety are respected and explained where relevant.

5. **Test effective permissions with View as and document admin workflows.**
   Switch into a representative active non-admin `be_users` account using
   **View as …** (`Ctrl/Cmd + Shift + V`) to verify module visibility, page and
   file mounts, and record forms live, then toggle back to the exact previous
   screen. Note graceful no-module or no-page handling and summarize the
   controls, shortcuts, and draft-then-apply model for project administrators.
   **Complete when:** permissions are verified from a non-admin perspective (or
   the missing test user/runtime limitation is clearly reported) and any
   requested admin handoff notes match the project's configured shortcuts.

6. **Verify installation, permission changes, and report evidence.** Follow
   [verification and troubleshooting](references/verification.md). Run through
   the acceptance checks for installation, settings, permission writes,
   `WriteGuard`, **View as**, and clean uninstall if applicable. Diagnose
   symptoms against the troubleshooting table and report changed paths,
   effective extension settings, modified group/mount scopes, and any runtime
   checks that could not be executed.
   **Complete when:** every affected check has runtime evidence or an explicit
   untested limitation.

## Safety

Never edit `vendor/` or extension source files as a customization mechanism.
Because `wazum/visual-permissions` is `alpha` and modifies live access control,
obtain confirmation before installing it outside requested scope or writing to
production `be_groups` or `sys_filemounts` records. Never bypass admin-only
route checks, weaken `be.userManagement` sudo mode, or disable `WriteGuard` to
force ordinary record edits while permission mode is active.

## Resources

- [Setup and configuration](references/setup-and-configuration.md): requirements, Composer/EM install, cache flush, `animation` and nested `shortcut` settings, and clean uninstall.
- [Permission areas and workflows](references/permission-areas-and-workflows.md): toolbar controls, shortcuts, two-sided cards, draft model, all five areas, 7 `AccessVerdict` states, subgroup inheritance, and **View as**.
- [Security and architecture](references/security-and-architecture.md): `AdminAccess`, `be.userManagement` sudo mode, `WriteGuard` rules, `DataHandler` validation, DB column mapping, and FormEngine hooks.
- [Verification and troubleshooting](references/verification.md): acceptance checks and symptom-based diagnostics.
- [Sources](references/sources.md): primary links and version-drift rules.
- [README](README.md): human overview, example prompts, installation, and validation.
- [Evaluation suite](evals/evals.json): maintainer test scenarios and trigger queries.
