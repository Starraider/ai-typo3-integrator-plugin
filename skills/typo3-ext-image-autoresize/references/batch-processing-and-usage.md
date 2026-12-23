# Batch processing and everyday usage

## 1. On-upload and replace lifecycle

`CoreResourceStorageEventListener` listens to four FAL events on **Local**
storages:

1. `SanitizeFileNameEvent`: predicts format conversion from
   `conversion_mapping` so target filename sanitization aligns with the output
   extension.
2. `BeforeFileAddedEvent`: resizes (and optionally converts) the temporary
   source file before it is moved into FAL storage, updating the final filename
   if the extension changed.
3. `AfterFileAddedEvent`: populates FAL metadata and runs `causal/extractor`
   category mapping when `autoExtractMetadataEnabled()` is true on the storage.
4. `AfterFileReplacedEvent`: resizes/converts files replaced via Filelist and
   updates metadata.

Editors receive TYPO3 backend flash messages for resized images, converted and
renamed images, transparent PNG skips, animated GIF skips, or write/resize
errors. In CLI or frontend requests, flash messages are suppressed.

When a format conversion happens (for example `photo.tif` → `photo.jpg`),
`ImageResizer` updates the existing FAL record via `renameFile()` +
`replaceFile()` (with rollback on error) so existing content references remain
intact.

Cumulative savings statistics (`images` count and `bytes` freed) are stored in
`public/typo3temp/.tx_imageautoresize` and displayed as an info banner in the
extension's **Configure** module.

## 2. Batch processing CLI (`imageautoresize:batchresize`)

Use `imageautoresize:batchresize` to resize images that bypassed upload hooks
(for example FTP/SFTP uploads, migrations, or legacy oversized `fileadmin/`
assets).

### Critical CLI pitfall: positional arguments, not `--options`

Upstream RST documentation mentions `--defaultDirectories` and
`--excludeDirectories`, **but `Classes/Command/BatchResize.php` actually defines
them as optional positional arguments (`InputArgument::OPTIONAL`)!**

Passing `--defaultDirectories=...` or `--excludeDirectories=...` fails with an
unknown option error. Use positional syntax instead:

```bash
# Signature
./vendor/bin/typo3 imageautoresize:batchresize [defaultDirectories] [excludeDirectories]

# 1. Process all watched directories from config/image_autoresize.config.php
./vendor/bin/typo3 imageautoresize:batchresize

# 2. Override watched directories with a specific comma-separated list
./vendor/bin/typo3 imageautoresize:batchresize "1:/user_upload/,1:/news/"

# 3. Keep watched directories, but exclude sensitive/non-editorial folders
./vendor/bin/typo3 imageautoresize:batchresize "" "1:/templates/,1:/logos/,1:/press/"

# 4. Override watched directories AND exclude a subfolder
./vendor/bin/typo3 imageautoresize:batchresize "1:/user_upload/" "1:/user_upload/archive/,1:/user_upload/print/"
```

Prefix with `ddev typo3` when the project uses DDEV.

### Behavior notes

- Note there is **no underscore** in the command namespace:
  `imageautoresize:batchresize` (not `image_autoresize:batchresize`).
- Automatically skips dotfiles (names starting with `.`) and `_recycler_`
  directories.
- Processes subdirectories recursively and expands `*` / `**` wildcards.
- **Usergroup rule sets are skipped** (`$backendUser === null`). Files matching
  a group-restricted rule set are not resized by the batch command.
- **No `--dry-run` flag exists** in `2.5.5` — files are modified in place.

## 3. Safety checklist before running batch resize

1. Confirm a **verified backup** of `fileadmin/` (and database if format
   conversions will rename `sys_file` records) exists.
2. Perform a **read-only inventory** of files that will be touched (dimensions,
   byte sizes, extensions, and folders — see
   [project image size audit](project-image-size-audit.md)).
3. Explicitly exclude non-editor folders such as `1:/templates/`, `1:/logos/`,
   `1:/icons/`, `1:/press/`, and `1:/print/` — especially when general
   `directories` is set to `'1:/'`.
4. Test first on a **development/staging copy** or narrow subfolder
   (`"1:/user_upload/test-batch/"`).
5. Confirm PHP CLI `memory_limit`, `max_execution_time`, and ImageMagick
   `policy.xml` can handle the largest existing files in the inventory.
6. Run `imageautoresize:batchresize` and inspect its console output for errors
   or unexpected conversions.

## 4. Scheduler task setup

`imageautoresize:batchresize` is registered with `schedulable: true`.

1. Open **System → Scheduler** and create a new task.
2. Choose **Execute console commands (scheduler)**.
3. Select `imageautoresize:batchresize`.
4. Provide optional positional values for `defaultDirectories` and
   `excludeDirectories` (always exclude template/print folders if `1:/` is
   watched).
5. Save and run a manual test on staging before enabling recurring execution.

Note: run the Scheduler cron under the same OS user that owns `fileadmin/` so
files remain writable for both CLI and web server processes.
