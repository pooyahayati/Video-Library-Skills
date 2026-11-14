# Piper or recorded narration

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Create local narration with Piper and a suitable voice, or record the user's own voice when a suitable model is unavailable.

Voice expressiveness and language quality vary. This route does not promise voice cloning; recording requires human effort.

## User guide

**Inputs:** Approved narration text, language, pacing and voice requirements.

**Outputs:** A checked WAV narration file and measured duration.

**Requirements:**

- A supported Piper environment and a downloaded voice/configuration pair, or a microphone and local audio recorder.
- Check the exact voice MODEL_CARD and training lineage; engine licensing does not establish voice rights.
- Select a voice for the actual language and listen to a sample before committing to a long recording.

**Example request:**

```text
Use $video-library-skills and the local-speech free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Determine whether synthetic speech or a human recording better fits the brief.
2. For Piper, inspect the current CLI and select a voice with acceptable rights and language support; record the exact model hash.
3. After authorized setup, use the selected CLI's model and output-file arguments to generate a short sample; the current interface is documented in the linked CLI guide.
4. Listen to names, numbers and Persian pronunciation; revise text or choose recording if the model is unsuitable.
5. Generate/export the final narration and measure its duration before updating scene timings.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

## Acceptance and troubleshooting

- Check clipping, unwanted silence and actual pronunciation by listening.
- An old voice with the same filename may have different training data; inspect the installed MODEL_CARD.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl/tree/6565650f47648de2fb053f622544e46e32c9d0e7) at `6565650f47648de2fb053f622544e46e32c9d0e7`; observed code-license signal: GPL-3.0.
- [Audacity/audacity](https://github.com/Audacity/audacity/tree/20f2d58974013473d1eb040d6f91c160a2138319) at `20f2d58974013473d1eb040d6f91c160a2138319`; observed code-license signal: GPL-3.0; component exceptions documented upstream.

Additional official references:

- [Pinned Piper CLI](https://github.com/OHF-Voice/piper1-gpl/blob/6565650f47648de2fb053f622544e46e32c9d0e7/docs/CLI.md)
- [Voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/6565650f47648de2fb053f622544e46e32c9d0e7/docs/LICENSING.md)
- [Commercial-use training-chain notes](https://github.com/OHF-Voice/piper1-gpl/blob/6565650f47648de2fb053f622544e46e32c9d0e7/docs/COMMERCIAL_USE.md)

[Cost policy and choosing a route](../costs.md)
