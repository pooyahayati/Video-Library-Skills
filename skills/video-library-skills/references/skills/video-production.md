# Editorial Production and Review Packages

Skill ID: `video-production`

## Purpose and scope

Coordinate recorded, animated or hybrid edits, compare versions in a portable review player, and verify requested delivery packages.

Not a rendering engine or a mother-library replacement. The package checker verifies structure and media metadata, not story truth, playback, listening or publication. Its final-package schema requires platform copy and supports only landscape/portrait variants.

## User guide

**Required input:** Accepted brief, original footage or scene handoff, selected source windows, assets, transcript and requested formats/destinations.

**Expected output:** The requested transcript, edit, animatic, review bundle or final package, with actual paths and scoped verification.

**Example request:**

```text
Use $video-library-skills to coordinate video-production for this task:
Coordinate recorded, animated or hybrid edits, compare versions in a portable review player, and verify requested delivery packages.
I will provide: Accepted brief, original footage or scene handoff, selected source windows, assets, transcript and requested formats/destinations.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `production-review`

The bundled direct ASR runner is parakeet-mlx for Apple Silicon, not a Windows/Persian default. Import compatible existing exports or choose a separately reviewed local transcription route. Helpers do not render or prove editorial quality.

- Required: Python >=3.10 for this library integration; FFprobe for media and package checks.
- Conditional: FFmpeg for transformations or ASR source extraction; A compatible local speech model or an existing transcript; Selected renderer and its exact dependencies only for animated work.

**Usage cost:** Mixed. Supplied assets, local helpers and FFmpeg editing need no extra provider fee. Optional Remotion licensing, hosted generation, music or paid recording tools can add cost; choose only the needed branch.

Cost evidence checked 2026-11-27: [Source 1](https://github.com/SterlingChin/video-production-skills/blob/7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef/skills/video-production/references/sources-and-audio.md), [Source 2](https://www.remotion.dev/pricing).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [FFmpeg and Shotcut local editing](../alternatives/local-editing.md): Trim, combine, encode, mix and add ordinary captions locally, with an editable Shotcut timeline when needed. Ordinary captions and editing do not reproduce every depth-aware/VFX caption treatment or proprietary-editor interchange format.
- [HyperFrames local motion and supplied assets](../alternatives/local-motion.md): Render HTML motion, presentations and explainers locally using supplied assets or separately selected free media routes. Local rendering has no per-render fee; optional hosted media/cloud compute are separate. This does not silently migrate an existing Remotion project or replace private Figma access.
- [Whisper local transcription](../alternatives/local-transcription.md): Transcribe local audio and prepare timed subtitle text with the open-source Whisper repository. Transcripts and timings need correction; speaker diarization is not supplied by the basic Whisper route.
- [Audacity recording, effects and mixing](../alternatives/local-audio.md): Record narration or original sound effects, synthesize basic tones/noise, and edit/mix local audio in Audacity. Manual recording and sound design replace prompt-based effects generation; this is not equivalent to a text-to-sound API.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan video-production
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Identify whether the request is discussion, transcription, a rough edit, a comparison or final delivery. Reuse accepted decisions; ask about horizontal, vertical, same-story dual layouts or distinct cuts only when material and unknown.
2. Read the relevant companion references. Preserve original media and source windows; retain the existing renderer. Add its runtime profile only if this task needs that engine.
3. Reuse an existing transcript. On Windows/Persian work do not invoke parakeet-mlx as a default: choose a language-compatible local recognizer or import compatible JSON/TXT. Run helpers with Python -X utf8 on Windows, and keep corrections outside the raw cache.
4. For a comparison, use scripts/review.py with its schema-1 manifest and complete assets/review.html. Choose a new destination; review expects H.264 yuv420p MP4 with at most one premixed AAC stream. Its server is loopback-only.
5. For a final package matching the requested scope, use scripts/package.py and supply only agreed destinations. Do not expand a transcript, rough cut or clean video-only request into a social campaign to satisfy the checker; use artifact-specific checks when its required schema does not fit.
6. Inspect encoded files, captions, continuous playback and actual sound; verify retained streams for picture-only/audio-only revisions. Report technical checks separately from editorial or device checks. Publishing requires existing explicit authorization.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- A review player passing format/duration checks does not prove matching edits or audio.
- Keep the requested renderer and aspect ratios; no implicit migration or extra social destinations.
- Package copy files need semantic comparison with the manifest; nonempty text alone is insufficient.
- Never call a helper pass proof of remote phone access, model inference or a published video.
- Use Python UTF-8 mode because the transcription helper omits explicit output encoding. Persian ASR, subtitles and pronunciation require a compatible model and actual sample review.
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

**Reviewed source revision:** `7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef`

[Original guide at the reviewed revision](https://github.com/SterlingChin/video-production-skills/blob/7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef/skills/video-production/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

**Packaging note:** Install the complete skills/video-production folder with all scripts, references and assets/review.html. The optional video-scriptwriter is a separate package. Review local manifests before running helpers; the final checker can read explicitly referenced files outside its directory.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
