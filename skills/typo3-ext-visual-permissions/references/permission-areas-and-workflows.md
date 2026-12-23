# Permission areas and workflows

## Toolbar controls and shortcuts

After logging in as a backend administrator, three controls appear in the TYPO3
toolbar:

- **Backend group** picker: searchable list of `be_groups` records showing
  recently shown groups, subgroup inheritance count, disabled status, and a
  **New group** action.
- **Edit permissions** toggle (default `Ctrl/Cmd + Shift + U`): switches visual
  permission mode on and off. When switched on, a tab stands over each area:
  **Modules**, **Page mounts**, **File mounts**, **Records and fields**, and
  **Other permissions**. Selecting a tab focuses that area and fades the others.
- **View as …** (default `Ctrl/Cmd + Shift + V`): opens a searchable list of
  active non-admin `be_users` (`admin = 0`) with group counts and recently
  viewed users.

If the stored session references no group, visual permissions start switched
off.

## Two-sided card and draft model

Every area behaves like a card with two sides:

- **Front (`Preview`):** shows what the selected group currently has. Click an
  item to mark it for removal or disallowing.
- **Back (`Assign`):** shows what can be added. Open the back using the area's
  flip button: **Allow modules**, **Add page mounts**, **Add file mounts**, or
  **Allow fields**.

Draft lifecycle rules:

- **Per scope:** each area maintains its own pending changes independently.
- **Per group:** switching to another group discards the current draft.
- **In memory only:** drafts do not survive page reloads or navigation.
- **Explicit save:** nothing is written until clicking **Allow**, **Remove**,
  **Disallow**, **Add**, or **Apply** in the card foot. **Cancel** discards
  marked items.
- **Failure preservation:** if TYPO3 rejects or fails a write (for example due
  to an expired session or server error), pending marks remain on screen with
  an error message so work is not lost.

Permissions granted by a subgroup are marked **inherited** and must be changed
on that owning subgroup rather than on the child group.

## The five permission areas

### 1. Modules (`be_groups.groupMods`)

Inspects and edits module access directly in the backend module menu.

- **Parent auto-allow:** allowing a submodule automatically allows its required
  parent modules so the group can reach it in the menu; the UI reports the
  extra parent titles (`alsoAllowed`).
- **Child cascade on removal:** removing a parent module removes its child
  submodules as well.
- **Outside the sidebar:** the sidebar displays two levels; use **Choose
  modules outside the menu** to toggle allowable modules registered outside the
  visible menu hierarchy.

### 2. Page mounts (`be_groups.db_mountpoints`)

Inspects and edits mounted page branches directly in the page tree.

- Non-existent pages cannot be mounted.
- `PageVisibility` checks mounted pages against `pages.perms_everybody` and
  `pages.perms_groupid` + `pages.perms_group` for `Permission::PAGE_SHOW`. When
  a mounted page is invisible to the group, the panel lists the unseen page(s)
  and links directly to their page permissions.
- While visual permission mode is active, you can fix page permissions in the
  core **Permissions** module without turning visual permissions off (see
  [security and architecture](security-and-architecture.md)).

### 3. File mounts (`be_groups.file_mountpoints`, `sys_filemounts`) and file operations (`be_groups.file_permissions`)

Inspects and edits folder access directly in the folder tree.

- **Existing writable mount reuse:** mounting a folder that already has a
  `sys_filemounts` record reuses the first writable mount (`read_only = 0`,
  ordered by `sorting`).
- **New mount creation:** mounting a folder with no writable `sys_filemounts`
  record prompts for a display name and creates a new `sys_filemounts` record
  on `pid = 0`.
- **Missing storages/folders:** mounts pointing to missing storages are omitted
  from the folder tree, and missing folders/storages cannot be mounted.
- **File operations:** file/folder action permissions apply globally across all
  file mounts for the group. Open **Choose file operations** at the foot of the
  **File mounts** card to edit `be_groups.file_permissions` in one dialog.

