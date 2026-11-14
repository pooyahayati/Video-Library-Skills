# Runtime Diagnostics and Recovery

The mother skill coordinates diagnosis. Use the selected child's actual tools for media checks; do not build a second renderer or claim all 50 skills work because catalog validation passes.

## Separate the evidence levels

| Check | Establishes | Does not establish |
|---|---|---|
| `validate` | Catalog fields, provenance shape and required guide presence | A working engine or useful media |
| `audit --skill <id>` | Observed installations, duplicate names and resource hashes | Complete inventory if `inventory_issues` is nonempty; compatibility with every project |
| `doctor --profile <profile>` | Executable availability, successful version invocation and declared minimum versions | Engine packages, models, fonts, credentials, codecs, account credits or successful rendering |
| `verify-lock` | Selected installed resources still match the saved hash | Runtime compatibility or media quality |
| Child smoke check | The exact operation actually executed in the observed environment | Untested operations, platforms or provider accounts |
| Final media inspection | The file and properties actually checked | Unseen frames, unheard speech or untested imports |

`doctor` returns `pass: false` and exit 2 for missing/unusable tools, unknown constrained versions and versions below a declared minimum. A successful command remains `ready_to_render: false`; inspect the applicable requirements in its `profiles` output and run a relevant child operation. Profiles without executable checks, such as provider-only routes, do not prove account access.

An unreadable guide or unavailable explicit skill root appears in `inventory_issues` instead of silently being treated as absent. Incomplete inventory blocks resource locking until the issue is resolved or a narrower verified root is selected. A pending candidate is excluded from executable routing. `install-plan` returns exit 2 for blocked or review-required entries, while still printing the structured reason.

## Diagnose actual failures

1. Capture the operation, input path or existing remote job ID, exact command/tool version, exit state and relevant error. Keep credentials and private content out of shared reports.
2. Locate the failing layer: input, skill/package, runtime/dependency, provider/account, render, or output validation. Separate observed facts from suspected causes.
3. Preserve original media and existing jobs. Repair the smallest evidenced cause within the task's authorization. Use the selected version's help/reference, not a guessed command or an unrelated upgrade.
4. Re-run only the affected operation or check. Inspect the actual output. A new filename or exit zero alone cannot prove that the requested edit happened.
5. If the cause remains unresolved, report the blocker, evidence and concrete next action. Do not loop through speculative fixes or silently switch engines. Seek user input only when a missing asset, material preference, account access or new cost requires it.

| Symptom | Useful next check |
|---|---|
| Skill missing or duplicate | Resolve actual name/source/root; produce a pinned plan only for a needed missing package |
| Companion script missing | Inspect package layout at the exact revision, including sibling references |
| Executable missing, nonzero or too old | Select/install a compatible executable within authorization; re-run `doctor` |
| Header probe succeeds but render fails | Use the child's decode/render checks; inspect codecs, filters, fonts and actual input |
| Wrong duration, framing or absent audio | Compare the child's measured output properties with the confirmed brief |
| Corrupt or empty output | Check job completion, file size and media decode; keep the original and do not report success |
| Timeout or disconnected paid job | Recover the recorded job status before considering any new submission |
| Missing Persian glyphs or inaccurate speech | Inspect rendered text or listen to an actual sample; an installed font/model name is insufficient |
| Source-update request fails | Report `unknown`; do not infer freshness or mutate a locked installation |

For the cataloged FFmpeg child, its pinned guide provides `probe.py`, `check.py`, `look.py` and version-specific editing scripts. Read the selected guide and verify their interfaces before use. Use a dry-run when supported, write to a new output, inspect measured properties, and view frames after picture changes. These are child capabilities, not additional mother-skill CLI commands.

Report issues to the user briefly: **Problem**, **Observed cause or uncertainty**, **Action taken**, **Next step**. Do not expose raw internal logs unless they help resolve the problem. A planning or diagnosis result can be delivered while the media stage remains explicitly blocked.
