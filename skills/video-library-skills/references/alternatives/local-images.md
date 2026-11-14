# ComfyUI local image generation

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Generate still images locally with ComfyUI and a downloadable model such as FLUX.1-schnell.

Setup and memory demands vary by model; reference identity, image editing and text quality are not equivalent across models.

## User guide

**Inputs:** Image brief, dimensions and any authorized reference images.

**Outputs:** Image files and the saved workflow/model/seed settings.

**Requirements:**

- Compatible local hardware, a supported ComfyUI installation and enough memory/storage for the selected model.
- Initial model download; the selected host may require sign-in and acceptance of download terms.
- A local-only workflow using reviewed nodes and no paid API nodes.

**Example request:**

```text
Use $video-library-skills and the local-images free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Inspect the selected ComfyUI version and official workflow template before installation.
2. Choose a no-fee downloadable checkpoint whose terms match the task; record its revision and checksum.
3. Use a local workflow; inspect custom nodes before adding them and leave paid API nodes out.
4. Generate a small preview, inspect anatomy, identity and composition, then refine only the chosen image.
5. Save the image and workflow; add precise Persian typography in the composition stage when generation cannot render it reliably.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

## Acceptance and troubleshooting

- Check real output dimensions and character consistency; do not infer them from the prompt.
- For out-of-memory failures, reduce resolution/batch or select a supported smaller model; do not silently rent a GPU.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI/tree/eee59185ff4f43ae2d9ad122b245619d27d9daad) at `eee59185ff4f43ae2d9ad122b245619d27d9daad`; observed code-license signal: GPL-3.0.

Additional official references:

- [FLUX.1-schnell model card and local ComfyUI support](https://huggingface.co/black-forest-labs/FLUX.1-schnell)

[Cost policy and choosing a route](../costs.md)
