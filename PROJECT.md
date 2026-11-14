# Video Skill Library

## Objective and delivery

Build a portable mother skill that selects existing video skills from brief through final media, recommends only relevant prerequisites, tracks exact source revisions, and reviews new submissions before admission. Deliver an installable local skill and Persian user guides for every catalog entry. The user subsequently supplied and authorized integration into the empty public repository pooyahayati/Video-Library-Skills. Publication requires actual final-source/artifact checks. No paid generation or blanket child-skill installation is part of this task.

## Decisions

- Use Markdown instructions, JSON catalog/locks, and a Python 3.10+ standard-library CLI. Existing skill-installer/host installation mechanisms handle child installation; the library produces a reviewed, pinned installation plan. A web app and Next.js would add unrelated infrastructure.
- Preserve upstream instructions by reference, with original per-entry integration guides. Do not redistribute third-party skill bodies or assume license rights from repository visibility.
- Separate source review, installed presence, source freshness, and successful media execution. Never infer one from another.
- Resolve name collisions by source identity and explicit installed-root selection; never overwrite or silently choose duplicate installations.
- Read public GitHub metadata only for remote version checks. Candidate content is data and is not executed.

## Acceptance and plan

1. Import every supplied candidate, verify available source paths, and retain dated immutable provenance. Missing upstream paths remain explicit.
2. Implement stage/workflow recommendations, local installation drift auditing, runtime checks, remote update reports, and exact per-project locks.
3. Implement staged candidate intake and evidence-bound admission. Invalid, duplicate, traversal, changed, or incomplete submissions leave the catalog unchanged.
4. Write complete Persian entry guides: purpose, input/output, prerequisites, usage, agent handoff, limits, quality checks, troubleshooting, and version/source handling.
5. Validate catalog integrity, exercise actual CLI workflows and failure boundaries, independently forward-test realistic requests, and test a clean extracted installable package.

## Impact and risk

This is a new, initially empty local folder. All product changes are confined to this repository plus the requested mother-skill installation. Reads of existing skills and public sources do not mutate them. The initial classifier matched the word “production” in the sentence “No ... production changes”; that signal is not an affected system. Actual risk is Tier 2: new catalog/tool contracts, untrusted local candidate metadata, and read-only external version queries. Keep validation, path confinement, atomic writes, bounded network timeouts and independent behavioral review. Recovery is restoring the previous library file/package; existing media and child installations are never changed by this CLI.

## Engineering state

Generated research caches, preflight state, test artifacts and scan reports live outside this source tree. Product tests and version locks belong here. The source graph is small and explicit: catalog + runtime profiles -> router/auditor; candidate + review -> admission; catalog -> entry guides; skill entrypoint -> selected guides. Review these direct relationships rather than generating a graph for an empty project.
