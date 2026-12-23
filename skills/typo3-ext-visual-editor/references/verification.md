# Verification and troubleshooting

## Acceptance checks

Run the project's asset build, cache flush, and available browser or lint
checks. Use `ddev` wrappers only when the project uses DDEV. Verify both
authenticated `Web > Edit` mode and normal unauthenticated frontend output.

| Check | Acceptance criterion |
| --- | --- |
| Package & caches | `friendsoftypo3/visual-editor` installed cleanly; TYPO3 caches flushed with no errors |
| Frontend regression | Unauthenticated visitors see normal HTML with no Visual Editor overlays or scripts |
| CSP compliance | Strict CSP remains intact outside edit mode; edit mode preserves nonces/hashes without `'unsafe-inline'` for scripts |
| `Web > Edit` module | Loads the target page in the backend frame with expected site styling |
| Inline text & RTE | `<f:render.text>` fields save to TCA columns and match frontend typography |
| Link handling | `Ctrl`/`Cmd` + click or middle mouse button follows links inside editable text |
| Editable images | `<f:image>` backed by `sys_file_reference` opens replace/crop/alt controls |
| Content elements | Drag-and-drop move shows drop indicator, `Ctrl` + drop copies, add/delete controls work |
| Nested containers | `b13/container` columns accept drops and additions inside the intended `txContainerParent` |
| Discovery helpers | Spotlight highlights all editable areas; "show empty" reveals empty fields |
| Permissions | Non-admin `be_groups` users can only access allowed pages/fields; hidden records follow `showHiddenRecordsOfTables` |
| Multi-domain login | Switching domains in multi-site setups retains the backend session |
| Multilingual view | TYPO3 v14 / 1.8.0+ "Multi language" view displays languages side by side and saves simultaneously |

Report changed files, effective configuration, editor notes, and any runtime
checks that could not be executed in the current environment.

## Symptom-based troubleshooting

| Symptom | First check |
| --- | --- |
| `Web > Edit` missing for editors | `be_groups` access to `web_edit` module and page permissions; clear caches |
| Field not clickable for inline edit | Replace raw `{record.field}` / `f:format.html` with `<f:render.text>` using the **DB column name** (check Content Blocks vendor prefix) |
| Error on missing field in `f:render.text` | Confirm exact TCA column name or set `optional="true"` when legitimately absent |
| Cannot drag/drop into a column | Confirm `<f:render.contentArea contentArea="{content.*}" />` (v14.2+) or `<f:mark.contentArea colPos="...">` (v13/legacy) |
| Container child drops land in wrong column or fail | Verify `txContainerParent="{record.uid}"` (or `{data.uid}`) and unique `colPos` values |
| Image not editable on click | Check for `<f:uri.image>`, raw `<img>`, or custom `<picture>` ViewHelper; switch to `<f:image>` with `sys_file_reference` |
| Hidden custom records vanish in edit mode | Add the table name to `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_editor']['showHiddenRecordsOfTables']` |
| Inline RTE styling differs from backend CKEditor | Styles live only in `contentsCss`; mirror required rules into frontend CSS and rebuild assets |
| Edit cues look wrong or clipped | Inspect `--ve-*` CSS custom properties, `overflow: hidden`, `z-index`, and direct-child selectors around `<ve-content-element>` |
| Multi-domain preview drops backend session | Install/configure `wapplersystems/multisite-belogin` and check cookie/domain settings |
| Save prompts to switch to a workspace | Autosave is disabled in config; enable autosave or train editors to work in a workspace |
| CSP errors in browser console | Verify custom CSP middleware preserves nonces/hashes in edit mode; do not add `'unsafe-inline'` for scripts |
| Wizard lacks frontend route context | Implement `ModifyNewContentElementWizardUrlParameterEvent` listener and consume parameters in `ModifyNewContentElementWizardItemsEvent` |
