# SadTalker local talking portrait

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Animate an authorized portrait using a supplied narration track with SadTalker.

An older talking-portrait pipeline, not a full-body studio avatar or multilingual translation service. Visual quality and modern-platform setup are unverified here.

## User guide

**Inputs:** A suitable portrait, rights to use it and the intended spoken-audio file.

**Outputs:** A talking-portrait clip for later assembly.

**Requirements:**

- Portrait, narration and reviewed model weights.
- An isolated environment compatible with the older upstream dependencies; check current OS/GPU feasibility before selecting it.
- Review third-party model/enhancer terms separately from the main code license.

**Example request:**

```text
Use $video-library-skills and the local-avatar free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Confirm that a talking portrait meets the requested presentation style; explain the narrower capability before choosing it.
2. Review the pinned README, complete license exceptions and exact checkpoint instructions.
3. Use a separate environment; if the legacy stack cannot be supported on the host, report the blocker before changing the project.
4. Generate a short authorized sample and inspect lip sync, face stability, crop and audio duration.
5. Deliver the clip with its inputs/settings; combine it with titles or other scenes through the editing route.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md).

## Acceptance and troubleshooting

- Listen and watch the real sample; an exit-zero inference command is not quality acceptance.
- If animation is unsuitable, offer a clearly labeled static portrait with narration or a paid avatar service for user choice.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker/tree/cd4c0465ae0b54a6f85af57f5c65fec9fe23e7f8) at `cd4c0465ae0b54a6f85af57f5c65fec9fe23e7f8`; observed code-license signal: Apache-2.0 with third-party exceptions.

[Cost policy and choosing a route](../costs.md)
