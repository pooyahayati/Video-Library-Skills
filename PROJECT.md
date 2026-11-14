# Video Library Skills

## Objective

Maintain a portable mother skill that selects existing video skills from brief through final media, recommends relevant prerequisites, tracks exact source revisions and reviews new submissions before admission. The deliverable is an installable local skill with a complete user and agent guide for each catalog entry, published in `pooyahayati/Video-Library-Skills`.

## Architecture and invariants

- Markdown instructions, JSON catalogs and locks, and a Python 3.10+ standard-library CLI. The library returns reviewed installation plans; the host's installer handles actual child installation.
- Original integration guides refer to upstream sources. Third-party skill bodies are not bundled, and public visibility is not a license grant.
- Source review, installed presence, upstream freshness and successful media execution are separate evidence states.
- Resolve name collisions through source identity and an explicit installed-root choice. Never overwrite local edits or silently choose among duplicates.
- Remote version queries read public GitHub metadata with bounded requests. Candidate content is inspected without execution.
- Validate paths and source identities, bind admission to exact candidate/guide/source bytes, and preserve a backup before a catalog write. Use one catalog writer at a time.
- Engine-native lockfiles remain responsible for engine dependencies. No blanket engine, Next.js or provider installation is implied.

## Current change: 0.3.0

Deeply evaluate the skill in the execution environment, correct reproduced diagnostic failures, and make user needs discovery the first stage. Identify the goal and requirements, ask useful questions only when needed, propose the video structure, and give the user a very brief headed-bullet production route. Keep all product instructions in English and preserve the requested display name and author/MIT footer.

Acceptance and execution plan:

1. Reproduce missing-runtime, malformed-data, pending-candidate and incomplete-inventory failures before correcting them. Keep useful evidence and actionable error states.
2. Add needs discovery, proposed structure, concise route reporting and diagnostic/recovery instructions. Exercise realistic ambiguous, planning-only and engine-constrained requests with independent forward testing.
3. Run a bounded local media workflow using a complete, pinned child package staged outside discovery roots. Test a successful output and intentional media/input failures; preserve source files and record exact scope.
4. Run relevant regressions, validate metadata and links, regenerate guides and check an extracted installable package. Scan final source and extracted delivery with native Trivy.
5. Publish the new version, verify CI/assets and update the installed mother skill with a checked backup outside discovery roots.

The change adds no dependency or provider and does not execute candidate content. It uses existing child media tooling instead of duplicating a renderer or media validator. The mother CLI still runs only fixed diagnostic commands with argument arrays and timeouts. Explicit failure exit codes and stricter malformed-data rejection are intentional behavior changes, documented in diagnostics and the changelog. Catalog schema 1 and existing resource locks remain supported.

Regression coverage follows reproduced defects; previous admission-preservation checks remain. The seed test's old assertion that all children are unverified is reconciled with the actual FFmpeg execution: require exactly that entry to have revision-bound scope and explicit untested limitations. This is a data-evidence update, not a reduction in runtime verification requirements. No paid service or persistent child installation is authorized by this evaluation.

## Engineering evidence

Generated research, preflight, scan and test artifacts stay outside the product repository. Product tests and source documentation belong here. The initial release's independent behavioral review remains historical evidence for unchanged logic; each new delivery requires its own relevant source and artifact checks. See `VALIDATION.md` for completed checks and limits.
