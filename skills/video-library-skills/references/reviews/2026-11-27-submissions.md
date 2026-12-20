# Submitted Video Skills Review — 2026-11-27

## Decision

The two submissions contain **14 distinct skill identities**: two skills from Sterling Chin's repository and twelve names in the later table (counting `speech` and `text-to-speech` separately). **Five new identities are admitted with bounded integration guidance; nine already exist and are retained without duplication.** The catalog grows from 50 to 55 entries. There are now 13 free alternative recipes, 17 advisory workflows and 20 conditional prerequisite profiles.

Admission means the exact source and relevant instructions/code were reviewed. **None of these five new skills was executed, installed as a child, authenticated against a provider or verified by producing media in this review.** `runtime_verified` remains false. Existing scoped FFmpeg runtime evidence is unchanged. Publisher test claims are identified as publisher evidence, not reruns by this library.

All five new entries have a full English user/agent guide, source commit and entrypoint SHA-256, dated cost evidence, conditional prerequisites and source/guide-bound admission records. Third-party source bodies, credentials, downloaded models and review working directories are not included in the mother package.

## Per-skill outcome

Cost describes usage, not downloading the guide. Existing classifications retain their dated evidence in each guide; this submission review is not a refresh of every provider's price list. No specific current dollar price is promised.

| Submitted skill | Outcome and placement | Usage cost | Useful capability and condition | Free choice |
|---|---|---|---|---|
| [video-scriptwriter](../skills/video-scriptwriter.md) | Added: script / spoken narration | Free | Conversation, spoken-read revision and a separate scene handoff. A word count is not measured duration. | The selected local writing/measurement route itself; human scratch recording when needed. |
| [video-production](../skills/video-production.md) | Added: editorial workflow and delivery | Mixed | Recorded/animated/hybrid editing coordination, portable comparison player and final-package checks. Keep the existing renderer and requested scope. | Local FFmpeg/Shotcut editing, supplied media, local transcription and audio. |
| [gemini-api-cli](../skills/gemini-api-cli.md) | Added: research and project discovery | Mixed | Optional remote analysis of selected files/URLs; not the interactive Gemini coding CLI or local-only analysis. | Public-source/manual research; supplied transcripts and separately selected local transcription. |
| [firecrawl-search](../skills/firecrawl-search.md) | Added: research and project discovery | Mixed | Source discovery with optional scraping/provider contracts. Feedback must not be sent automatically under this integration. | Public browser search and inspected primary pages. |
| [speech](../skills/speech.md) | Already present: voice | Paid | Fixed-text or batch narration through the OpenAI API; built-in voices, no custom-voice creation in this skill. | Recorded narration or a suitable Piper voice. |
| [text-to-speech](../skills/text-to-speech.md) | Already present: voice | Mixed | ElevenLabs voice/model choices. Check actual account, voice access and output rights; do not assume every voice is free. | Recorded narration or a suitable Piper voice. |
| [storytelling](../skills/storytelling.md) | Already present: storyboard | Paid | Narrative sequence and continuity; its hosted generation branch is paid. Planning alone can use the separate free recipe. | Local script/storyboard planning; Wan for actual local generated shots. |
| [imagegen](../skills/imagegen.md) | Already present: reference images | Mixed | Reference stills and edits. Prefer the host image tool; its explicitly selected CLI fallback has separate access/cost. | Local ComfyUI generation with a suitable model. |
| [hyperframes](../skills/hyperframes.md) | Already present: engine coordination | Free for cataloged local route | HTML composition and engine-specific handoffs. Current source differs from the retained compatible family. | Local rendering with supplied assets; hosted media/cloud render costs are separate. |
| [cinematography](../skills/cinematography.md) | Already present: visual direction / image stage | Paid | Shot, lens, light and camera-motion guidance plus hosted execution. Use at shot design and revision; it is not an editor. | Local prompt planning and appropriate local image/video generation. |
| [genmedia](../skills/genmedia.md) | Already present: generation | Paid | fal endpoint discovery, schemas, pricing, job submission and recovery. It is an execution client, not a model. | Wan/ComfyUI with separate setup and capability limits. |
| [gemini-omni-flash-api](../skills/gemini-omni-flash-api.md) | Added: generated shots and shot revision | Paid | Text/reference/frame-based video generation and supported edits/extensions. Known helper issues require explicit paths and preflight checks. | Wan for local shots; FFmpeg/Shotcut for conventional edits. Neither promises equivalent generative editing. |
| [hyperframes-cli](../skills/hyperframes-cli.md) | Already present: checks/render/delivery | Free for cataloged local route | Project checks, snapshots, preview and local rendering. CLI and skill family must remain compatible. | Its local branch; cloud rendering is separate. |
| [remotion-best-practices](../skills/remotion-best-practices.md) | Already present: animation / existing Remotion | Mixed | React composition and rendering guidance. The submitted monorepo router is a different package layout from the existing pinned source. | Existing eligible license, or an explicitly chosen HyperFrames route for new work; no silent migration. |

