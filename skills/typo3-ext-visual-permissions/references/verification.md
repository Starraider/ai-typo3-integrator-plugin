# Verification and troubleshooting

## Acceptance checks

Run checks against a development or staging TYPO3 instance first. Prefix CLI
commands with `ddev` only when the project uses DDEV.

| Check | Acceptance criterion |
| --- | --- |
| Package & caches | `wazum/visual-permissions` installed on TYPO3 `^13.4 \|\| ^14.3` and PHP `^8.2` with `typo3/cms-beuser` active; TYPO3 caches flushed without errors |
| Admin vs editor isolation | Toolbar controls appear for administrators; regular non-admin editors see standard TYPO3 UI with no Visual Permissions overlays or AJAX write access (`403` on admin routes) |
| Extension settings | `animation`, `shortcut.toggle`, `shortcut.switchUser`, and `shortcut.show` behave as configured using nested `['shortcut'][...]` keys in `settings.php` |
| Two-sided cards & drafts | Toggling items queues changes in memory without saving; **Cancel** or switching groups clears drafts; clicking **Allow**/**Remove**/**Disallow**/**Add**/**Apply** prompts sudo mode (`be.userManagement`) when required and persists to `be_groups` |
| Modules | Submodule grant auto-allows required parents (`alsoAllowed` notice); parent removal removes child modules; **Choose modules outside the menu** works |
| Page mounts | Mounted branches appear in the page tree; unseen pages lacking `PAGE_SHOW` trigger a warning with a link to page permissions |
| File mounts & operations | Existing writable `sys_filemounts` records are reused; new mounts prompt for a name and save to `pid = 0`; **Choose file operations** updates `be_groups.file_permissions` |
| Records & fields | Table reach band (**No Access** / **Read** / **Read & Write**) works; **Allow fields** flips the form; verdict cards show **Subgroups that allow it** (**Show group**) and **Other groups that allow it**; `CType` and `doktype` dialogs save |
| Other permissions | Side panel renders core and third-party `be_groups` columns and saves changes |
| `WriteGuard` | Ordinary record saves/commands are blocked while permission mode is on, while core **Permissions** module updates on `pages` permission columns still succeed |
| **View as** | Switches to an active non-admin `be_users` account, reflects the edited permissions live, and returns to the exact previous screen via **Leave user view** or `Ctrl/Cmd + Shift + V` |
| Clean uninstall (if tested) | Removing the extension leaves all `be_groups` and `sys_filemounts` permissions intact |

Report changed files, effective extension settings, modified groups or mounts,
and any runtime checks that could not be executed in the current environment.

## Symptom-based troubleshooting

| Symptom | First check / resolution |
| --- | --- |
| Toolbar controls missing | Confirm you are logged in as a backend **administrator**, `visual_permissions` is active, `typo3/cms-beuser` is installed, and TYPO3 caches are flushed |
| `"Records are not saved while permissions are edited"` | Expected `WriteGuard` behavior while **Edit permissions** is switched on. Toggle permission mode off (`Ctrl/Cmd + Shift + U`) before saving ordinary records. Only core **Permissions** module changes on `pages` permission columns bypass this guard |
| Save fails or session expires, marks stay on screen | Expected draft preservation. Re-authenticate (or confirm `be.userManagement` sudo mode prompt) and click the save action again |
| Shortcut settings in `settings.php` have no effect | Check array nesting: TYPO3 expects `$GLOBALS['TYPO3_CONF_VARS']['EXTENSIONS']['visual_permissions']['shortcut']['toggle']`, not a flat `'shortcut.toggle'` key. Ensure value is a single character and flush caches |
| Card flip animation does not run | Check `animation` extension setting and whether the browser/OS has `prefers-reduced-motion` enabled |
| Cannot disallow an inherited field | Check the field's square card under **Subgroups that allow it**. Click **Show group** to jump to the subgroup that owns the permission and change it there; for `allowedAndInherited`, disallowing on the child only removes the direct entry |
| Field shows `adminOnly`, `neverEditable`, or `notApplicable` | `adminOnly`: cannot be granted to groups; `neverEditable`: read-only for everyone; `notApplicable`: no TCA `exclude` flag, so every editor with table write access can already edit it |
| Record form is empty when previewing a group | Read the band above the form: the group may have **No Access**, **Read** only (cannot open edit forms), or edit access with no allowed fields yet on that record |
| Mounted page does not appear for editors | Check the unseen-page warning in **Page mounts**. Grant `PAGE_SHOW` to the group (or everybody) via the linked core **Permissions** module |
| File mount prompts for a name or folder is missing | No writable (`read_only = 0`) `sys_filemounts` record exists yet for that folder — provide a label to create one on `pid = 0`. Missing storages/folders are excluded and cannot be mounted |
| Custom extension field breaks record form for admin | Ensure `wazum/visual-permissions` is `>= 0.3.1` (handles FormEngine elements returning `null` HTML). Also check whether another extension overrides `singleFieldContainer` at priority `>= 40` |
| Expected user missing from **View as …** list | **View as** lists only enabled, non-admin (`admin = 0`) `be_users` records |
| **View as** shows `"No module access"` or cannot switch | Confirm the target group has at least one accessible module (via **Modules**) and page mount; check TYPO3 backend logs if switching itself fails |
| Looking for the old `"Assign permissions"` button | Replaced in `0.3.0` by **Allow fields** at the end of the record form button row |
