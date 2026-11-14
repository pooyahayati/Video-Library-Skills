# Voice Isolation

Skill ID: `voice-isolator`

## Purpose and scope

Reduce background noise and isolate speech.

Noise removal and preservation of natural speech require listening checks.

## User guide

**Required input:** Recorded audio.

**Expected output:** Cleaned speech audio.

**Example request:**

```text
Use $video-library-skills to coordinate voice-isolator for this task:
Reduce background noise and isolate speech.
I will provide: Recorded audio.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `elevenlabs`

Verify model access and Persian quality with the actual account and an authorized sample.

- Required: Internet; ElevenLabs account and ELEVENLABS_API_KEY; Runtime required by the selected skill.

**Usage cost:** Mixed. Limited free product access and paid usage coexist. Verify the selected API, quota and commercial rights; a free website account is not proof of a free API call.

Cost evidence checked 2026-11-14: [Source 1](https://elevenlabs.io/pricing), [Source 2](https://elevenlabs.io/pricing/api), [Source 3](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [Ultimate Vocal Remover local separation](../alternatives/local-separation.md): Separate vocals and accompaniment locally using Ultimate Vocal Remover and a suitable separation model. Music-source separation differs from speech denoising; test the real noise/music condition and expect artifacts.
- [Audacity recording, effects and mixing](../alternatives/local-audio.md): Record narration or original sound effects, synthesize basic tones/noise, and edit/mix local audio in Audacity. Manual recording and sound design replace prompt-based effects generation; this is not equivalent to a text-to-sound API.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan voice-isolator
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Identify a noisy sample and the cleanup objective.
2. Preserve the original and process a copy.
3. Compare the original and processed versions at similar loudness.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Check for clipped or damaged words.
- Reject noise reduction that makes speech unnaturally distorted.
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

**Reviewed source revision:** `1d84076319721b3e0b3c8189c76e91a0d859d9d4`

[Original guide at the reviewed revision](https://github.com/elevenlabs/skills/blob/1d84076319721b3e0b3c8189c76e91a0d859d9d4/voice-isolator/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
