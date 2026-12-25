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

## Current release 0.7.0

The [planner](skills/video-library-skills/references/shot-planning.md) keeps the requested engine separate from rehearsal, appearance transfer and editing. The [local assembly guide](skills/video-library-skills/references/local-production.md) covers changed evidence, per-shot silence and review of long holds. Use the paired check with Video Directing 0.10.0.

## Previous release 0.6.0

The [shot planning guide](skills/video-library-skills/references/shot-planning.md) separates original recordings, motion rehearsals, appearance pilots and accepted takes. Use Video Directing 0.9.0 to issue a v2 cut alongside the approved production plan. The library checks the plan, selected takes, sound and file identity before assembly. Re-export legacy cuts after review. The planner makes no network calls or installations.

## Previous release 0.5.0

The [local production route](skills/video-library-skills/references/local-production.md) receives a reviewed cut from Video Directing 0.8.0. The library checks prerequisites and supports authorized media inspection, assembly and export checks through native tools. The agent reviews creative decisions and the actual film. Optional engines are installed independently.

Review the two Sterling Chin skills and the user's twelve named video-workflow candidates. Admit only useful new identities, keep existing source pins unless a complete upgrade is reviewed, and deliver a per-skill English report with costs, free alternatives and concrete execution limits.

Acceptance and execution plan:

1. Inspect immutable entrypoints, companion code, licenses and current decision-critical provider documentation. Reconcile the nine existing identities instead of duplicating them.
2. Stage five new packages outside the product. Admit useful entries through the existing source/guide-bound intake; retain static-review findings and leave runtime verification false.
3. Add complete generated guides, conditional prerequisites, research/script/production/video routes, and meaningful no-fee research and media alternatives. Do not run candidate code, upload assets, purchase usage or replace installed child skills.
4. Verify admission integrity, free/offline routing, original source-pin preservation, guide/table generation and the portable archive. Record exact checks and remaining limits in the review report and validation history.

Impact: catalog data drives selection, generated guides and README tables; runtime profiles supply advisory prerequisites. No provider integration, command executor or credential handling is added. The initial router's production/control-plane signal came from the submitted skill name, not a live environment change; inspected facts are a local bounded feature with public data (Tier 1). The required cross-area plan uses direct catalog/generator/validator/test inspection. All affected catalog fields are read in full through JSON parsing; no conclusion relies on the router's truncated catalog scan. Existing pins and media evidence remain protected. Git and intake backups support rollback; operational evidence stays outside product source.

## Previous change: 0.4.0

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