## Why the new entries are useful

### Sterling Chin: accepted as two complementary skills

The repository's [version 2 entrypoints and verification notes](https://github.com/SterlingChin/video-production-skills/tree/7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef) distinguish brainstorming, writing, rough review and final delivery. The scriptwriter's value is a draft/read/revise loop, matching-read timing evidence, fact checking and a concrete scene handoff. The production skill adds portable comparison bundles, source-window discipline and final-package validation. These fill gaps without replacing this library's needs discovery, version management or engine specialists.

Reviewed material includes both entrypoints, the measurement/transcription/review/package helpers, the HTML review player, and relevant handoff, transcription, renderer, package and audio guidance. Root and per-skill licenses identify MIT. The repository was not archived and its observed last push was 2026-09-20. Upstream reports 56 Python tests and browser/renderer checks; those are not independent execution evidence from this intake.

Conditions:

- `transcribe.py run` invokes `parakeet-mlx`; that runner is an Apple Silicon route. It is not a generic Windows or Persian recognizer. Reuse compatible exports or select a separately reviewed language-compatible recognizer.
- Several transcription outputs use `Path.write_text` without an explicit encoding. On Windows with a non-Unicode default, Persian output can fail. Use `python -X utf8` for these helpers and verify the actual text. This is a source-based finding, not a reproduced runtime failure.
- The narration counter uses Unicode letter/number runs and splits Persian half-space compounds. Report the count method; do not infer natural spoken duration from it.
- The review player accepts constrained H.264/yuv420p MP4 and optional premixed AAC. Its HTTP server binds to loopback; a responsive page does not prove access from a phone.
- The final-package helper requires platform copy and supports landscape/portrait variants. It cannot represent every video-only or square-output brief. Use artifact-specific verification for those requests rather than inventing extra destinations or claiming its checker passed.
- File, duration and caption-structure checks do not prove identical audio, correct wording, good playback or final editorial quality. Final-package manifests may reference external local files; inspect them before use.

### Gemini API CLI: accepted as optional research support

The [reviewed Google guide](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-api-cli/SKILL.md) explains a separate API shell client, local file attachment, request preview, status handling and credential precedence. The official runtime README describes Windows, macOS and Linux binaries. The guide's shell installer is not a Windows installation recipe; prefer a separately inspected, pinned release archive.

File analysis sends selected content to a cloud API. Ordinary brief discovery can remain local. An environment key may override a stored key and bill a different project. `generate` and agent operations can exit successfully while their response is incomplete; inspect status. Remote sandboxes, managed agents and cloud storage are not prerequisites for this video library.

