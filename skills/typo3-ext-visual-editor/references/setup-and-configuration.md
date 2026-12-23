# Setup and configuration

## Requirements and compatibility

Verify constraints against the target project's `composer.json` and
`composer.lock` before installing or upgrading:

- **Composer package:** `friendsoftypo3/visual-editor`
- **Extension key:** `visual_editor`
- **PSR-4 namespace:** `TYPO3\CMS\VisualEditor\`
- **TYPO3 core dependencies (`composer.json`):** `^13.4.22 || ^14.3.0`
  (`cms-backend`, `cms-core`, `cms-extbase`, `cms-fluid`, `cms-frontend`,
  `cms-rte-ckeditor`)
- **PHP:** `~8.2.0 || ~8.3.0 || ~8.4.0 || ~8.5.0` in `composer.json` (TER
  metadata lists up to PHP 8.6); confirm against the installed release tag.
- **License of upstream extension:** GPL-2.0-or-later

## Installation

For Composer-based projects (prefix with `ddev` only if the project uses DDEV):

```bash
composer require friendsoftypo3/visual-editor
```

For classic non-Composer installations, install `visual_editor` via the TYPO3
Extension Manager.

After installation, clear all TYPO3 caches using the project's established CLI
wrapper (for example `vendor/bin/typo3 cache:flush` or in the TYPO3 backend).

## Extension configuration

Settings live under `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_editor']`
in `config/system/settings.php` or `config/system/additional.php`:

```php
// Default: 'tt_content'
$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_editor']['showHiddenRecordsOfTables']
    = 'tt_content,tx_news_domain_model_news';
```

- **`showHiddenRecordsOfTables`**: comma-separated list of database tables
  whose hidden records are rendered in edit mode so editors can see and unhide
  them.
- **Default value:** `tt_content`.
- Hidden records in other tables—such as hidden `sys_file_reference` image
  entries—remain hidden in edit mode, matching normal frontend output.
- When extending visual editing to custom tables (for example via
  `stdWrap.wrapContentElementsWithVeWrapper`), append those table names here
  explicitly.

Inspect the installed extension's `ext_conf_template.txt` or `README.md` for
any additional configuration options added in newer releases.

## Backend permissions and User TSconfig

Grant editors the minimum TYPO3 access needed for frontend editing:

- **Backend module (`be_groups`):** enable access to **`Web > Edit`**
  (`web_edit`).
- **Page permissions:** grant show, edit page, create page, and edit content
  rights on the relevant page trees.
- **Field permissions:** Visual Editor enforces TYPO3 TCA field-level
  permissions before persisting edits; editors can only modify fields their
  group is allowed to edit.

Helpful User TSconfig options for multi-site clarity in the backend page tree:

```typoscript
options.pageTree.showPageIdWithTitle = 1
options.pageTree.showDomainNameWithTitle = 1
```

## Multi-domain setups

In multi-site / multi-domain installations, editors need active backend login
sessions across each domain they edit. The extension's `composer.json` suggests:

- **`wapplersystems/multisite-belogin`** — automatically logs backend users
  into the configured sites and domains so switching domains in Visual Editor
  does not lose the backend session.

## Content Security Policy (CSP)

Visual Editor supports strict Content Security Policies:

- Standard strict CSP headers remain intact outside edit mode.
- During edit mode, the extension preserves page nonces and hashes instead of
  falling back globally to `'unsafe-inline'` for scripts.
- Verify both authenticated `Web > Edit` requests and unauthenticated frontend
  responses when the project defines custom CSP rules.

## Workspaces and autosave

- Autosave availability depends on the active configuration.
- When autosave is disabled, the editor UI guides users to switch to a TYPO3
  **workspace** to stage and save pending changes safely.
- When testing workspace workflows, verify `typo3/cms-workspaces` is installed
  and enabled in the project.
