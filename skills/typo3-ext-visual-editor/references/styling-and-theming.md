# Styling and theming

## Frontend CSS is the source of truth for inline RTE

Visual Editor renders inline text and rich-text editing directly inside the
live frontend page, using the site's regular frontend CSS.

- Styles defined **only** inside CKEditor's `contentsCss` YAML configuration
  are **not** automatically loaded in Visual Editor.
- Mirror any custom rich-text typography, table, list, callout, or helper-class
  rules from `contentsCss` into the site package's frontend stylesheet so
  editing and published output match visually.
- Keep standalone CKEditor 5 toolbar/preset YAML changes under
  `typo3-rte-ckeditor`.

## Customizing edit cues with `--ve-*` CSS custom properties

Visual Editor exposes `--ve-*` CSS custom properties as a public styling API
so site themes can harmonize or override edit cues, borders, radii, and button
styling globally or per page section:

```css
:root {
  --ve-button-border-color: #3556e9;
  /* Override additional --ve-* tokens documented by your installed version */
}
```

- Visual Editor also inherits backend design tokens (borders, colors, radii,
  color scheme) so its chrome stays aligned with the active TYPO3 backend theme.
- Known examples documented in upstream releases include
  `--ve-button-border-color`, `--ve-button-radius`, and `--ve-ring-width`.
- **Always inspect** the installed extension's `README.md` ("Change the look of
  the edit cues") and stylesheets to confirm the exact token names available in
  your project's version before writing overrides.
- Scope overrides to a wrapper selector when only one section needs custom
  cues, or to `:root` for the whole site.

## `<ve-content-element>` wrapper and layout resilience

Visual Editor wraps or replaces single root nodes of content elements with
`<ve-content-element>` custom elements to attach action bars, drag handles, and
drop-zone indicators. Check site CSS for selectors that can break in edit mode:

- **Direct-child combinators (`>`)**: selectors targeting a specific HTML tag
  (for example `.grid > div`) can miss wrapped elements if styling assumes no
  wrapper element. Prefer class-based selectors where practical.
- **`overflow: hidden` / clipping**: containers that clip children can hide
  floating action bars or drop-line indicators.
- **Stacking contexts (`z-index`, `transform`, `isolation`)**: verify that
  overlays and toolbar controls remain clickable above adjacent cards, sticky
  headers, or hero backgrounds.
- After CSS adjustments, rebuild assets through the project's asset pipeline
  and inspect both edit mode and unauthenticated frontend rendering.
