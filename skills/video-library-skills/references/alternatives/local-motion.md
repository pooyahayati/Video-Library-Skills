# HyperFrames local motion and supplied assets

**Usage cost:** Free for the documented local route. Agent access, hardware, electricity and any rented compute are separate.

**Route type:** skill-route. This is a library integration recipe; it is not an upstream agent skill unless an existing child is explicitly linked below.

## Fit and tradeoffs

Render HTML motion, presentations and explainers locally using supplied assets or separately selected free media routes.

Local rendering has no per-render fee; optional hosted media/cloud compute are separate. This does not silently migrate an existing Remotion project or replace private Figma access.

## User guide

**Inputs:** Scene plan, local media and any accessible SVG/PNG/design specifications.

**Outputs:** Rendered motion video or the requested editable/live presentation.

**Requirements:**

- A compatible HyperFrames skill family, Node/browser renderer and native media requirements.
- Local owned/licensed images, audio and design exports, or explicit free generation choices.

**Example request:**

```text
Use $video-library-skills and the local-motion free route for my supplied inputs. Explain hardware needs and capability differences, preserve my project, and ask only material missing questions. Do not use paid endpoints.
```

## Agent workflow

1. Preserve the user's engine choice; propose a switch only when it is actually needed and explain its impact.
2. Read the compatible HyperFrames entrypoint before its selected child guides.
3. Resolve media from supplied local assets or a chosen no-fee route; do not select hosted generation automatically.
4. Build and preview a small composition, inspect fonts/timing and render locally.
5. Check the output and retain the editable composition and resource versions.

## Installation and version control

Inspect the official source at the reviewed revision below and its current supported installation instructions before setup. Check whether the tool is already present. Use a separate environment or the official packaged application, preserve project dependencies, and install only the chosen route within existing authorization. Do not treat a runtime repository as an installable `SKILL.md` package.

Record the selected source/release, package lock, model revision and downloaded-file hashes with the project. Repository pins below are reviewed reference points, not an instruction to downgrade a working installation or a claim that model weights are locked. Read changes before upgrading. Retain the old environment and project files for rollback.

Existing child guides: [hyperframes](../skills/hyperframes.md), [hyperframes-cli](../skills/hyperframes-cli.md).

## Acceptance and troubleshooting

- A free rendering engine does not make a paid media node free.
- For Remotion, first check free-license eligibility; migration is a separate decision.
- Figma import still needs accessible source/export files; recreating from images is a narrower alternative.
- If the local route cannot meet the requested capability or hardware limit, explain the gap and offer a narrower output or the priced option. Never submit a paid job as an automatic fallback.
- Preserve original inputs and write to a new output path. Diagnose the actual error before changing models or environments.

## Evidence and limits

Source and documentation review: 2026-11-14. This route was not installed or executed in this update. Its model quality, platform compatibility and Persian output remain unverified until a relevant local smoke test succeeds. Earlier FFmpeg evidence covers only the operations recorded in [runtime validation](../runtime-validation.md), not this whole recipe.

Software, model weights, voices, input assets and generated outputs can have different terms. A no-fee route is not a blanket license grant. Review the exact assets selected for the intended use.

Reviewed repositories:

- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee) at `fe8d93056cbec121367fc6cfd2dbcab0bc7f17ee`; observed code-license signal: Apache-2.0.

[Cost policy and choosing a route](../costs.md)
