# Setup and configuration

Verified against `causal/image_autoresize` `2.5.5` (`master`). Always cross-check
`vendor/causal/image_autoresize/` if the project locks a different version.

## 1. Requirements and prerequisites

| Requirement | Supported / required |
| --- | --- |
| TYPO3 Core | `typo3/cms-core` `^12 \|\| ^13 \|\| ^14` (v10/v11 support dropped in `2.5.x`) |
| PHP | `>=8.1.0 <=8.6.99` |
| PHP extensions / functions | `ext-exif` (`exif_read_data`), `ext-json`, and `iptcparse` |
| Graphics processor | ImageMagick or GraphicsMagick configured in `$GLOBALS['TYPO3_CONF_VARS']['GFX']` |
| FAL storage driver | **`Local` (`LocalDriver`) only** — remote drivers (S3, WebDAV, etc.) are silently skipped |
| Server limits | Adequate PHP `memory_limit` / `max_execution_time` and ImageMagick `policy.xml` limits (`width`, `height`, `memory`, `disk`) for large camera uploads |
| Backend GUI access | `typo3/cms-extensionmanager` (the **Configure** button is registered via `AvailableActionsForExtensionEvent` pointing to route `xMOD_tximageautoresize`) |

Quick baseline check (prefix with `ddev exec` when the project uses DDEV):

```bash
php -v
php -r 'echo "exif=".(extension_loaded("exif")?"ok":"MISSING")." json=".(extension_loaded("json")?"ok":"MISSING")." iptcparse=".(function_exists("iptcparse")?"ok":"MISSING")."\n";'
./vendor/bin/typo3 configuration:showactive GFX
```

## 2. Installation

### Composer (recommended)

Note the **underscore** in the package name (`causal/image_autoresize`, **not**
`causal/image-autoresize`):

```bash
# Standard project
composer require causal/image_autoresize
./vendor/bin/typo3 cache:flush

# DDEV project
ddev composer require causal/image_autoresize
ddev typo3 cache:flush
```

### Classic / Extension Manager

Download or install `image_autoresize` via **Admin Tools → Extensions**, then
activate it and flush TYPO3 caches.

> **Composer projects without `typo3/cms-extensionmanager`:** the extension
> works at runtime without the Extension Manager UI. Manage configuration
> directly in `config/image_autoresize.config.php` and commit it to Git.

## 3. Where configuration lives

**Important:** unlike most TYPO3 extensions, `image_autoresize` does **not**
store its settings in `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']`.

- **File path:** `config/image_autoresize.config.php`
  (`Environment::getConfigPath() . '/image_autoresize.config.php'`).
- **Backend UI:** **Admin Tools → Extensions → `image_autoresize` → Configure
  icon** (route `xMOD_tximageautoresize`), which reads and writes
  `config/image_autoresize.config.php`.
- **Version control:** commit `config/image_autoresize.config.php` to Git so
  all environments share identical limits.
- **When the file is missing:** `ConfigurationController::getDefaultConfiguration()`
  is used and `ProcessDefaultConfigurationEvent` is dispatched.

## 4. Parameter reference and parsing rules

