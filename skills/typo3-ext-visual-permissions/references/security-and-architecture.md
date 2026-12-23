# Security and architecture

## Admin-only isolation

`visual_permissions` activates only for backend administrators and the user
sessions they preview via **View as**. Regular editors' backends and record
forms remain unchanged:

- `Wazum\VisualPermissions\Authorization\AdminAccess` runs after
  `typo3/cms-backend/authentication` and before
  `typo3/cms-backend/sudo-mode-interceptor`, returning HTTP `403` for any
  non-admin request hitting an `'access' => 'admin'` AJAX route.
- `AnchorEmittingFieldContainer` exits immediately with TYPO3's unmodified
  `parent::render()` output whenever the current backend user is not an
  administrator.

## Sudo mode protection

All nine write AJAX routes enforce TYPO3's `sudoMode` using the core
`be.userManagement` group:

- `visual_permissions_allow_fields`
- `visual_permissions_allow_file_operations`
- `visual_permissions_allow_modules`
- `visual_permissions_allow_page_types`
- `visual_permissions_allow_tables`
- `visual_permissions_allow_values`
- `visual_permissions_mount_folders`
- `visual_permissions_mount_pages`
- `visual_permissions_write_other_permissions`

Sharing the `be.userManagement` group with core `be_groups` editing ensures a
single password confirmation covers both Visual Permissions and classic group
record edits.

## Read-only `WriteGuard` during permission mode

`Wazum\VisualPermissions\DataHandling\WriteGuard` registers on both
`processDatamapClass` and `processCmdmapClass` to prevent accidental content
edits while inspecting or changing permissions:

- While permission mode is on, **all** `cmdmap` commands are cleared and
  refused.
- Ordinary `datamap` saves are cleared and refused, logging `"Records are not
  saved while permissions are edited"` to the TYPO3 system log.
- Two narrow exceptions are allowed:
  1. Internal `DataHandler` writes explicitly approved by `visual_permissions`
     via `WriteGuard::allow($dataHandler)`.
  2. Updates targeting **only** the `pages` table and **only** page-permission
     columns (`perms_userid`, `perms_groupid`, `perms_user`, `perms_group`,
     `perms_everybody`, `editlock`), allowing the core **Permissions** module to
     function while visual permission mode stays enabled (`0.2.0+`).

Turn off **Edit permissions** (`Ctrl/Cmd + Shift + U`) before editing ordinary
records or page content.

## Server-side validation and `DataHandler` persistence

- Every permission write goes through TYPO3 `DataHandler` (`Records`) rather
  than bypassing hooks or audit logs.
- All verdicts (`AccessVerdict`) are computed server-side; the client only
  renders them and tracks unsaved `pending` marks.
- Admin-only tables and fields cannot be granted to a backend group (`0.2.0+`).
- Explicit-allow values (`explicit_allowdeny`) are validated against TCA
  `authMode = explicitAllow` items, excluding dividers.
- Page types (`pagetypes_select`) are validated against `pages.doktype` TCA
  items, excluding dividers.
- Paths sent from the browser are validated with TYPO3's own URL sanitizer.

## Standard database column mapping

Every permission edited through Visual Permissions maps directly to standard
TYPO3 columns (no custom tables):

| Area | TYPO3 table / column(s) |
| --- | --- |
| Modules | `be_groups.groupMods` |
| Page mounts | `be_groups.db_mountpoints` |
| File mounts | `be_groups.file_mountpoints`, `sys_filemounts` (`pid = 0`) |
| File operations | `be_groups.file_permissions` |
| Table reach | `be_groups.tables_select`, `be_groups.tables_modify` |
| Fields | `be_groups.non_exclude_fields` |
| Explicit-allow values | `be_groups.explicit_allowdeny` |
| Page types | `be_groups.pagetypes_select` |
| Other permissions | `be_groups` remaining columns (`hidden`, `subgroup`, `allowed_languages`, `category_perms`, `mfa_providers`, `workspace_perms`, `availableWidgets`, `custom_options`, `TSconfig`, `tsconfig_includes`, plus custom extension columns) |

## FormEngine integration notes

In `ext_localconf.php`, the extension registers:

- `AnchorEmittingFieldContainer` on `nodeRegistry[1788400000]` for
  `singleFieldContainer` (priority `40`) to emit field anchors and verdict
  metadata for administrators.
- `SwitchedValues` FormDataProvider on `tcaDatabaseRecord` (depending on
  `DatabaseRecordOverrideValues`, before `DatabaseRecordTypeValue`).
- Backend stylesheet path `EXT:visual_permissions/Resources/Public/Css/`.

Version `0.3.1` guards against third-party FormEngine elements that return
`null` instead of a string for `$result['html']` (for example custom QR code
fields). If another extension overrides `singleFieldContainer` at priority
`>= 40`, verify field anchors still render in edit mode.
