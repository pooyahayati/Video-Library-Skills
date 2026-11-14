# Story and Shot Continuity

Skill ID: `storytelling`

## Purpose and scope

Plan shot sequences and continuity of characters, setting and story.

A complete film requires a separate generation and assembly workflow.

## User guide

**Required input:** A story, references and duration.

**Expected output:** A shot plan and generation route.

**Example request:**

```text
Use $video-library-skills to coordinate storytelling for this task:
Plan shot sequences and continuity of characters, setting and story.
I will provide: A story, references and duration.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `fal`

Inspect model inputs, current pricing and the cost ceiling before submission. Keep credentials out of catalogs and locks.

- Required: genmedia CLI or supported fal connector; Internet; Provider account and credit.
- Conditional: FAL_KEY through provider-supported secret configuration.

**Usage cost:** Paid. The described generation workflow uses fal; a script-only task can use the separate local planning route.

Cost evidence checked 2026-11-14: [Source 1](https://fal.ai/pricing).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [Local script and storyboard planning](../alternatives/local-planning.md): Create a script, shot list and storyboard descriptions from supplied facts and references without purchasing generated media. No extra media-service fee; does not generate finished pictures, speech or video.
- [Wan local generated shots](../alternatives/local-video.md): Generate actual video shots locally with the reviewed Wan2.1 family, then assemble them with the editing route. Local compute can be slow; image conditioning, identity continuity and camera control depend on the chosen checkpoint. This is not an API-compatible replacement.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan storytelling
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Define the story arc and each scene's purpose.
2. Arrange shots with clear causal relationships.
3. Deliver a continuity record for characters, setting and time.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Make shot continuity reviewable.
- Distinguish the plan from a rendered film.
- Review right-to-left layout, fonts and line breaks where text is present.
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

**Reviewed source revision:** `ca79376d624d244e601f9182fa80b5bf66efec9c`

[Original guide at the reviewed revision](https://github.com/fal-ai-community/skills/blob/ca79376d624d244e601f9182fa80b5bf66efec9c/skills/storytelling/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
