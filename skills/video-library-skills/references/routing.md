# Routing and handoffs

For an individual shot, start with [shot planning](shot-planning.md). Keep the role of each input and the limits of the current operation when passing work between tools.

Select by requested artifact and constraints before searching names. The CLI deliberately returns advisory substring matches, including excluded cloud candidates; do not interpret ranking as understanding a sentence. Explicit engine/editor and existing project contracts outrank generic recommendations.

First complete the relevant [needs discovery](discovery.md), propose a structure grounded in available assets, and give the short route report. Raw-query matches can include negated engines, paid services and migration skills: resolve those semantically before selecting a workflow. `candidate` and `blocked` entries are excluded; an explicit offline flag also excludes mandatory cloud routes. Planning-only requests stop at the requested planning artifact and do not require the later render stack.

Apply the user's cost preference separately from network access. [Cost choices](costs.md) provides dated Free/Paid/Mixed labels and free runtime/skill recipes. `--budget free` excludes Paid/Mixed candidates from direct selection and returns alternatives for comparison. Read their actual scope and hardware requirements; selecting a free recipe does not authorize replacing an existing engine or accepting a weaker result.

| Result | Route | Material distinction |
|---|---|---|
| Evidence / input analysis | `research` | Optional Firecrawl or Gemini; public-source research avoids a paid API, and offline work uses supplied evidence only |
| Spoken script and scene handoff | `spoken-script` | No renderer or paid voice required; measure a real matching read or report timing unmeasured |
| Editorial comparison / applicable final package | `editorial-review` | Preserve the existing engine and brief; final-package schema is not appropriate for every output |
| Gemini-generated shot or revision | `gemini-shots` | Paid operation; preflight inputs, fresh explicit filenames, and actual output checks |
| Script / boards only | `preproduction` | Text planning; no renderer or provider account required |
| Local trims, remux, transcode | `local-edit` | FFmpeg workflow; do not scaffold a web app |
| Existing single-subject clip + captions | `captions` | Keep original timing; inspect transcription, fonts and optional matting |
| Editable Shotcut project | `editable-timeline` | Deliver `.mlt` and usable media paths; close editor before external edits |
| Interview selection for an NLE | `interview` | EDL/FCPXML import must be tested; choose local transcription for offline work |
| Narrated faceless video | `faceless` | Plan, assets, composition, audio, actual render |
| Product introduction | `product` | Use real product evidence and assets |
| Generative cinematic shots | `generative-film` | Continuity, model/schema choice, cost ceiling, job recovery, final assembly |
| Virtual presenter | `avatar` | Reuse an existing avatar when adequate; creation is optional |
| Mathematical explanation | `math` | Manim; LaTeX is conditional on formula rendering |
| Existing/named Remotion | `remotion` | Preserve React/package versions and engine choice |
| Beat-led clip | `music-video` | Supplied music controls pacing |
| Interactive presentation | `presentation` | A live deck is not a rendered movie |

These sequences are candidates, not all mandatory installs. Example: an existing avatar removes `heygen-avatar`; a provided timestamped transcript removes cloud transcription; a current consolidated HyperFrames head may contain an equivalent workflow reference instead of an old standalone child. Discover that mapping from the selected head, not by mixing generations. If a required legacy child is unavailable, say so and route to a documented equivalent only when it preserves the outcome.

Engine selection is contextual. HyperFrames is useful for HTML compositions, Remotion for React-based existing work, Manim for scientific scenes, FFmpeg for direct media transformations, Shotcut for manual continuation. Next.js is a web application framework and is not a default video engine. Cloud generation is separate from local assembly.

For named local tools consult `local_routes` before keyword matches. Verify the [shot route and the handoff](shot-planning.md) before proposing a different engine.

## Local production and reference work

For an actual master, local animation or an authorized clip study, start with [local production](local-production.md). Its route names belong to `scripts/local_video.py`, separate from catalog workflow IDs. Pick existing clips and direct editing where possible. For original motion choose the engine that can stage the actual event. Return observed frames, audio evidence and unresolved problems to the director. See [tool comparisons](movie-tools.md) before considering a new candidate.

## Stage contract

Pass one compact packet between children:

```json
{
  "objective": "requested artifact and audience",
  "stage": "script | storyboard | image | voice | generation | audio | animation | editing | captions | delivery",
  "inputs": [{"path": "local asset", "role": "source", "sha256": "when bound"}],
  "constraints": {"language": "fa", "offline": true, "budget": "user-provided or unknown"},
  "timing": {"duration_seconds": 60, "fps": 30, "width": 1080, "height": 1920},
  "selected_skill": {"id": "catalog identity", "installation": "resolved root", "lock": "project lock path"},
  "expected_output": "file or editable project",
  "acceptance": ["observable requested results"],
  "open_items": []
}
```

Numbers above are examples, never universal defaults. Omit unknown optional fields; do not invent a budget, platform limit, voice consent or media license. A downstream stage must reject missing required inputs, not fabricate them.

New capability gaps become intake candidates. Search authoritative sources and compare with current entries; do not install the entire ecosystem to fill one stage.
