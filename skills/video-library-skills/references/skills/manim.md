# Scientific and Mathematical Animation

Skill ID: `manim`

## Purpose and scope

Animate formulas, charts and scientific concepts.

Test the environment and Persian fonts separately.

## User guide

**Required input:** A concept, formula or dataset.

**Expected output:** Scene code and scientific animation.

**Example request:**

```text
Use $video-library-skills to coordinate manim for this task:
Animate formulas, charts and scientific concepts.
I will provide: A concept, formula or dataset.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `manim`

Test Persian text and formulas in a short scene. Installation depends on the operating system.

- Required: Manim Community in an isolated environment; Renderer/system libraries required by that version.
- Conditional: LaTeX for Tex/MathTex; Persian shaping-capable font.

**Usage cost:** Free. Local animation adds no media-service fee; compatible local dependencies are required.

Cost evidence checked 2026-11-14: [Source 1](https://www.manim.community/).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan manim
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Establish the concept and verify the scientific relationship.
2. Implement scene objects and the sequence of transformations.
3. Render a short sample before the final quality pass.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Verify formulas and axis scales.
- Test Persian fonts and formula rendering in the actual environment.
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

**Reviewed source revision:** `3e989cb044f6a6fed8c07b06dddade6e3463d7ac`

[Original guide at the reviewed revision](https://github.com/iart-ai/manim-skills/blob/3e989cb044f6a6fed8c07b06dddade6e3463d7ac/skills/manim/SKILL.md)

**Observed upstream license signal:** `MIT`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
