# Audacity recording, effects and mixing

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Record narration or original sound effects, synthesize basic tones/noise, and edit/mix local audio in Audacity.

Manual recording and sound design replace prompt-based effects generation; this is not equivalent to a text-to-sound API.

## User guide

**Inputs:** Local recordings, sound-design requirements and narration/music tracks.

**Outputs:** Edited WAV/other audio and an editable project when requested.

**Requirements:**

- The official local Audacity application; microphone only when recording.
- Supplied or self-recorded audio with appropriate usage rights.

**Example request:**

```text
Use $video-library-skills and the local-audio free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Choose recording, basic synthesis or an existing owned asset based on the desired sound.
2. Use the official local application and keep cloud/upload features outside the selected route.
3. Record or import audio, edit timing and apply supported effects to a working copy.
4. Balance narration and music; listen for clipping, noise and abrupt transitions.
5. Export audio and retain the project and original recordings.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

## Acceptance and troubleshooting

- Manual sound design may not reproduce an elaborate cinematic effect; show the tradeoff before selection.
- Inspect export sample rate, channels, duration and playback.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [Audacity/audacity](https://github.com/Audacity/audacity/tree/20f2d58974013473d1eb040d6f91c160a2138319) at `20f2d58974013473d1eb040d6f91c160a2138319`; observed code-license signal: GPL-3.0; component exceptions documented upstream.

[Cost policy and choosing a route](../costs.md)
