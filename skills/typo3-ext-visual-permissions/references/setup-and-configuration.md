# Setup and configuration

## Requirements and compatibility

Verify constraints against the target project's `composer.json` and
`composer.lock` before installing or upgrading:

- **Composer package:** `wazum/visual-permissions`
- **Extension key:** `visual_permissions`
- **PSR-4 namespace:** `Wazum\VisualPermissions\`
- **Upstream release / state (verified 2026-12-23):** `0.3.1` (`alpha`)
- **TYPO3 core dependencies (`composer.json`):** `^13.4 || ^14.3`
  - Required core packages: `typo3/cms-backend`, `typo3/cms-beuser`,
    `typo3/cms-core`, `typo3/cms-fluid`
- **PHP:** `^8.2` (`ext_emconf.php` declares `8.2.0-8.5.99`)
- **Author:** Wolfgang Klinger (`wolfgang@wazum.com`), funded via the TYPO3
  Community Budget
- **Upstream license:** `GPL-2.0-or-later`

Because the extension is in an early `alpha` phase and edits live access
control records, install and evaluate it on a development or staging environment
before rolling it out to production.

## Installation

For Composer-based projects (prefix with `ddev` only when the project uses
DDEV):

```bash
composer require wazum/visual-permissions
```

For classic non-Composer installations, install `visual_permissions` via the
TYPO3 Extension Manager.

After installation, confirm `typo3/cms-beuser` is active and flush all TYPO3
caches using the project's CLI wrapper (for example
`vendor/bin/typo3 cache:flush` or via the TYPO3 backend).

## Extension configuration

Settings are defined in `ext_conf_template.txt` and read through TYPO3's
`ExtensionConfiguration` API (`Classes/Configuration/Settings.php`). Configure
them in **Admin Tools > Settings > Extension Configuration >
`visual_permissions`** or in `config/system/settings.php` (or
`config/system/additional.php`).

| Setting (`ext_conf_template.txt`) | Default | Type | Effect |
| --- | --- | --- | --- |
| `animation` | `1` (on) | boolean | Animates card flips between **Preview** and **Assign**. Also stops automatically when the browser requests `prefers-reduced-motion`. |
| `shortcut.toggle` | `u` | string | Single character combined with `Ctrl/Cmd + Shift` to show/hide visual permissions. Leave empty to disable. |
| `shortcut.switchUser` | `v` | string | Single character combined with `Ctrl/Cmd + Shift` to switch to the last-viewed user and back. Leave empty to disable. |
| `shortcut.show` | `1` (on) | boolean | Shows keyboard shortcut hints on toolbar buttons. |

TYPO3 stores dot-separated `ext_conf_template.txt` keys as **nested arrays**
in `settings.php` (read via `shortcut/toggle`, `shortcut/switchUser`, and
`shortcut/show`):

```php
$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_permissions'] = [
    'animation' => '1',
    'shortcut' => [
        'toggle' => 'u',
        'switchUser' => 'v',
        'show' => '1',
    ],
];
```

Do not write flat dotted keys such as `'shortcut.toggle'` in `settings.php`;
`Settings.php` looks up nested paths (`shortcut/toggle`, `shortcut/switchUser`,
`shortcut/show`) and ignores flat keys. Shortcut values must be a single
character (trimmed and lowercased); any empty or multi-character value disables
the shortcut.

Flush TYPO3 caches after editing `settings.php` directly.

## Standard storage and clean uninstall

`visual_permissions` does not create custom permission tables or proprietary
storage. All changes persist in standard TYPO3 records (`be_groups` columns and
`sys_filemounts`). Uninstalling or removing `wazum/visual-permissions` leaves
every configured permission intact and functional.
