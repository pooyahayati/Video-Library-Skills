# Embedded Captions

Skill ID: `embedded-captions`

## Purpose and scope

Add plain or designed captions to a single-subject talking-head video.

Adds captions while preserving the original footage and timing.

## User guide

**Required input:** A single-subject clip and speech or transcript.

**Expected output:** A captioned video.

**Example request:**

```text
Use $video-library-skills to coordinate embedded-captions for this task:
Add plain or designed captions to a single-subject talking-head video.
I will provide: A single-subject clip and speech or transcript.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `captions`

Read versions from the selected installation and project lock. Initial model downloads may require internet access.

- Required: HyperFrames caption runtime from the selected installed guide; Bash for the observed local workflow; Project-local Sharp, Puppeteer/Chromium and GSAP; Transcription/alignment models; Persian font.
- Conditional: Subject matting model for behind-subject text.

**Cost:** Local execution; external services depend on the chosen route.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan embedded-captions
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Inspect the single-subject clip and align speech timing.
2. Fit caption text and style to the output frame.
3. Composite captions over the original clip and inspect the result.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Preserve original picture and timing.
- Keep Persian captions readable and synchronized with speech.
- Review right-to-left layout, fonts and line breaks where text is present.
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

**Packaging note:** The observed local copies and current upstream structure belong to different generations. Use one compatible family; for a newer version, follow that version's own entrypoint routing.

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
