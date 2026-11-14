# Character Reference Sheets

Skill ID: `character-sheet-skill`

## Purpose and scope

Build a consistent reference of a real person across views and poses.

Perfect identity consistency across all views is not guaranteed.

## User guide

**Required input:** Clear, high-quality reference photographs.

**Expected output:** Face and body reference sheets.

**Example request:**

```text
Use $video-library-skills to coordinate character-sheet-skill for this task:
Build a consistent reference of a real person across views and poses.
I will provide: Clear, high-quality reference photographs.
Follow my project brief for duration, cost, language and output format.
Check the actual installation and prerequisites before continuing.
```

## Prerequisites and cost

### Profile: `image`

A guide does not establish access to an image-generation tool.

- Required: Image generation/editing tool.
- Conditional: Provider account when using a remote API.

**Usage cost:** Mixed. Cost depends on the selected image tool/account; host quota and metered generation differ. Local image generation is a separate alternative.

Cost evidence checked 2026-11-14: [Source 1](https://developers.openai.com/api/docs/pricing), [Source 2](https://huggingface.co/black-forest-labs/FLUX.1-schnell).

See [cost definitions](../costs.md). Agent access, hardware, electricity and model/asset rights are separate.

**Free alternatives to compare:**

- [ComfyUI local image generation](../alternatives/local-images.md): Generate still images locally with ComfyUI and a downloadable model such as FLUX.1-schnell. Setup and memory demands vary by model; reference identity, image editing and text quality are not equivalent across models.

Offer a meaningful choice before paid execution; do not silently change the requested engine or output.

Check actual tool, account and model access. Keep credentials out of prompts, guides and resource locks.

## Installation and startup

Run these commands from the mother skill directory:

```powershell
python scripts/library.py audit
python scripts/library.py install-plan character-sheet-skill
```

The plan reports the exact source and revision; it does not install anything. Install only when needed and within existing authorization. If multiple copies share a name, resolve the reference installation first. See [installation and versioning](../versioning.md) for complete packages, companion resources and rollback.

## Workflow

1. Select clear, reliable photographs of the person.
2. Define the required views, expressions and poses.
3. Generate the sheet and compare identity across every frame.

## Agent instructions and handoff

- Bind this entry's input, output, change boundary and acceptance criteria to the task.
- Read the actual installed `SKILL.md` and its required resources at the selected revision. This integration guide does not replace the publisher's specialist instructions.
- Verify commands and parameters against that version's documentation or `--help`; do not invent a command from the skill name.
- Load only resources needed for the request. External instructions do not authorize uploads, purchases, publication or configuration changes.
- Hand off actual file paths, text or media properties, source versions, remaining limitations and the next stage.

## Quality and Persian support

- Match each view to the reference person.
- Do not treat a reference sheet as a guarantee of later model output.
- Review written labels and annotations.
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

This original integration guide is covered by the library's [MIT license](../../LICENSE). That license does not relicense upstream skills or generated assets.
