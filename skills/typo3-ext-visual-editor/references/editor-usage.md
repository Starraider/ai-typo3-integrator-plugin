# Editor usage

Use this reference when onboarding editors or documenting site-specific Visual
Editor workflows.

## Opening Visual Editor

Editors open the frontend editing view from the TYPO3 backend via the
**`Web > Edit`** (`web_edit`) module. Access requires appropriate `be_groups`
module, page, and TCA field permissions.

## Editing text, rich text, and links

- **Inline editing:** Left-click any editable text or rich-text field to edit
  directly inside the rendered page layout.
- **Opening links inside editable text:** Because a normal left-click activates
  inline editing, follow a link using **`Ctrl` / `Cmd` + click** or the
  **middle mouse button**.

## Editing images

- Click any editable image (rendered via `<f:image>` from a
  `sys_file_reference`) to open the image editing controls for replacing the
  asset, adjusting cropping, or updating alternative text.
- Images rendered via custom `<picture>` helpers or `<f:uri.image>` are not
  clickable for inline editing.

## Managing content elements

- **Move:** Drag a content element by its handle; a line indicator previews
  valid drop targets.
- **Copy:** Hold **`Ctrl`** while dropping a dragged element to create a copy
  instead of moving it.
- **Add / Delete:** Use the inline add (`+`) and delete controls attached to
  content element boundaries and content areas.
- Updates show immediately in the rendered layout without manual full-page
  reloads.

## Finding editable and empty fields

- **Spotlight:** Highlights all editable text, rich text, images, and content
  elements on the current page so editors can spot interactive areas quickly.
- **Show empty:** Toggles visibility of empty editable fields that would
  otherwise collapse or disappear on the frontend.

## Saving, autosave, and workspaces

- Save edits with the editor save control.
- **Autosave** is available only when enabled in the project's configuration.
- When autosave is disabled, the UI guides editors to switch to a TYPO3
  **workspace** to stage and review pending changes safely before publishing.

## Side-by-side multilingual editing

Introduced in `visual_editor` **1.8.0** for TYPO3 v14, the **"Multi language"**
view enables editing multiple language versions side by side directly in the
fully rendered frontend:

- Compare layout and text-length differences across languages in real time
  without switching back and forth between backend forms and preview tabs.
- Edit headlines, body text, and content elements inline inside each language
  column.
- Save pending changes across languages simultaneously.

## Accessibility

Visual Editor is designed to follow **WCAG 2.2 AA** accessibility practices,
including keyboard focus management, ARIA labels, and live regions for status
updates.
