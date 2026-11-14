# Ultimate Vocal Remover local separation

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Separate vocals and accompaniment locally using Ultimate Vocal Remover and a suitable separation model.

Music-source separation differs from speech denoising; test the real noise/music condition and expect artifacts.

## User guide

**Inputs:** A local mixed recording and the desired retained stem.

**Outputs:** Separated stems for listening and further editing.

**Requirements:**

- Supported UVR installation, model files and sufficient memory.
- CPU/GPU feasibility depends on the selected model; inspect official device requirements.
- Input recording rights and applicable model terms.

**Example request:**

```text
Use $video-library-skills and the local-separation free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Identify whether the problem is background music, noise or overlapping speakers; do not promise one model solves all three.
2. Review the pinned UVR setup and select a model for that separation task.
3. Process a short working copy and compare retained speech and background leakage.
4. Adjust only supported settings or choose noise reduction if separation is the wrong operation.
5. Export stems and retain the original for reconstruction or rollback.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

## Acceptance and troubleshooting

- Check removed consonants, watery artifacts, alignment and output channels.
- For memory errors reduce supported segment/window settings; do not overwrite the source.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui/tree/a5f88453bfb2b38b05a965bcf67727243e0cbf19) at `a5f88453bfb2b38b05a965bcf67727243e0cbf19`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
