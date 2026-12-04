# Video Tools & Skills Library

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

## Current change: 0.4.0

Add an English usage-cost column to the child-skill table and provide meaningful free choices for paid stages. Keep the user in control of cost and capability tradeoffs while preserving the requested engine and deliverable.

Acceptance and execution plan:

1. Inspect all 50 cost descriptions and authoritative current provider/runtime sources; distinguish guide availability from actual API, engine and model costs.
2. Classify every entry Free/Paid/Mixed with dated sources. Add complete integration guides and immutable reference revisions for useful free alternatives; identify runtimes and composed recipes honestly.
3. Expose choices through the README, generated child guides and CLI. Free-only selection must not silently select paid/mixed routes, change engines, hide missing hardware or claim a weaker artifact is equivalent.
4. Preserve existing catalog/lock behavior. Require future Paid/Mixed intake to include a meaningful free option; reject incomplete coverage without modifying protected catalog state.
5. Verify cost selection/coverage, representative independent conversations, regenerated tables, links and extracted packaging. Scan final source and artifact with native Trivy, then publish and update the installed mother skill with a checked backup.

The catalog inspection limitation in the router was addressed by extracting and inspecting every entry's purpose, stage, profiles, source and cost fields, plus the complete affected validator/router/generator code. This adds local metadata and advisory selection, not provider calls or a new payment/remote-execution boundary. No runtime dependency or model is installed. Existing child source pins and execution evidence remain unchanged; alternative repositories are reviewed reference pins, not fabricated upstream agent skills. Tests follow the new budget/coverage behavior; no duplicate media render is needed for this catalog/instruction change.

## Engineering evidence

Generated research, preflight, scan and test artifacts stay outside the product repository. Product tests and source documentation belong here. The initial release's independent behavioral review remains historical evidence for unchanged logic; each new delivery requires its own relevant source and artifact checks. See `VALIDATION.md` for completed checks and limits.
