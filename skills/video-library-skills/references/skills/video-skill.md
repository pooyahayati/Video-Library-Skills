# Explainer Video Planning

Skill ID: `video-skill`

## Purpose and scope

Write narration, storyboards and educational design specifications.

Does not itself produce audio, animation code or a final video.

## User guide

**Required input:** A topic, audience and duration.

**Expected output:** A script, storyboard and design package.

**Example request:**

```text
Use $video-library-skills to coordinate video-skill for this task:
Write narration, storyboards and educational design specifications.
I will provide: A topic, audience and duration.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `text`

Text planning does not require a rendering engine.

- Required: Compatible agent.

**Usage cost:** Free. Text planning adds no media-service fee; existing agent access is separate.

Cost evidence checked 2026-11-14: [Source 1](https://github.com/promptmetrics/video-skill/blob/544723f3c185ffa67d158958eb1d0fee128a1781/skills/video-skill/SKILL.md).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan video-skill
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Identify the topic, audience and central question.
2. Divide the narration into short sections with clear roles.
3. Deliver a timed table of narration, visuals and scene design.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Keep narration and storyboard aligned.
- Label the planning package as text, not a rendered film.
- Can be directed in Persian; editorial review remains necessary.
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

**Reviewed source revision:** `544723f3c185ffa67d158958eb1d0fee128a1781`

[Original guide at the reviewed revision](https://github.com/promptmetrics/video-skill/blob/544723f3c185ffa67d158958eb1d0fee128a1781/skills/video-skill/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
