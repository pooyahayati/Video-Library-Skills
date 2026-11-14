# Local script and storyboard planning

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** skill-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Create a script, shot list and storyboard descriptions from supplied facts and references without purchasing generated media.

No extra media-service fee; does not generate finished pictures, speech or video.

## User guide

**Inputs:** Goal, audience, factual source material and any existing references.

**Outputs:** Script and scene/shot plan with proposed timing.

**Requirements:**

- An available text agent or manual authoring environment; its existing access cost is separate.
- Source facts and user-owned reference text/images.

**Example request:**

```text
Use $video-library-skills and the local-planning free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Clarify the intended viewer action and requested deliverable; reuse confirmed facts.
2. Read only the needed planning child; if unavailable, provide ordinary text planning without claiming to have executed it.
3. Work from supplied reference files or transcripts instead of requiring a scraping subscription.
4. Draft scene purpose, visuals, narration and tentative timing; mark missing facts.
5. Hand the confirmed plan to a chosen image, speech or editing route.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [persian-writing](../skills/persian-writing.md), [video-skill](../skills/video-skill.md), [storyboard-prompt-assistant](../skills/storyboard-prompt-assistant.md).

## Acceptance and troubleshooting

- Check factual steps against the source and label proposed timing.
- A missing reference video cannot be replaced by an invented visual analysis.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [promptmetrics/video-skill](https://github.com/promptmetrics/video-skill/tree/544723f3c185ffa67d158958eb1d0fee128a1781) at `544723f3c185ffa67d158958eb1d0fee128a1781`; observed code-license signal: MIT.
- [seaartpublic/skills](https://github.com/seaartpublic/skills/tree/a3edc17605d525b54b2a5f61a4800f2dd8dd8b30) at `a3edc17605d525b54b2a5f61a4800f2dd8dd8b30`; observed code-license signal: MIT.

[Cost policy and choosing a route](../costs.md)
