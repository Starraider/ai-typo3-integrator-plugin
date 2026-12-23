# Project image size audit (mandatory before configuring limits)

`causal/image_autoresize` resizes and overwrites original files **destructively**
on upload (and in place during batch runs). Before writing `max_width`,
`max_height`, or `max_size`, audit what the TYPO3 project actually renders and
what non-web assets live in `fileadmin/`.

## 1. Investigation checklist

Run these searches from the project root (adjust paths to match your
sitepackage under `packages/` or `src/`).

### Fluid templates, partials, layouts, and Content Blocks

Look for explicit dimensions, `maxWidth`/`maxHeight`, `cropVariant`,
`<picture>`, `srcset`, `sizes`, and lightbox links:

```bash
rg -n -g '*.html' -g '*.fluid.*' \
  '(f:image|f:uri\.image|f:media|maxWidth|maxHeight|cropVariant|srcset|data-sizes|lightbox|glightbox|fancybox)' \
  packages/ config/ Resources/ 2>/dev/null
```

Record:

- Largest `width`, `maxWidth`, `height`, `maxHeight` passed to ViewHelpers.
- Highest width descriptor (`w`) in `srcset` attributes (e.g., `1920w`, `2560w`, `3840w`).
- Fullscreen hero, slider, stage, background-image, or parallax templates where
  images span `100vw`.
- Lightbox / gallery links (`f:uri.image` without width caps or pointing to the
  original file).

### TypoScript, Site Sets, and extension settings

Inspect TYPO3 rendering constants, responsive image presets, SEO/social image
dimensions, and third-party extensions (`EXT:news`, `bootstrap_package`,
`t3g/blog`, `mask`, `container`, etc.):

```bash
rg -n -g '*.typoscript' -g '*.tsconfig' -g '*.yaml' -g '*.yml' -g '*.txt' \
  '(maxW|maxH|maxWidth|maxHeight|width\s*=|height\s*=|og:image|twitter:image|responsiveimage|lightbox|gallery|media\.|images\.)' \
  packages/ config/ 2>/dev/null
```

Also inspect installed site-package or theme defaults in `vendor/` read-only if
the project inherits rendering settings (for example Bootstrap Package's
`page.theme` image widths or `EXT:news` `maxWidth`).

### TCA and Content Block `cropVariants`

Crop variants determine how much source resolution editors need **before**
cropping:

```bash
rg -n -g '*.php' -g '*.yaml' -g '*.yml' \
  '(cropVariants|allowedAspectRatios|cropArea|maxWidth|maxHeight)' \
  packages/ config/ 2>/dev/null
```

Check for extreme aspect ratios:

- A panoramic `21:9` or `3:1` hero crop of a `3:2` photo discards vertical pixels.
  If a `1920 px` wide crop comes from a portrait-friendly source or wide banner,
  extra source width prevents upscaling.
- Conversely, a square `1:1` avatar crop from a wide `16:9` photo only keeps
  56% of the original width.

### CSS / SCSS / Tailwind layout constraints

Find maximum content container widths, full-bleed sections, aspect ratios, and
CSS background images:

```bash
rg -n -g '*.css' -g '*.scss' -g '*.sass' -g '*.js' -g '*.ts' \
  '(max-width|container|aspect-ratio|object-fit|background-image|100vw|min-height:\s*100vh)' \
  packages/ assets/ src/ 2>/dev/null
```

### FAL storage structure and existing oversized assets

Check configured `sys_file_storage` records (confirm `driver = 'Local'` and
storage UIDs) and list top-level `fileadmin/` folders so you can separate:

- **Editorial web folders** (e.g., `1:/user_upload/`, `1:/news/`, `1:/content/`)
- **Press / print / high-res download folders** (e.g., `1:/press/`, `1:/downloads/`, `1:/print/`)
- **Static theme, logo, icon, or template folders** (e.g., `1:/templates/`, `1:/logos/`, `1:/icons/`)

Where CLI tools are available, run a **read-only** inventory of existing large
images (never modify files during the audit):

```bash
# Optional ImageMagick inventory (read-only) — top 30 largest raster images in fileadmin
find public/fileadmin -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.tif' -o -iname '*.tiff' -o -iname '*.webp' \) \
  -size +400k -exec identify -format '%b %wx%h %i\n' {} + 2>/dev/null | sort -hr | head -n 30
```

If `identify` is unavailable, inspect via PHP `getimagesize()` (in a one-line
read-only command, using `ddev exec` when the project uses DDEV) or query
`sys_file` joined with `sys_file_metadata` for `width`, `height`, `size`, and
`identifier`.

## 2. How to derive maximum image sizes

Apply these rules from the evidence above:

1. **Start from the largest rendered web slot.**
   - Take the widest rendered width (CSS container, Fluid `maxWidth`, or `srcset`
     maximum) — typically `1200–1440 px` for content columns, `1920 px` for
     full-width desktop stages, and `2560 px` for Retina/4K heroes.
