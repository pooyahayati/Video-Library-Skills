# Local transcription, translation and new narration

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** composed-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Combine local transcription, reviewed translation, recorded/Piper narration and local editing to make a dubbed version.

More manual work; does not promise cloned voices, automatic lip synchronization or identical speaker identity.

## User guide

**Inputs:** Original media, target language and translated/approved dialogue.

**Outputs:** Dubbed media with separate translated text and narration files.

**Requirements:**

- The local-transcription, local-speech and local-editing routes or already installed equivalents.
- A capable available text agent or human translator; its access cost is separate.
- Language/voice rights and time for timing correction.

**Example request:**

```text
Use $video-library-skills and the local-dubbing free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Transcribe locally and correct the source text before translation.
2. Translate with available approved tools or a human; preserve meaning and mark uncertain names.
3. Record or synthesize an appropriate voice locally, without claiming voice cloning.
4. Fit dialogue timing to the original and mix with an authorized background track.
5. Export to a new path and listen/watch for alignment, omissions and sound balance.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md), [persian-writing](../skills/persian-writing.md).

## Acceptance and troubleshooting

- Do not advertise a narration replacement as lip-synchronized dubbing.
- If the brief requires exact voice cloning or lip sync, report the capability gap and present choices before continuing.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [openai/whisper](https://github.com/openai/whisper/tree/86098128c0b4f24f0e2aa2994de830614b474227) at `86098128c0b4f24f0e2aa2994de830614b474227`; observed code-license signal: MIT.
- [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl/tree/6565650f47648de2fb053f622544e46e32c9d0e7) at `6565650f47648de2fb053f622544e46e32c9d0e7`; observed code-license signal: GPL-3.0.
- [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/c74097e06565644f0cbfdc9482d3630df96bb28f) at `c74097e06565644f0cbfdc9482d3630df96bb28f`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
