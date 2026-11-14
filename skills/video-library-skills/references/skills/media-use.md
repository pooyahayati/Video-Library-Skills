# Media Sourcing and Management

Skill ID: `media-use`

## Purpose and scope

Acquire and manage images, voiceover, music, effects and other assets.

Access and cost vary with the selected route and provider.

## User guide

**Required input:** Scene asset requirements and existing project files.

**Expected output:** Local media files and source records.

**Example request:**

```text
Use $video-library-skills to coordinate media-use for this task:
Acquire and manage images, voiceover, music, effects and other assets.
I will provide: Scene asset requirements and existing project files.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `hyperframes`

Keep plugin, CLI and skill generations compatible. Do not combine an older guide with a newer entrypoint.

- Required: Exact HyperFrames CLI from the installed skill or plugin manifest; Node.js version compatible with that CLI; Renderer/browser required by that release.
- Conditional: Local model downloads; Provider credentials for selected media; Fonts and codec-specific tools.

**Cost:** Local execution; external services depend on the chosen route.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan media-use
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. List each scene's media needs and existing assets.
2. Choose a suitable local source or provider.
3. Keep a stable asset file and source record with the project.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Do not substitute temporary or expiring URLs for final files.
- Record the source and usage rights of every asset.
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

[Original guide at the reviewed revision](https://github.com/heygen-com/hyperframes/blob/58ef24c6d88634ff42f60b0435f3685ccfa2d459/skills/media-use/SKILL.md)

A reliable upstream package license has not been recorded. Review it before redistributing that publisher's files.

**Packaging note:** The observed local copies and current upstream structure belong to different generations. Use one compatible family; for a newer version, follow that version's own entrypoint routing.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
