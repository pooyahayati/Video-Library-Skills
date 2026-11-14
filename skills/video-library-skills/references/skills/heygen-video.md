# Avatar Video

Skill ID: `heygen-video`

## Purpose and scope

Produce presenter-led tutorials, product introductions and other videos.

Media generation has not been tested in this library review.

## User guide

**Required input:** A script, avatar and video settings.

**Expected output:** A presenter-led video.

**Example request:**

```text
Use $video-library-skills to coordinate heygen-video for this task:
Produce presenter-led tutorials, product introductions and other videos.
I will provide: A script, avatar and video settings.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `heygen`

Record the avatar ID, processing state and actual output file.

- Required: HeyGen account; Internet; Supported CLI or connector; Credit for the chosen operation.

**Usage cost:** Paid. HeyGen API generation is paid separately from website plans.

Cost evidence checked 2026-11-14: [Source 1](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [SadTalker local talking portrait](../alternatives/local-avatar.md): Animate an authorized portrait using a supplied narration track with SadTalker. An older talking-portrait pipeline, not a full-body studio avatar or multilingual translation service. Visual quality and modern-platform setup are unverified here.
- [Wan local generated shots](../alternatives/local-video.md): Generate actual video shots locally with the reviewed Wan2.1 family, then assemble them with the editing route. Local compute can be slow; image conditioning, identity continuity and camera control depend on the chosen checkpoint. This is not an API-compatible replacement.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan heygen-video
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Specify the script, avatar and aspect ratio.
2. Submit through the current supported service interface and track the job.
3. Retrieve the completed file and review audio and lip synchronization.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Deliver a finished output, not a queued job ID.
- Check synchronization of Persian speech and picture.
- Where speech is present, assess Persian pronunciation and names by listening to an actual sample.
- For Persian output, inspect letter joining, half-spaces, line breaks and Latin names in the actual frame. Listen to names and numbers in speech.

## Troubleshooting

- **Skill not found:** pass an explicit `--skills-dir` to the relevant audit or routing command. The folder name may differ from the frontmatter name.
- **Missing companion resource or command:** inspect relative references and sibling resources at the same revision. The package may be incomplete or from another generation.
- **Unavailable tool or model:** report the unmet conditional requirement; select an alternative only if it preserves the requested result.
- **Empty or incomplete output:** check the tool's completion state and the actual file. A success message or partial file does not satisfy acceptance.

## Version and evidence

**Status:** Source entrypoint reviewed at an exact revision.

**Source checked:** 2026-11-14. Recheck installed state in the current environment.

This library review did not execute the skill or verify the quality of its generated media.

**Reviewed source revision:** `1bd5e4d33a028dfed3abf504c5e3dd644fb9ea8a`

[Original guide at the reviewed revision](https://github.com/heygen-com/skills/blob/1bd5e4d33a028dfed3abf504c5e3dd644fb9ea8a/heygen-video/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
