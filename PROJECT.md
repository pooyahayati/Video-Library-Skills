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

## Current change: 0.2.0

The requested display name is **Video Library Skills**; its valid skill identifier is `video-library-skills`. Publish English instructions, descriptions and guides, add the requested author/MIT footer, and include all child entries and usage prompts directly in README. Upgrade the installed mother skill with recovery available.

Acceptance and execution plan:

1. Rename the skill directory, metadata, invocation examples, packaging and CI paths consistently. Preserve existing child identities and source evidence.
2. Translate all published documentation and display strings. Regenerate all 50 guides and the README table from the catalog. Retain schema-1 field names for compatibility and Persian keywords for routing.
3. Include the MIT license in source and the installable package, with separate third-party license boundaries.
4. Check the existing behavior suite, skill structure, links, regenerated output and clean extracted package. Scan the final source and extracted delivery tree with native Trivy before publication.
5. Publish the new version, verify CI and release assets, and migrate the local installation after checking for local changes. Retain the previous complete package outside discovery roots.

The change does not add dependencies, providers, candidate-execution behavior or new trust boundaries. Impact follows the explicit source graph: catalog/runtime text -> guide generator -> guides and README; skill identity -> packaging, CI and installation. The library CLI's required fields and behavior remain compatible. Existing tests cover the affected routing, admission and locking invariants; no duplicate wording tests are needed.

## Engineering evidence

Generated research, preflight, scan and test artifacts stay outside the product repository. Product tests and source documentation belong here. The initial release's independent behavioral review remains historical evidence for unchanged logic; each new delivery requires its own relevant source and artifact checks. See `VALIDATION.md` for completed checks and limits.
