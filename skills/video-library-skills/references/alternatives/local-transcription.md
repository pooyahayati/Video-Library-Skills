# Whisper local transcription

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** runtime-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Transcribe local audio and prepare timed subtitle text with the open-source Whisper repository.

Transcripts and timings need correction; speaker diarization is not supplied by the basic Whisper route.

## User guide

**Inputs:** Local audio/video with speech and its known language.

**Outputs:** Transcript and SRT/VTT timestamps for review and later styling.

**Requirements:**

- A compatible isolated Python/PyTorch environment, native FFmpeg and downloaded model weights.
- CPU operation is possible; memory and speed depend on model size and hardware.
- Use a multilingual model for Persian, not an English-only .en checkpoint.

**Example request:**

```text
Use $video-library-skills to transcribe my local Persian interview with the local-transcription route. Keep processing local, preserve the original, and provide corrected SRT timestamps. Explain any missing model or runtime first.
```

## Agent workflow

1. Probe the real input and extract an audio working copy if needed.
2. Inspect the pinned Whisper documentation and supported environment; select a model appropriate to the available hardware.
3. Transcribe a short sample locally, with the actual language and transcription task.
4. Correct names, punctuation and timestamps against the audio; preserve uncertain sections for review.
5. Export timed text and pass it to the existing project's caption implementation; keep Remotion projects in Remotion when requested.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md).

## Acceptance and troubleshooting

- The translation task targets English; it is not a general translator into Persian.
- Do not invent speaker IDs or exact words in silent/noisy sections.
- Inspect actual Persian shaping after caption rendering, not just the subtitle text file.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [openai/whisper](https://github.com/openai/whisper/tree/86098128c0b4f24f0e2aa2994de830614b474227) at `86098128c0b4f24f0e2aa2994de830614b474227`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
