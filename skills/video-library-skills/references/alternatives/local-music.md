# ACE-Step local music

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Generate music locally with ACE-Step 1.5 and an appropriate downloaded model.

Model setup and generation time vary; local output is not guaranteed to match a hosted music service's style or vocals.

## User guide

**Inputs:** Music brief, target duration and optional authorized lyrics/reference audio.

**Outputs:** Audio file plus model, prompt and generation settings.

**Requirements:**

- A supported Python environment, model storage and hardware selected from the upstream model table.
- GPU is recommended; small and XL configurations have materially different memory requirements.
- Inspect the selected model/LoRA terms and rights in supplied lyrics or reference audio.

**Example request:**

```text
Use $video-library-skills and the local-music free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Select the actual task: background music, instrumental or song, and clarify vocals only when needed.
2. Read the pinned installation and inference guides; use the suitable model size rather than assuming all variants fit the same GPU.
3. After authorized setup, launch the local interface documented by that version; inspect any first-run weight downloads.
4. Generate a short sample, listen for artifacts and unwanted lyrics, then produce the chosen duration.
5. Pass the actual audio to mixing/editing with voice ducking and measured duration.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md).

## Acceptance and troubleshooting

- Listen to the output and check duration; do not advertise benchmark times as host performance.
- For memory failure, use a documented smaller model/offload configuration; no automatic hosted fallback.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [ace-step/ACE-Step-1.5](https://github.com/ace-step/ACE-Step-1.5/tree/ca1e85fe9430179831e6bc6be790c332190a3866) at `ca1e85fe9430179831e6bc6be790c332190a3866`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