| Key | Default | Exact behavior and pitfalls |
| --- | --- | --- |
| `directories` | `'1:/'` | Comma-separated FAL paths (`<storageUid>:/<path>/`). Includes subdirectories. Supports `*` (single folder level, e.g., `1:/*/images/`) and `**` (any depth, e.g., `1:/**/images/`). Bare paths like `fileadmin/` return `null` in `FAL::getDirectoryConfig()` and are ignored. |
| `file_types` | `'jpg,jpeg,png'` | Comma-separated lowercase extensions to process. Available backend choices come from `$GLOBALS['TYPO3_CONF_VARS']['GFX']['imagefile_ext']`. **`pdf` and `svg` are always removed.** |
| `threshold` | `'400K'` | Minimum file size before processing (`filesize < threshold` is skipped). Accepts plain integer bytes (e.g., `'102400'`), `K` (`× 1024`), or `M` (`× 1024 × 1024`). **Pitfall:** the `'B'` suffix evaluates `$factor = 0` in `ImageResizer::expandValuesInRuleset()`, collapsing the threshold to `0` (inherits general value in a rule set or processes all files in general settings). Never append `B`. |
| `max_width` | `'1920'` | Maximum width in pixels (aspect ratio preserved). Automatically swapped with `max_height` when `auto_orient` detects a rotated EXIF orientation. Values `<= 0` inherit general config in rule sets. |
| `max_height` | `'1080'` | Maximum height in pixels (aspect ratio preserved). **Watch out:** default `1080` shrinks portrait photos sharply (`3000×4000` → `810×1080`). Prefer symmetric bounds (e.g., `1920×1920` or `2560×2560`) after auditing. |
| `max_size` | `'100M'` | **Pixel area** (`width × height`), **not** file size. Accepts integer pixels or `M` suffix where `M = 1_000_000` (decimal megapixels). If exceeded, scales both `max_width` and `max_height` down by `sqrt(max_size / (width × height))`. Leave `''` or `'0'` to disable. |
| `auto_orient` | `true` | Global-only. Prepends `-auto-orient` to IM/GM `scalecmd` and rotates based on EXIF orientation. With GraphicsMagick and `keep_metadata = '1'`, resets the EXIF orientation tag afterward (`ImageUtility::resetOrientation()`). |
| `keep_metadata` | `'0'` | When `'1'` / `true`, appends `###SkipStripProfile###` to IM params to retain ICC color profile, EXIF, IPTC, and XMP data. |
| `resize_png_with_alpha` | `'0'` | Global-only. Default `'0'` skips transparent PNGs (`ImageUtility::isTransparentPng()`) to avoid losing transparency. Set `'1'` only after testing IM/GM alpha preservation. |
| `conversion_mapping` | `'ai => jpg,bmp => jpg,pcx => jpg,tga => jpg,tif => jpg,tiff => jpg'` | Comma-separated (or CRLF-separated in backend textarea) `source => target` mappings. Non-web formats are converted and renamed cleanly in FAL. Set `''` to disable format conversion. |
| `rulesets` | *(absent)* | FlexForm-structured array of conditional override rules (`['data']['sDEF']['lDEF']['ruleset']['el'][<id>]['container']['el']`). See [rule sets and extensibility](rulesets-and-extensibility.md). |

## 5. Starter `config/image_autoresize.config.php`

Replace dimensions and paths with values from the project's
[Image Size Audit Report](project-image-size-audit.md):

```php
<?php
return [
    'directories' => '1:/user_upload/',
    'file_types' => 'jpg,jpeg,png,bmp,tif,tiff',
    'threshold' => '300K',
    'max_width' => '2560',
    'max_height' => '2560',
    'max_size' => '6M',
    'auto_orient' => '1',
    'keep_metadata' => '0',
    'resize_png_with_alpha' => '0',
    'conversion_mapping' => 'bmp => jpg,tif => jpg,tiff => jpg',
    'rulesets' => [
        'data' => [
            'sDEF' => [
                'lDEF' => [
                    'ruleset' => [
                        'el' => [
                            'press_originals_001' => [
                                'container' => [
                                    'el' => [
                                        'title' => [
                                            'vDEF' => 'Press & Downloads',
                                        ],
                                        'usergroup' => [
                                            'vDEF' => '',
                                        ],
                                        'directories' => [
                                            'vDEF' => '1:/press/',
                                        ],
                                        'file_types' => [
                                            'vDEF' => '',
                                        ],
                                        'threshold' => [
                                            'vDEF' => '1M',
                                        ],
                                        'max_width' => [
                                            'vDEF' => '4000',
                                        ],
                                        'max_height' => [
                                            'vDEF' => '4000',
                                        ],
                                        'max_size' => [
                                            'vDEF' => '16M',
                                        ],
                                        'keep_metadata' => [
                                            'vDEF' => '1',
                                        ],
                                        'conversion_mapping' => [
                                            'vDEF' => '',
                                        ],
                                    ],
                                ],
                                '_TOGGLE' => '0',
                            ],
                        ],
                    ],
                ],
            ],
        ],
    ],
];
```

Validate syntax after editing:

```bash
php -l config/image_autoresize.config.php
```
