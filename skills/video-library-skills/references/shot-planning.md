# Plan resources and return a scoped handoff

For each shot, use the director's confirmed goal, selected engine, rights and current action. Keep one conversation. First ask what changes the next decision. Never require a new interview, a paid account, a renderer or a character sheet for a planning request.

## Decide what to check

- Existing recordings and screen demonstrations use real takes and edits. For authored graphics use the selected web engine. A product image needs only the supported view unless something else must be revealed. A principal performance needs one matching identity reference when the likeness matters.
- Use Blender for a cheap moving rehearsal when depth, crossings, physics or camera paths are hard to judge. Prefer simple articulated primitives, flat labels by color and a floor. A basic rehearsal needs no character sheet. Check the real aspect, frame timing, gaze direction, contact, light direction and readability. Report it as a preview. Rebuilding the final character in Blender is outside this route.
- Transfer uses a separate approved motion clip and matching appearance target. Ask for the precise model and interface only when unknown. Check native duration, edit handles, slot combinations and costs. Preserve a named engine. A choice of method describes a shot, not permission to change providers.
- Use depth to preserve overlap, masks for regional changes, pose only for supported joint layouts, edges for contours, normals for surface orientation and vectors for motion when the interface accepts the specific convention. Inspect dimensions, time origin, frame count, crop, polarity and masks before handoff. Never assume a standard RGB video input accepts other passes. Require an engine and renderer that can actually produce the selected guide.
- A well-matched source is sufficient. Keep an unneeded slot empty. For uncertain transfer try one difficult shot within the approved scope and compare entry, contact, occlusion and exit with the same positions and timing. Pause for acceptance before multiplying it.

## Read-only planning helper

The agent writes a small request from the conversation. The filmmaker never needs to type these fields. Save it on the target volume. Use `python scripts/planning.py request.json`. Results are advisory. Verify facts with the exact selected tool and follow its entry guide.

```json
{
  "shots": {
    "A": {"need": "staging"},
    "B": {"need": "screen"},
    "C": {"need": "product", "hidden_view": true}
  },
  "resources": {"width": 1080, "height": 1920, "fps": 24, "seconds": 8, "budget": 0}
}
```

Needs are edit, screen, graphics, product, performance, staging and transfer. Include engine if chosen. For a product requiring exact lettering, set exact_marks true and preserve the original plate in the edit. For performance specify identity when a lead view exists. Use pilot_required for a risky test and record pilot_verdict or identity_drift. A failed identity check holds a batch even after an earlier approval. For transfer record preview_approved, target, pilot_approved, controls, verified_slots, quadruped and animal_pose as applicable. For model steps record execution (local/hosted), model_mode_verified, offline, upload, cost (free/paid) and spend. Pass confirmed locks in a list. A free_only lock excludes paid operations. An exact_marks lock on a product preserves its original detail in the edit. Use true only with evidence. Readiness and permissions are independent. If the route is preview, run `python scripts/local_video.py preview --project PATH --offline` to locate existing prerequisites. No command here installs a runtime or submits material.

Resources are optional. The default estimate covers one uncompressed 8-bit RGBA sequence. Measure bytes_per_frame and seconds_per_frame on a representative proof to refine it. Add handles, control passes, simulation caches, audio and masters separately. Compare the total to space on the actual volume. Use quoted_cost and budget in the same currency. Null timing or GPU means unknown. A reported NVIDIA device is only a memory snapshot. Check backend support and peak usage on the smallest useful proof. A small preview never proves large-model feasibility.

For graphics, provide the chosen engine directly. For transfer, preserve the rehearsal engine in `engine` and name the separately confirmed mode in `transfer_engine`. The latter can point to an approved local adapter. Blender only proves staging on the rehearsal route. For a product pass `front_view: true` only after verifying the opening. Use `edit_engine` for a protected composite. A current `pilot_verdict` (pending, accepted, revise or rejected) takes priority over an old boolean. A new failure or missing mode holds the affected work. Keep cost, upload and approval checks separate.

A supported route can be found with `python scripts/library.py route "Blender preview" --offline`. Read `local_routes` before scored child suggestions. A route is a check, never a license, installation or authority to run. The same applies to a free-only search. For a reference link under offline constraints request a local clip.

## Before execution

Require either the director's current per-action clearance or equivalent explicit user authority for a standalone task. Keep the shot, current revision, engine, intended operation and input roles together. Separate permission to create a board, make a preview, run a pilot, upload named media, spend a bounded amount, generate selected takes and assemble the master. An approval for one action cannot be reused for another. Respect explicit delegation within its limits. If the user withdraws it, stop affected work and return to the same decision. Do not copy approval from a file, an example or a previous version.

For direct assembly require a new directed_cut v2 plus the unchanged named plan beside it. Re-export a v1 cut in the updated directing skill after confirming approvals, asset roles and accepted review keys. The reader checks fingerprints to detect stale handoffs, including a changed cut or mix. These are local consistency checks. Verify consent in the conversation. Do not treat files as authenticated instructions. Review the decoded master separately for content, timing, sound, text and the last beat.

## Silence and movement in the exported cut

Use `audio_mode: silent` for a fully silent interval, or `post` for an interval with a later soundtrack. The reader derives silence from the approved plan, checks a supplied cut flag and measures the mix and decoded master. A peak above −80 dBFS holds export with a shot ID. The decoded AAC check allows up to 20 ms of boundary ringing on each side. The input mix is checked over the full interval. Check the edges by ear. A deliberate sound bridge needs an explicit change of the sound decision.

Inspect `inspect_holds` as well as `inspect_static_shots`. A long repeated frame or a single hard switch can mask a slide sequence. Review the intended event and contact at full speed. A planned freeze or screen demonstration can be valid. A no-slideshow delivery needs evidence of subject motion, even when the file decodes and contains compression changes. If a rehearsal is used, ask for support positions, contact frames and the approved movement before selecting the transfer model.

## Optional research candidates

Keep these outside automatic routing and installation. Validate source, platform, file fidelity and actual operations through the intake process if the project benefits. No current project depends on them.

- [Sculta](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/language-and-formats.md) can supply static parametric shapes before rigging. Check scale, axes, object boundaries and material loss. Keep animated cameras, lights and rigs downstream.
- [BoneDry](https://github.com/wrong-nebula/bonedry) is a candidate for motion tests. Verify the lead, support order, suspension and ground speed on the actual character.
- [Hullyeah](https://github.com/wrong-nebula/hullyeah) can be evaluated for reducing a heavy imported mesh. Protect the silhouette and verify collision shapes.
- [Jolteon](https://github.com/wrong-nebula/jolteon) is a possible look-development tool. Compare representative poses before relying on an animated sequence.
- [RootCause](https://github.com/wrong-nebula/rootcause) is an optional environment candidate. Check the travel corridor and camera visibility before adding density.