### 4. Records and fields (`tables_select`, `tables_modify`, `non_exclude_fields`, `explicit_allowdeny`, `pagetypes_select`)

Open any record (for example a page or content element) with **Records and
fields** active.

- **Table reach band:** displayed above the form with three levels — **No
  Access**, **Read**, or **Read & Write**. Setting **Read & Write**
  automatically requires `tables_select` alongside `tables_modify`. Clicking the
  already-active level performs no write.
- **Empty-form explanations:** when the group cannot edit the table or has only
  **Read** access (so it cannot open the edit form), or has edit access with no
  allowed fields on that record yet, the band states the reason explicitly.
- **Flipping the form:** press **Allow fields** at the end of the record form
  button row (in `0.3.0+`, this replaced the older "Assign permissions" button
  next to **Close**). The **Assign** side offers **Allow all on this tab** and a
  **Show** menu (**Identifiers**, **List only**).
- **Explicit-allow values and page types:** fields configured with
  `authMode = explicitAllow` (such as `tt_content.CType`, via **Choose page
  content types**) and `pages.doktype` (via **Choose page types**) expose
  value-level dialogs writing to `explicit_allowdeny` and `pagetypes_select`.
- **Other record types in inline/file fields:** fields belonging to child
  record types not shown on the currently opened record appear under **"Only on
  other kinds of …"**.

#### Field verdict squares

Each field shows a square at the end of its heading derived server-side from
the `AccessVerdict` enum:

| Verdict (`AccessVerdict`) | UI title | Meaning |
| --- | --- | --- |
| `allowed` | Allowed | Group itself may edit this field. |
| `denied` | Not allowed | Group may not edit this field. |
| `inherited` | Inherited | Allowed via one or more subgroups; change it on that subgroup. |
| `allowedAndInherited` | Allowed, and inherited | Allowed on this group and via a subgroup; disallowing it here keeps it allowed through the subgroup. |
| `adminOnly` | Administrators only | Only administrators see this field; it cannot be granted to a group. |
| `neverEditable` | Read-only | Field is read-only for everyone; permissions cannot change it. |
| `notApplicable` | Open to all editors | TYPO3 defines no `exclude` permission for this field; any editor who can edit the table can edit it. |

Hover or press a field's square to open its info card:

- **Subgroups that allow it:** lists the subgroup(s) that directly hold the
  permission in the inheritance chain. Press **Show group** to switch straight
  to that subgroup on the same record form.
- **Other groups that allow it:** lists every other backend group granting the
  field (`0.3.0+`), avoiding manual checks across all groups.

### 5. Other permissions

Opens the remaining `be_groups` columns in a side panel alongside the current
screen:

- Core columns: `hidden`, `subgroup`, `allowed_languages`, `category_perms`,
  `mfa_providers`, `workspace_perms`, `availableWidgets`, `custom_options`,
  `TSconfig`, `tsconfig_includes`.
- Custom columns added by third-party extensions to `be_groups` (`0.2.0+`).

Columns already managed by the other four areas (`groupMods`, `db_mountpoints`,
`file_mountpoints`, `file_permissions`, `tables_select`, `tables_modify`,
`non_exclude_fields`, `explicit_allowdeny`, `pagetypes_select`) plus `title`
and `description` are excluded from this panel.

## Verifying with View as

1. Press **View as …** (`Ctrl/Cmd + Shift + V`) and choose an active non-admin
   user (`admin = 0`, enabled via TYPO3 enable fields) belonging to the group.
2. The backend switches to that user's session so you can verify actual module
   access, trees, and record forms.
   - If the user has no accessible backend module, Visual Permissions shows a
     **No module access** notice (`NoAccessibleModule`).
   - If the user has no accessible page, `NoAccessiblePage` handles the landing
     redirect gracefully.
3. Press **Leave user view** or `Ctrl/Cmd + Shift + V` again to return to your
   administrator session and the exact screen you were on.
4. If the backend cannot switch to the selected user, a notice reports the
   failure (`The backend could not switch to this user`).
