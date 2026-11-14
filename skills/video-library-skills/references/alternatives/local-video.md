# Wan local generated shots

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Generate actual video shots locally with the reviewed Wan2.1 family, then assemble them with the editing route.

Local compute can be slow; image conditioning, identity continuity and camera control depend on the chosen checkpoint. This is not an API-compatible replacement.

## User guide

**Inputs:** Approved shot prompts, timing targets and optional reference frames.

**Outputs:** Generated shot files, generation settings and an assembly plan.

**Requirements:**

- A compatible GPU/PyTorch environment and downloaded checkpoints.
- The reference T2V-1.3B configuration documents about 8.19 GB VRAM; larger/image-conditioned models need their own check.
- Time and disk space for model setup and iterative renders.

**Example request:**

```text
Use $video-library-skills and the local-video free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Read the pinned Wan README and choose the task/checkpoint that actually supports the requested input.
2. Inspect the host GPU and exact environment requirements before downloading weights or installing dependencies.
3. Record code and model revisions; follow that version's generation interface rather than guessing command flags.
4. Render one short low-resolution shot and inspect motion, identity, duration and artifacts.
5. Generate accepted shots and pass actual files to ffmpeg-skill or shotcut-mlt for assembly, audio and export.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md), [shotcut-mlt](../skills/shotcut-mlt.md).

## Acceptance and troubleshooting

- Measure each clip; a still-image pan is a different creative choice and must be labeled as such.
- Reduce workload after a measured memory failure; a paid provider remains an explicit choice.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1/tree/9737cba9c1c3c4d04b33fcad41c111989865d315) at `9737cba9c1c3c4d04b33fcad41c111989865d315`; observed code-license signal: Apache-2.0.
- [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/c74097e06565644f0cbfdc9482d3630df96bb28f) at `c74097e06565644f0cbfdc9482d3630df96bb28f`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
