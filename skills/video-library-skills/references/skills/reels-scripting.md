# Reel Scripting

Skill ID: `reels-scripting`

## Purpose and scope

Analyze a reference Reel and write a script in the user's voice.

A transcript does not establish visual analysis of the reference video.

## User guide

**Required input:** A reference video, link or transcript.

**Expected output:** A Reel script.

**Example request:**

```text
Use $video-library-skills to coordinate reels-scripting for this task:
Analyze a reference Reel and write a script in the user's voice.
I will provide: A reference video, link or transcript.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `text`

Text planning does not require a rendering engine.

- Required: Compatible agent.

**Usage cost:** Mixed. Supplied-reference text work can avoid extra service fees; scraping/model services have quotas and paid routes.

Cost evidence checked 2026-11-14: [Source 1](https://apify.com/pricing), [Source 2](https://ai.google.dev/gemini-api/docs/pricing).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [Local script and storyboard planning](../alternatives/local-planning.md): Create a script, shot list and storyboard descriptions from supplied facts and references without purchasing generated media. No extra media-service fee; does not generate finished pictures, speech or video.
- [Whisper local transcription](../alternatives/local-transcription.md): Transcribe local audio and prepare timed subtitle text with the open-source Whisper repository. Transcripts and timings need correction; speaker diarization is not supplied by the basic Whisper route.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan reels-scripting
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Obtain the reference and the desired voice.
2. Distinguish transcript analysis from visual review of the video.
3. Write the opening, body, ending and suggested shots.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Do not claim visual analysis without viewing the video.
- Read the script against the target duration.
- Review the register and naturalness of Persian wording.
- For Persian output, inspect letter joining, half-spaces, line breaks and Latin names in the actual frame. Listen to names and numbers in speech.

## Troubleshooting

- **Skill not found:** pass an explicit `--skills-dir` to the relevant audit or routing command. The folder name may differ from the frontmatter name.
- **Missing companion resource or command:** inspect relative references and sibling resources at the same revision. The package may be incomplete or from another generation.
- **Unavailable tool or model:** report the unmet conditional requirement; select an alternative only if it preserves the requested result.
- **Empty or incomplete output:** check the tool's completion state and the actual file. A success message or partial file does not satisfy acceptance.

## Version and evidence

**Status:** Observed locally; current public source path unresolved.

**Source checked:** 2026-11-14. Recheck installed state in the current environment.

This library review did not execute the skill or verify the quality of its generated media.

The exact public source path is unresolved. Preserve the reviewed local copy; do not guess a remote install command.

A reliable upstream package license has not been recorded. Review it before redistributing that publisher's files.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
