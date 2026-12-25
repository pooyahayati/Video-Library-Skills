# Changelog

## 0.7.0 - 2026-12-25

- Route named tools in English or Persian and preserve offline and free-only constraints. Separate the chosen graphics engine from the tool used for a rehearsal, an appearance trial or an edit.
- Give pending and rejected pilot decisions priority over older approval flags.
- Check files referenced by new v2 handoffs from Video Directing 0.10.0. Verify per-shot silence in the mix and decoded movie. Surface long holds for human review.

## 0.6.0 - 2026-12-23

- Choose a route per shot, estimate disk and rendering needs from a measured sample, and distinguish unknown cost or device data from permission to execute.
- Support lightweight Blender rehearsals. Preserve original product marks, respect offline or free-only constraints and hold batches after failed identity trials.
- Require a reviewed directed_cut v2 and its unchanged plan from Video Directing 0.9.0 for direct assembly. Re-export v1 cuts after reviewing decisions and selected takes.

## 0.5.0 - 2026-12-20

- Add local production checks for editing, rendering and reference media. Reuse compatible tools and request only missing prerequisites.
- Support timestamped sampling, cut candidates, reviewed direct cuts, audio selection and decoded delivery checks with Video Directing 0.8.0. Keep optional engines and downloads outside the skill.

### November 27 submission review

- Review 14 submitted skill identities and admit five new entries: video-scriptwriter, video-production, gemini-api-cli, firecrawl-search and gemini-omni-flash-api.
- Add complete English integration guides, immutable source evidence and admission records, five conditional prerequisite profiles, four advisory workflows and a public-source research alternative.
- Document concrete upstream helper risks and compatibility limits: Persian filename collisions, output overwrites, incomplete pre-upload checks, Windows encoding, local ASR platform constraints and optional outbound feedback.
- Retain the nine existing identities without duplication. Preserve all prior source pins and runtime evidence; defer incompatible HyperFrames/Remotion package-family changes.
- Expand the README to 55 child guides and 13 free alternatives; include a full dated review report. New source review does not claim media execution or provider access.

## 0.4.0 - 2026-11-14

- Add Free, Paid and Mixed usage-cost labels to all 50 README/catalog rows and child guides, with dated official evidence and clear API/account/license boundaries.
- Add 12 documented free production routes covering planning, images, generated shots, speech, transcription, talking portraits, music, sound design, separation, dubbing, editing and motion.
- Distinguish upstream runtime repositories and composed recipes from installable agent skills; record reviewed revisions without claiming runtime verification.
- Add `route --budget free` and scoped `alternatives --skill` inspection. Preserve offline, engine and user-choice constraints without automatic paid fallback.
- Require dated cost metadata and stage-relevant free coverage for Paid/Mixed entries in the current catalog and future intake. Legacy schema-1 catalogs remain readable with unreviewed costs.

## 0.3.0 - 2026-11-14

- Add adaptive needs discovery, goal/audience clarification, proposed video structure and a concise headed-bullet production route.
- Add a diagnostic workflow separating source checks, executable checks, real child execution and media acceptance.
- Make missing, failing, too-old or unrecognized constrained runtime tools report actionable failure and exit 2; preserve explicit render-readiness limits.
- Keep readable installations visible when another guide is malformed; surface incomplete inventory and prevent ambiguous locks.
- Ignore absent optional default roots when locking, while retaining failure for explicitly supplied unavailable roots.
- Exclude pending candidates, reject malformed workflow/lock/review/profile data cleanly, and return nonzero for blocked installation plans.
- Add focused installation audits with repeatable `--skill` selection and reject unknown stage names.
- Record an actual pinned FFmpeg local-edit evaluation, including successful output and intentional error cases. Its verification is scoped to the tested operations and Windows environment.

## 0.2.0 - 2026-11-14

- Rename the skill to **Video Library Skills**, with installation and invocation ID `video-library-skills`.
- Publish English skill metadata, all 50 child guides, runtime descriptions and repository documentation.
- Add the complete child-skill table and copyable usage prompts to README; support table regeneration from the catalog.
- Add the requested author footer and MIT license to the repository and installable package.
- Preserve schema-1 field names, Persian search aliases, source revisions, hashes, routing and verification boundaries.
- Document migration from the previous `video-skill-library` installation.

## 0.1.0 - 2026-11-14

- Introduce the mother skill and 50-entry catalog with dedicated integration guides.
- Add workflow selection, prerequisite checks, installation audits and upstream revision reports.
- Add project resource locks and evidence-bound candidate admission.
- Distinguish source review, local installation and actual media execution.
