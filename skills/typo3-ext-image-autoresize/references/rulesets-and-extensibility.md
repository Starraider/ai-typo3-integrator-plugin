# Rule sets, metadata, and extensibility

## 1. Rule set structure and evaluation order

Rule sets live inside `rulesets` in `config/image_autoresize.config.php` as a
FlexForm structure (`['data']['sDEF']['lDEF']['ruleset']['el'][<id>]['container']['el']`).
In the backend **Configure** screen they appear on the **Rule sets** tab and
can be reordered via drag-and-drop.

### Per-ruleset vs global-only fields

| Scope | Keys |
| --- | --- |
| Configurable per rule set | `title`, `usergroup` (comma-separated `be_groups` UIDs), `directories`, `file_types`, `threshold`, `max_width`, `max_height`, `max_size`, `keep_metadata` (`''` = inherit, `'1'` = yes, `'0'` = no), `conversion_mapping` |
| Global-only (cannot be overridden per rule set) | `auto_orient`, `resize_png_with_alpha` |

### Precedence and inheritance

1. Rule sets are evaluated **top to bottom** in definition order.
2. **First matching rule set wins** — there is no merging across multiple rule
   sets.
3. Any field left empty (`''`, or `<= 0` for numeric fields) inside a matching
   rule set **inherits** from the general settings.
4. General settings act as the final fallback rule set if no earlier rule set
   matches.

### Critical rule set pitfalls

1. **Directory-only rule set deduplication (`array_diff_key`):**
   In `ImageResizer::initializeRulesets()`, when a rule set has an **empty
   `usergroup`**, any directory entry whose `basePath . pattern` matches a
   directory in general `directories` is stripped out. If no directories remain,
   **the entire rule set is silently dropped.**
   - *Wrong:* general `directories = '1:/'`, rule set `directories = '1:/'`
     with no `usergroup`.
   - *Right:* general `directories = '1:/'`, rule set `directories = '1:/press/'`
     (a distinct subdirectory pattern), **or** bind the rule set to a
     `usergroup`.
2. **Usergroup rule sets are skipped during batch processing:**
   `BatchResize` passes `$backendUser = null` because it cannot determine who
   uploaded an existing file. If a file matches a rule set that restricts
   `usergroup`, `getProcessedFileName()` returns `null` and leaves the file
   untouched during `imageautoresize:batchresize`.
3. **Rule set `directories` must use FAL syntax:**
   Use `1:/press/` (with storage UID prefix). Bare paths like `fileadmin/press/`
   are ignored.

## 2. Built-in processing guards

Even when a rule set matches, `ImageResizer` skips processing when:

- **File size < `threshold`.**
- **Animated GIF:** `ImageUtility::isAnimatedGif()` detects animation and emits
  a warning flash message.
- **Transparent PNG (when `resize_png_with_alpha` is off):**
  `ImageUtility::isTransparentPng()` skips the file with a warning.
- **Insufficient savings (`< 10 KB` guard):** when the image is not rotated
  (`!$isRotated`) and stays the same format (`$destExtension === $fileExtension`),
  if `filesize($tempFile) >= $originalFileSize - 10240`, the resized file is
  discarded so compression churn does not grow or barely shrink files.
- **Non-writable file:** emits an error flash message and leaves the file alone.
- **PDF / SVG:** never offered in `file_types` and never resized.

## 3. Metadata, EXIF orientation, and privacy

- **Before resizing:** `ImageUtility::getMetadata()` reads EXIF/IPTC data into
  memory so the FAL indexer can still receive metadata even when stripping
  profiles from the output file.
- **Storage setting respected:** `CoreResourceStorageEventListener::populateMetadata()`
  only writes extracted metadata to FAL if
  `$event->getFile()->getStorage()->autoExtractMetadataEnabled()` is enabled.
  This preserves privacy choices when a storage disables auto-extraction.
- **Stripping vs keeping profiles:**
  - `keep_metadata = '0'` (privacy/GDPR default): strips EXIF (including GPS),
    IPTC, XMP, and ICC profiles from the saved file while reducing size.
  - `keep_metadata = '1'`: appends `###SkipStripProfile###` to keep profiles
    and copyright/camera metadata (commonly enabled only for press/archive rule
    sets). Note: on GraphicsMagick, rotated images with `keep_metadata = '1'`
    have their EXIF orientation tag reset to normal so browsers do not double-rotate.
- **`causal/extractor` integration:** if `EXT:extractor` is loaded and
  `\Causal\Extractor\Utility\CategoryHelper` exists, `populateMetadata()` also
  triggers `CategoryHelper::processCategories()`.

## 4. PSR-14 Events

All events live in namespace `Causal\ImageAutoresize\Event`:

| Event | When dispatched | Public API |
| --- | --- | --- |
| `ProcessDefaultConfigurationEvent` | When `config/image_autoresize.config.php` does not exist and defaults are loaded | `getConfiguration(): array`, `setConfiguration(array): self` |
| `ProcessConfigurationEvent` | Every time configuration is read (`ConfigurationController::readConfiguration()`) | `getConfiguration(): array`, `setConfiguration(array): self` |
| `ImageResizedEvent` | After IM/GM creates the resized/converted temp file, before replacing the target | `getOperation(): string` (`'RESIZE'` or `'RESIZE_CONVERT'`), `getSource(): string`, `getDestination(): string`, `getNewWidth(): int`, `setNewWidth(int): self`, `getNewHeight(): int`, `setNewHeight(int): self` |

Example listener in a site package (`Classes/EventListener/ImageAutoresizeListener.php`):

```php
<?php

declare(strict_types=1);

namespace Vendor\Sitepackage\EventListener;

use Causal\ImageAutoresize\Event\ProcessConfigurationEvent;
use TYPO3\CMS\Core\Attribute\AsEventListener;

#[AsEventListener(identifier: 'sitepackage/image-autoresize-config')]
final class ImageAutoresizeListener
{
    public function __invoke(ProcessConfigurationEvent $event): void
    {
        $config = $event->getConfiguration();
        // Example: enforce environment-specific ceiling or directory override
        $config['max_width'] = '2560';
        $config['max_height'] = '2560';
        $event->setConfiguration($config);
    }
}
```

Ensure `Configuration/Services.yaml` autowires `Vendor\Sitepackage\Classes/*`
with `autoconfigure: true` so the `#[AsEventListener]` attribute is registered
(or declare the `event.listener` tag explicitly for TYPO3 v12 compatibility if
preferred).

## 5. TYPO3 v14 compatibility note

On TYPO3 v14+, `ext_localconf.php` registers two core Xclasses to support the
virtual configuration table `tx_imageautoresize` without creating a database
table:

- `Causal\ImageAutoresize\Xclass\V14\SchemaMigratorXclassed`
- `Causal\ImageAutoresize\Xclass\V14\TcaSchemaFactoryXclassed`

Be aware of this if another installed extension also Xclasses `SchemaMigrator`
or `TcaSchemaFactory` on TYPO3 v14.
