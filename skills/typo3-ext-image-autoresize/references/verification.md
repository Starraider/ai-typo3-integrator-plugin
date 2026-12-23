# Verification and troubleshooting

## Acceptance checks

Run checks against a development or staging TYPO3 instance first. Prefix CLI
commands with `ddev` only when the project uses DDEV.

| Check | Acceptance criterion |
| --- | --- |
| Project image size audit | Audit report completed **before** setting limits, referencing Fluid/TypoScript/TCA/CSS sources, DPR/crop headroom, portrait handling, and folder exceptions |
| Baseline & package | `causal/image_autoresize` installed on TYPO3 `^12 \|\| ^13 \|\| ^14`, PHP `8.1–8.6` with `ext-exif`, `ext-json`, `iptcparse`, and IM/GM active; caches flushed cleanly |
| Config file & syntax | `config/image_autoresize.config.php` passes `php -l`, uses FAL `<storageUid>:/<path>/` syntax, avoids `'B'` suffix on `threshold`, and sets intentional `max_width`/`max_height`/`max_size` |
| Standard upload resize | Uploading a JPEG larger than `threshold` and `max_width`/`max_height` resizes in place preserving aspect ratio, shows a flash message, and updates FAL dimensions |
| Portrait & EXIF orientation | Uploading a portrait/EXIF-rotated photo respects `auto_orient` and does not unexpectedly over-shrink due to an asymmetric `max_height` |
| Guards | Files under `threshold`, animated GIFs, transparent PNGs (with `resize_png_with_alpha = '0'`), and files saving `< 10 KB` (non-rotated, same format) remain unchanged |
| Format conversion | Uploading a mapped format (e.g., `.bmp`/`.tif`) converts to target format, renames the FAL record cleanly, and preserves references |
| Rule sets | First matching rule set wins; empty fields inherit general settings; directory-only rule sets use distinct subdirectories not duplicated in general `directories` |
| Metadata & privacy | `keep_metadata` matches policy (`'0'` strips profiles, `'1'` keeps them); FAL metadata extraction respects `autoExtractMetadataEnabled()` |
| Batch processing | `imageautoresize:batchresize` runs cleanly with positional arguments and explicit exclusions after backup; dotfiles, `_recycler_`, and group-restricted rules are skipped |
| Backend GUI (if EM installed) | **Admin Tools → Extensions → Configure** opens and persists changes to `config/image_autoresize.config.php` |

Report the audit summary, changed file paths, effective configuration, and any
runtime checks that could not be executed locally.

## Symptom-based troubleshooting

| Symptom | First check / resolution |
| --- | --- |
| `composer require causal/image-autoresize` fails | Wrong package name: use underscore **`causal/image_autoresize`** |
| Config in `config/system/settings.php` (`EXTENSIONS`) has no effect | `image_autoresize` does **not** use `EXTENSIONS` config; write settings to **`config/image_autoresize.config.php`** |
| **Configure** icon missing in Extension Manager | Confirm `typo3/cms-extensionmanager` is installed, user is admin, extension is active, and TYPO3 caches are flushed |
| Uploaded image is never resized | Check: (1) storage driver is **`Local`** (not S3/remote), (2) path uses FAL format (`1:/...`, not `fileadmin/...`), (3) extension is in `file_types` and `GFX.imagefile_ext` (not `pdf`/`svg`), (4) file size ≥ `threshold`, (5) image is not a transparent PNG or animated GIF, (6) resizing saves **≥ 10 KB** (for same format, non-rotated) |
| `'400B'` threshold behaves unexpectedly or inherits general value | **Bug/limitation in `expandValuesInRuleset()`:** `'B'` maps to `$factor = 0`. Use plain integer bytes (`'400'`), `'K'`, or `'M'` instead |
| Portrait photos come out much smaller than expected | Default `max_width = '1920'`, `max_height = '1080'` caps portrait height at `1080 px` (shrinking `3000×4000` to `810×1080`). Switch to a symmetric box (e.g., `1920×1920` or `2560×2560`) plus `max_size` |
| `max_size` seems to ignore file size in MB | `max_size` is **pixel area** (`width × height`, `M` = `1_000_000` pixels), **not** byte size. Byte threshold is `threshold` |
| Directory-only rule set is ignored completely | `initializeRulesets()` strips directory entries identical to general `directories` via `array_diff_key` when `usergroup` is empty. Give the rule set a more specific subdirectory (e.g., `1:/press/`) or restrict by `usergroup` |
| Rule set overrides `auto_orient` or `resize_png_with_alpha` but nothing changes | Both options are **global-only** and cannot be overridden per rule set |
| `--defaultDirectories` or `--excludeDirectories` fails on CLI | Upstream RST docs show flags, but `BatchResize.php` defines **optional positional arguments**. Run `typo3 imageautoresize:batchresize "" "1:/templates/"` |
| `image_autoresize:batchresize` command not found | Namespace has **no underscore**: use `imageautoresize:batchresize` |
| Usergroup rule set does not apply during batch resize | Expected: `BatchResize` passes `$backendUser = null` and skips group-restricted rule sets |
| Huge camera image fails with resize error / OOM | Check PHP `memory_limit`, `max_execution_time`, file write permissions, and ImageMagick `policy.xml` limits (`width`, `height`, `memory`, `disk`) |
| Rotated image appears sideways after resize with GraphicsMagick + `keep_metadata = '1'` | Ensure `ext-exif` is enabled and verify `ImageUtility::resetOrientation()` ran without errors on the writable target file |
| TYPO3 v14 conflict with `SchemaMigrator` or `TcaSchemaFactory` | Check `ext_localconf.php` Xclasses (`SchemaMigratorXclassed`, `TcaSchemaFactoryXclassed`) against other extensions overriding those same classes |
