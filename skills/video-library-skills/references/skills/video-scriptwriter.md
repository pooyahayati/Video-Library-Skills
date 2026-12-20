# Spoken Video Scriptwriting

Skill ID: `video-scriptwriter`

## Purpose and scope

Develop natural spoken narration through conversation, factual review and a scene handoff.

Script-only work ends at the writing handoff. The helper counts orthographic tokens, not Persian spoken duration; no matching read means timing remains unmeasured.

## User guide

**Required input:** Audience, takeaway, factual sources, approved wording and optional scratch recording or timed read.

**Expected output:** Current narration, a separate scene plan, counted words and honestly labeled timing evidence.

**Example request:**

```text
Use $video-library-skills to coordinate video-scriptwriter for this task:
Develop natural spoken narration through conversation, factual review and a scene handoff.
I will provide: Audience, takeaway, factual sources, approved wording and optional scratch recording or timed read.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `narration-review`

Text-only drafting needs no renderer or paid voice. Run helpers with Python UTF-8 mode on Windows; measured duration still requires a matching read.

- Required: Python >=3.10 for this library integration.
- Conditional: ffprobe for non-PCM-WAV read measurement; A recorded or genuinely timed read for measured pacing.

**Usage cost:** Free. Writing and the local measurement helper have no extra provider fee. Optional paid speech generation is a separate route, not required for drafting.

Cost evidence checked 2026-11-27: [Source 1](https://github.com/SterlingChin/video-production-skills/blob/7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef/skills/video-scriptwriter/SKILL.md).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan video-scriptwriter
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Reuse the brief and identify the audience, single takeaway and ending. During an actual brainstorm, discuss without creating or modifying files; a settled write request authorizes drafting.
2. Draft narration in the creator's voice using supported project facts. Keep narration-only text separate from scene instructions and preserve approved wording.
3. Use the complete package's scripts/measure.py on UTF-8 narration. Run Python with -X utf8 on Windows. A PCM WAV can be measured without ffprobe; other media requires it.
4. When available, compare the actual read to the current text, then use the matching-read flag truthfully. Label assumed pace as an estimate and report duration unmeasured when no read exists.
5. Deliver one current narration and scene handoff, including source-supported claims, vocabulary and rejected directions; stop here for a script-only request.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Do not substitute a word-count estimate for a measured matching read.
- Check truth separately from narrative clarity and distinguish recognition errors from deliberate ad-libs.
- Preserve raw transcripts and earlier drafts; use the actual user's voice, not the upstream default persona.
- The Unicode counter splits Persian half-space compounds; report its method and assess pacing from a real Persian read. Listen to names and numbers.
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

[Original guide at the reviewed revision](https://github.com/SterlingChin/video-production-skills/blob/7c06790e9bc1d83662b749b2fa09e62fe8c2b1ef/skills/video-scriptwriter/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

**Packaging note:** Install skills/video-scriptwriter as a complete folder including scripts/measure.py and references. video-production is an optional downstream handoff, not a prerequisite. See the dated submission review for static findings.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
