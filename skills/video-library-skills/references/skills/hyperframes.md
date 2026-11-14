# HyperFrames Entry Point

Skill ID: `hyperframes`

## Purpose and scope

Identify the request and select a composition, editing or rendering route.

Media generation and sample renders have not been tested in this library review.

## User guide

**Required input:** The user request and project state.

**Expected output:** A suitable route and coordinated specialist work.

**Example request:**

```text
Use $video-library-skills to coordinate hyperframes for this task:
Identify the request and select a composition, editing or rendering route.
I will provide: The user request and project state.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `hyperframes`

Keep plugin, CLI and skill generations compatible. Do not combine an older guide with a newer entrypoint.

- Required: Exact HyperFrames CLI from the installed skill or plugin manifest; Node.js version compatible with that CLI; Renderer/browser required by that release.
- Conditional: Local model downloads; Provider credentials for selected media; Fonts and codec-specific tools.

**Usage cost:** Free. The local planning/composition/rendering branch has no extra provider fee; supplied assets and agent access are separate.

Cost evidence checked 2026-11-14: [Source 1](https://github.com/heygen-com/hyperframes/blob/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee/README.md).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan hyperframes
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Identify the request type and existing project state.
2. Load the engine contract and only the selected workflow guidance.
3. Coordinate composition, frame review and delivery within that version.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Match the route to the requested artifact.
- Keep old and new guide generations separate.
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

**Reviewed source revision:** `58ef24c6d88634ff42f60b0435f3685ccfa2d459`

[Original guide at the reviewed revision](https://github.com/heygen-com/hyperframes/blob/58ef24c6d88634ff42f60b0435f3685ccfa2d459/skills/hyperframes/SKILL.md)

A reliable upstream package license has not been recorded. Review it before redistributing that publisher's files.

**Packaging note:** The observed local copies and current upstream structure belong to different generations. Use one compatible family; for a newer version, follow that version's own entrypoint routing.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