2. **Apply a realistic DPR and crop headroom factor.**
   - Standard content/editorial sites: `largest rendered width × 1.5` to `× 2`
     (capped reasonably for storage and memory, commonly `1920–2560 px`).
   - High-resolution Retina hero/photography sites: `2560–3200 px`.
   - When heavy cropping occurs (e.g., `16:9` or `21:9` crop from `3:2` upload,
     or manual editorial zoom/focal crop), add ~20–30% headroom so TYPO3's crop
     tool does not upscale the source.
3. **Avoid the asymmetric `max_width` / `max_height` trap.**
   - Extension defaults are `max_width = '1920'`, `max_height = '1080'`. That
     **tightly shrinks portrait images**: a vertical `3000 × 4000` photo gets
     clamped to `810 × 1080`!
   - Prefer a **symmetric bounding box** (for example `2560 × 2560` or
     `1920 × 1920`) paired with **`max_size`** (pixel area in megapixels, e.g.,
     `'4M'` or `'6M'`) when both portrait and landscape photos are used.
   - Note how `max_size` works in `ImageResizer`: if `width × height > max_size`,
     it computes `factor = sqrt(max_size / (width × height))` and caps both
     `max_width` and `max_height` while preserving aspect ratio.
4. **Never forget non-web exceptions.**
   - **Press/print/download originals:** give them a dedicated rule set (e.g.,
     `1:/press/` with `max_width = '4000'`, `max_height = '4000'`, or omit that
     folder from monitored `directories`).
   - **Templates/logos/UI assets:** exclude from `directories` and from
     `imageautoresize:batchresize` exclusions.
   - **Social / OG images:** confirm `1200 × 630` (or `1200 × 1200`) fits easily
     inside the general box.
5. **Choose `threshold` and `file_types` conservatively.**
   - Only process raster formats actually configured in
     `$GLOBALS['TYPO3_CONF_VARS']['GFX']['imagefile_ext']` (`pdf` and `svg` are
     always excluded).
   - Set `threshold` with `K` or `M` (for example `'300K'` or `'400K'`) so
     already-optimized images are skipped untouched. **Never use `'B'` suffix.**
   - Keep `resize_png_with_alpha = '0'` unless you specifically want transparent
     PNGs processed (they risk losing transparency).
   - Consider `webp` carefully: verify your TYPO3 `GFX` processor and
     `imagefile_ext` support WebP cleanly before adding it to `file_types` or
     `conversion_mapping`.

## 3. Reference sizing bands (starting points only)

Always override these with the project's audited values:

| Project profile | Example `max_width` / `max_height` | Example `max_size` | Typical `threshold` |
| --- | --- | --- | --- |
| Compact corporate / blog (`maxW` ≤ 1200 px, no 2x hero) | `1600` × `1600` | `3M` | `300K` |
| Standard responsive site (1920 px hero, 1200–1440 px content) | `1920` × `1920` | `4M` | `300K`–`400K` |
| Retina / editorial / gallery site (2x hero or lightbox) | `2560` × `2560` | `6M` | `400K`–`500K` |
| Press / print download folder (separate rule set) | `4000` × `4000` (or excluded) | `16M` | `1M` |

## 4. Image Size Audit Report template

Present this compact summary before writing `config/image_autoresize.config.php`:

```markdown
### Image Size Audit Report

- **Largest rendered web slots:**
  - Hero / stage: `<px>` (source: `<file:line>`)
  - Content column: `<px>` (source: `<file:line>`)
  - Lightbox / gallery: `<px>` (source: `<file:line>`)
  - OG / social image: `<px>` (source: `<file:line>`)
- **Largest cropVariant / extreme aspect ratio:** `<variant, ratio, min source width>` (source: `<file:line>`)
- **DPR / headroom assumption:** `<1x / 1.5x / 2x + crop margin>`
- **Existing large files in `fileadmin/`:** `<count, largest dimensions & byte size, or "not accessible">`
- **FAL storages:** `<uid, driver, basePath>`
- **Folder & group exceptions:**
  - Monitored: `<e.g. 1:/user_upload/>`
  - Excluded / untouched: `<e.g. 1:/templates/, 1:/logos/>`
  - Special rule sets: `<e.g. 1:/press/ -> 4000×4000>`
- **Proposed `config/image_autoresize.config.php` values:**
  - `directories`: `...`
  - `file_types`: `...`
  - `threshold`: `...`
  - `max_width` × `max_height`: `...`
  - `max_size`: `...`
  - `auto_orient`: `...`
  - `keep_metadata`: `...`
  - `resize_png_with_alpha`: `...`
  - `conversion_mapping`: `...`
```

Wait for user confirmation when the audit uncovers ambiguous trade-offs (for
example, high-res print downloads mixed inside `1:/user_upload/`, 4K vs 2K hero
budgets, or keeping EXIF/IPTC metadata for copyright vs GDPR stripping).
