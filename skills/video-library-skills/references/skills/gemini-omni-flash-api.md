# Gemini Generated Shots and Video Edits

Skill ID: `gemini-omni-flash-api`

## Purpose and scope

Generate or revise short shots from text, reference images, first/last frames or supported source videos using Gemini Omni.

Paid hosted generation, not timeline editing. Source review found overwrite/name-collision risks, incomplete pre-upload argument checks and documentation drift; use supervised single jobs with explicit fresh output paths. A prompt cannot guarantee unchanged audio or picture.

## User guide

**Required input:** Shot brief, operation, authorized reference assets, duration/aspect, audio requirements, budget and unique output path.

**Expected output:** An actual generated shot or edit with model, interaction ID and verified local media properties.

**Example request:**

```text
Use $video-library-skills to coordinate gemini-omni-flash-api for this task:
Generate or revise short shots from text, reference images, first/last frames or supported source videos using Gemini Omni.
I will provide: Shot brief, operation, authorized reference assets, duration/aspect, audio requirements, budget and unique output path.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `gemini-video`

Doctor checks only the declared Python executable; it does not prove SDK, account, regional eligibility or video readiness. Inspect the current model contract and preserve SDK/model identifiers separately.

- Required: Python >=3.10; An isolated exact google-genai version compatible with the reviewed minimum 2.30.1; Internet, GEMINI_API_KEY, paid model access and authorized media uploads.
- Conditional: FFmpeg/ffprobe for source inspection, preparation and audio stripping.

**Usage cost:** Paid. The reviewed Omni 1.2 Flash API is on the paid tier. Check current model rates, account/region eligibility and per-shot limits before generation; retries may add cost.

Cost evidence checked 2026-11-27: [Source 1](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash), [Source 2](https://aistudio.google.com/docs/omni.md).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [Wan local generated shots](../alternatives/local-video.md): Generate actual video shots locally with the reviewed Wan2.1 family, then assemble them with the editing route. Local compute can be slow; image conditioning, identity continuity and camera control depend on the chosen checkpoint. This is not an API-compatible replacement.
- [FFmpeg and Shotcut local editing](../alternatives/local-editing.md): Trim, combine, encode, mix and add ordinary captions locally, with an editable Shotcut timeline when needed. Ordinary captions and editing do not reproduce every depth-aware/VFX caption treatment or proprietary-editor interchange format.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan gemini-omni-flash-api
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Choose the exact operation and approved assets. Inspect the current official model contract; the pinned guide has older 10-second source-edit guidance and an invalid 15-second extension example.
2. Check Python, an isolated compatible pinned google-genai SDK, account, billing and regional availability. Resolve credentials locally. No upload or billable call is authorized by catalog admission.
3. Before any upload, validate reference counts, supported combinations, duration and source properties. Use 3-10 seconds for each extension or two-frame transition, respecting the current total limit. Do not copy the upstream 15-second extension batch example.
4. Use an explicit fresh output path per shot, distinct from every source and other job. The downloader uses write-binary and preparation uses ffmpeg -y. Do not rely on automatic names: Persian-only prompts can collapse to the same output_.mp4 filename. Prefer one supervised job at a time.
5. Preserve the source. Use a separately named derivative for preprocessing or stripping audio, only when requested; bound external processing time. Record the interaction ID before considering any retry and inspect provider state to avoid duplicate paid submissions.
6. Inspect the downloaded nonempty file, duration, frames, continuity and sound. Empty output is a failure requiring diagnosis, not proof of a particular regional restriction. Hand verified shots to the existing editor.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- All source and destination paths are distinct, resolved and checked before execution.
- Check SDK/model contracts before uploads because the helper does not reject all invalid combinations early.
- Do not claim original-audio identity after generative editing; retain/remux accepted audio separately when exact preservation is required.
- Check every job and actual media; skipped/empty batches and partial output do not establish success.
- Use explicit filenames for Persian prompts. Persian speech and rendered text quality are unverified; review actual outputs and prefer separately reviewed narration/captions where exact wording matters.
- For Persian output, inspect letter joining, half-spaces, line breaks and Latin names in the actual frame. Listen to names and numbers in speech.

## Troubleshooting

- **Skill not found:** pass an explicit `--skills-dir` to the relevant audit or routing command. The folder name may differ from the frontmatter name.
- **Missing companion resource or command:** inspect relative references and sibling resources at the same revision. The package may be incomplete or from another generation.
- **Unavailable tool or model:** report the unmet conditional requirement; select an alternative only if it preserves the requested result.
- **Empty or incomplete output:** check the tool's completion state and the actual file. A success message or partial file does not satisfy acceptance.

## Version and evidence

**Status:** Source entrypoint reviewed at an exact revision.

**Source checked:** 2026-11-27. Recheck installed state in the current environment.

This library review did not execute the skill or verify the quality of its generated media.

**Reviewed source revision:** `c4d0c62c1240e08a90546186bf320600ab6a039a`

[Original guide at the reviewed revision](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-omni-flash-api/SKILL.md)

**Observed upstream license signal:** `Apache-2.0`. Check the engine, service, assets and skill package separately.

**Packaging note:** Install the complete skills/gemini-omni-flash-api folder including scripts/upload_file.py and scripts/video/*.py. Do not copy only SKILL.md. Known helper limitations are mitigated by this guide, not patched upstream; see the dated submission review.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