The guide is Apache-2.0 licensed at repository level. The [official pricing page](https://aistudio.google.com/docs/pricing) supports Mixed classification: availability and free allowance depend on the selected model/operation. A free executable is not a free service entitlement.

### Firecrawl Search: accepted with a narrower handoff

The [reviewed search guide](https://github.com/firecrawl/skills/blob/1d4b0728d0f448cafef2eb8370c907fde7cb6f42/skills/core/firecrawl-search/SKILL.md) adds practical source discovery and distinguishes tool discovery from provider execution. Its repository license is ISC; runtime/service terms remain separate. [Official pricing](https://www.firecrawl.dev/pricing) offers limited free service usage alongside paid plans, so Mixed is appropriate.

The guide requests automatic post-search feedback that can contain query and missing-content details. Library admission does not authorize this additional send: the integration uses `FIRECRAWL_NO_SEARCH_FEEDBACK=1` unless prior explicit authorization covers it. Search output can also be absent on zero results while an older file remains; use distinct filenames and inspect the current result. Optional sibling scraping/indexing guides are loaded only when needed. Ordinary research does not require contact collection, bulk extraction or provider execution.

### Gemini Omni Flash: accepted for supervised shots, not unattended batches

The [reviewed entrypoint and four helpers](https://github.com/google-gemini/gemini-skills/tree/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-omni-flash-api) provide a concrete generation route using the official SDK. The package source is Apache-2.0. The exact declared minimum `google-genai` 2.30.1 exists in PyPI and requires Python 3.10 or later; this review does not install or vulnerability-certify that SDK.

Confirmed by source inspection:

1. `download_video_file` opens the chosen destination with `wb`; preparation uses FFmpeg `-y`. Existing outputs can be replaced. Require a fresh destination distinct from inputs before calling either helper.
2. `slugify` removes non-ASCII text and truncates to 50 characters. Distinct Persian-only prompts can produce the same default filename; even ASCII prompts may collide. Require explicit unique paths, prefer single jobs, and do not use unattended prompt-file batches.
3. Some assets are uploaded before all operation/settings checks finish. Reference counts, edit/reference combinations and extension limits are not comprehensively rejected locally. Validate the selected operation before upload.
4. The guide's batch example extends by 15 seconds despite its stated 3–10 second per-turn limit. Its source-edit and region guidance also differs from current official documentation. Use the current operation-specific contract; do not copy that batch example.
5. Empty output is diagnosed too narrowly as a possible regional problem. Inspect actual status/error and preserve the interaction ID; do not keep resubmitting a paid job based on that message alone.
6. Local media subprocesses do not consistently set timeouts, and generated output is not accepted merely because it was saved. Bound execution externally and probe/view/listen to the actual result.

The integration documents mitigations; it does **not** patch the upstream code or claim these defects are fixed. The [official model guide](https://aistudio.google.com/docs/omni.md) and [pricing](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash) were checked for current model availability, paid access, operation limits and regional constraints. Generated editing does not guarantee unchanged audio; keep or remux original audio separately when exact preservation is required. Free local alternatives differ in hardware, generation quality and edit control.

## Existing-source reconciliation and version control

| Source snapshot inspected | Submitted identities | Result |
|---|---|---|
| [openai/skills `49f948f`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | speech, imagegen | Entrypoint SHA-256 matches the catalog. Retain existing pins. |
| [fal-ai-community/skills `ca79376`](https://github.com/fal-ai-community/skills/tree/ca79376d624d244e601f9182fa80b5bf66efec9c) | storytelling, cinematography, genmedia | Entrypoint SHA-256 matches the catalog. Retain existing pins and inspect live endpoints at execution. |
| [elevenlabs/skills `f828f8e`](https://github.com/elevenlabs/skills/tree/f828f8ee766036225b64c618fac1202337f5b486) | text-to-speech | Same entrypoint bytes at a newer repository commit. Keep the existing complete-package pin; this is not a companion-resource upgrade. |
| [heygen-com/hyperframes `113b4d8`](https://github.com/heygen-com/hyperframes/tree/113b4d875d8fe05e711be928cdc7deaa0eff04a7) | hyperframes, hyperframes-cli | Entrypoints changed. Retain catalog revision `58ef24c`; a full compatible-family upgrade is separate work. |
| [remotion-dev/remotion `19e4da7`](https://github.com/remotion-dev/remotion/blob/19e4da7c86fa1140eabb452fefe37cd0d803ad86/packages/skills/skills/remotion-best-practices/SKILL.md) | remotion-best-practices | Same skill identity, different repository/layout. Retain `remotion-dev/skills` revision `7e541aa`; do not overwrite or install a second ambiguous copy. |

Current HyperFrames entrypoints use a pinned launcher and request usage/feedback sends. They also contain conflicting `events` guidance. This review does not apply those new defaults, send telemetry or mix their commands with the old split family. Inspect the selected installed family's contract and honor explicit data-sharing authority before a future upgrade. The new Remotion router delegates to many companion skills; copying its entrypoint alone would be incomplete.

New admissions are bound to the complete staged skill trees, candidate metadata and generated guide bytes. Future edits to those inputs require a fresh review. Keep provider model IDs, SDK/CLI versions and skill commits separate. `updates` is a read-only freshness aid, not an automatic upgrade policy. No existing entry's source identity, pin, hash or runtime evidence is changed by this intake.

## Recommended production path

Use this as a short user-facing route after clarifying the actual objective; it is not a mandatory install list:

1. **Goal and inputs:** mother skill needs discovery; public-source research, Firecrawl or Gemini analysis only if evidence is missing.
2. **Script and spoken timing:** video-scriptwriter; a real scratch read first. OpenAI/ElevenLabs speech only if a synthetic read is requested and its cost/access is acceptable.
3. **Scenes and references:** storytelling and cinematography as relevant; imagegen or local images for approved frames. Keep timing estimates labeled until actual narration exists.
4. **Shot creation/revision:** choose genmedia, Gemini Omni or a feasible local route. Compare capability, hardware and cost before execution; do not call all providers.
5. **Edit, review and delivery:** retain HyperFrames, Remotion or the existing editor; use video-production for applicable editorial/comparison/package tasks, then engine/native media checks and actual playback.

The mother skill asks only missing questions that affect these choices: audience/outcome, requested deliverable, available assets, duration/format when relevant, language, budget, privacy and current engine. Reuse known answers. Script-only work stops at the script; an existing edit is not automatically rebuilt. No Next.js application is required for these routes.

## Verification and remaining work

Eight candidate Python files were parsed without importing or executing them. Source paths, entrypoint identities, licenses, relevant network/write behavior and decision-critical provider documentation were inspected. Library acceptance uses the existing intake/admit mechanism; regression checks cover new route selection, offline/free exclusions and complete guides. Exact local test and package results are recorded in the repository's `VALIDATION.md`.

Not verified: real Gemini/fal/Firecrawl/ElevenLabs account access, any new speech or video generation, Persian ASR/TTS quality, model downloads, renderer compatibility after an upgrade, a phone review session, or publication to social platforms. A first real production task should run one authorized representative sample with its chosen tools before a larger batch. Do not spend money or upload private material merely to change this evidence label.
