# Collage-Style Explainer

Skill ID: `vox-explainer`

## Purpose and scope

Create a collage-style explainer from a topic or source.

Community workflow; practical execution has not been verified here.

## User guide

**Required input:** A topic, document or link.

**Expected output:** A short explainer video.

**Example request:**

```text
Use $video-library-skills to coordinate vox-explainer for this task:
Create a collage-style explainer from a topic or source.
I will provide: A topic, document or link.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `hyperframes`

Keep plugin, CLI and skill generations compatible. Do not combine an older guide with a newer entrypoint.

- Required: Exact HyperFrames CLI from the installed skill or plugin manifest; Node.js version compatible with that CLI; Renderer/browser required by that release.
- Conditional: Local model downloads; Provider credentials for selected media; Fonts and codec-specific tools.

**Usage cost:** Mixed. Local rendering with supplied assets can avoid service fees; hosted media, cloud rendering or optional paid plans change the cost.

Cost evidence checked 2026-11-14: [Source 1](https://github.com/heygen-com/hyperframes/blob/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee/README.md).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [HyperFrames local motion and supplied assets](../alternatives/local-motion.md): Render HTML motion, presentations and explainers locally using supplied assets or separately selected free media routes. Local rendering has no per-render fee; optional hosted media/cloud compute are separate. This does not silently migrate an existing Remotion project or replace private Figma access.
- [FFmpeg and Shotcut local editing](../alternatives/local-editing.md): Trim, combine, encode, mix and add ordinary captions locally, with an editable Shotcut timeline when needed. Ordinary captions and editing do not reproduce every depth-aware/VFX caption treatment or proprietary-editor interchange format.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan vox-explainer
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Select the explanatory question and supporting sources.
2. Design the narration and collage for each section.
3. Combine motion, sound and sourced visuals into the short film.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Ground claims and images in evidence.
- Check collage readability at a small display size.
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

**Reviewed source revision:** `ba7a0bb6d3567d124c51f6074625043bfe0b32eb`

[Original guide at the reviewed revision](https://github.com/heygen-com/hyperframes-community-skills/blob/ba7a0bb6d3567d124c51f6074625043bfe0b32eb/skills/vox-explainer/SKILL.md)

**Observed upstream license signal:** `Apache-2.0`. Check the engine, service, assets and skill package separately.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
