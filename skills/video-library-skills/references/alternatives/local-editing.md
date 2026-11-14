# FFmpeg and Shotcut local editing

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** skill-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Trim, combine, encode, mix and add ordinary captions locally, with an editable Shotcut timeline when needed.

Ordinary captions and editing do not reproduce every depth-aware/VFX caption treatment or proprietary-editor interchange format.

## User guide

**Inputs:** Source files, requested edits, output specification and any timed text.

**Outputs:** Final media and, when selected, an editable MLT project.

**Requirements:**

- Native FFmpeg/ffprobe; Shotcut only for the editable-timeline branch.
- Actual source media and supplied/corrected timed captions.
- Suitable fonts and subtitle filters for Persian output.

**Example request:**

```text
Use $video-library-skills and the local-editing free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Read the selected ffmpeg-skill or shotcut-mlt guide and actual installed instructions.
2. Probe inputs, preserve originals and plan the exact requested edit.
3. Use existing reviewed child tooling for the operations; choose a new output path.
4. For editable output, import/reopen the actual MLT project in the intended editor.
5. Check final dimensions, duration, audio, captions and playback against the brief.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [ffmpeg-skill](../skills/ffmpeg-skill.md), [shotcut-mlt](../skills/shotcut-mlt.md).

## Acceptance and troubleshooting

- A timeline or EDL is not the final rendered video.
- Persian captions require a real shaping/readability check.
- A different editor or simpler caption style is a user-visible choice, not an automatic substitution.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/c74097e06565644f0cbfdc9482d3630df96bb28f) at `c74097e06565644f0cbfdc9482d3630df96bb28f`; observed code-license signal: MIT.
- [cmmo/shotcut-mlt-skill](https://github.com/cmmo/shotcut-mlt-skill/tree/7c55329634d0d4ce263777b39154e7366c7de266) at `7c55329634d0d4ce263777b39154e7366c7de266`; observed code-license signal: MIT.

Additional official references:

- [Shotcut official project](https://shotcut.org/)

[Cost policy and choosing a route](../costs.md)
