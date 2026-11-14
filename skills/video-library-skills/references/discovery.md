# Needs Discovery and Video Structure

Start with the viewer and intended result. Skill names and engines come after the need is understood. Read relevant project files and conversation context before asking the user to repeat information.

## Build the smallest useful brief

Keep confirmed facts, file observations, proposals and unresolved questions distinct. Reuse an existing brief; for multi-stage work, persist a compact `VIDEO-BRIEF.md` in the project when useful. A simple trim may need only the conversation and source-file probe.

| Decision | Establish | Ask only when it matters |
|---|---|---|
| Goal | What the viewer should understand, feel or do | Teach a step, introduce a product, persuade, entertain, document or edit an existing clip? |
| Audience | Who is watching and what they already know | New users, customers or specialists? |
| Message | One central takeaway and supporting facts | What must the viewer remember? Are source facts available? |
| Deliverable | Advice, script, storyboard, assets, editable project or final video | What should be delivered in this task? |
| Inputs | Actual footage, text, screenshots, brand assets, voice and references | What does the user have, and what needs creation? Inspect supplied files instead of guessing. |
| Format | Destination, length, framing, language and accessibility | Which requirement changes composition or delivery? Unknown duration can remain open during initial ideation. |
| Constraints | Existing project/engine, budget, local-only processing, deadline and usage rights | Clarify only constraints that block the next decision or would change cost/exposure. |

Do not make every field mandatory for every task. Do not ask users to choose libraries they do not understand. Explain a practical recommendation and its relevant tradeoff.

For a cost-bearing step, reuse the budget preference or offer a concise free-versus-paid choice when it affects the result. Check hardware before presenting local GPU generation as feasible. Include the cost branch in the route report; a free plan's quota and rights may differ from the API. See [costs and alternatives](costs.md).

## Ask adaptive questions

For a vague business-video request, start with the desired viewer action and audience, then ask what the business offers or what material is available. Offer 2-3 practical choices, such as a short product introduction, a how-to demonstration or a customer story. Use the answer to narrow the next question.

For a clear 45-second tutorial with a named audience and topic, do not ask those facts again. Inspect the inputs and ask only for missing factual steps or an unavailable asset needed to avoid inventing the demonstration. You can draft a provisional outline while the missing detail is obtained.

For existing footage, probe duration, frame rate and dimensions rather than asking the user. Missing file paths, an unclear cut selection or contradictory output requirements can require a question. A request for captions without audio or a transcript cannot be completed by inventing words.

Ask normally 1-3 focused questions together, in the user's language. With an asynchronous question tool, continue work independent of the answers. Do not treat waiting or silence as an answer. Distinguish a question needed to understand the result from permission for an external or paid action; existing authorization persists.

## Propose structure before choosing the full toolchain

Use the requested format, not a universal template:

| Video type | Useful initial structure |
|---|---|
| Product introduction | Viewer problem -> actual demonstration/value -> supporting proof -> relevant next action |
| Tutorial/explainer | Question or outcome -> ordered steps -> example/result -> recap |
| Narrative short | Setup -> meaningful change or conflict -> payoff |
| Scientific animation | Concept -> visual relationship -> worked example -> takeaway |
| Talking-head enhancement | Preserve speech/timing -> selected emphasis/overlays -> readable captions where requested |
| Trim/convert/caption only | Preserve source -> apply the exact edit -> verify requested output; no new narrative required |
| Interactive presentation | Topic progression -> reveals or branches -> presenter flow; distinguish a live deck from a movie |

For each proposed beat, identify its purpose and likely visual/audio source. Tie the plan to actual assets. A still photograph is not proof that footage exists, and a reference example is not a promised product capability.

When duration is known, allocate a plausible time budget whose parts sum to that duration. Label it **proposed timing**; adjust it after measuring real narration and footage. With unknown duration, offer an order or explicitly tentative range instead of fabricating exact timings. Rough workload or cost estimates must state their assumptions; do not quote unverified provider prices.

## Keep the user report brief

Use 4-6 short, headed bullets in the user's language. Each should be one short sentence. Example for a sufficiently specified planning-only tutorial:

- **Goal/output:** A 45-second beginner tutorial script explaining order placement.
- **Structure:** Outcome 0-5s -> three steps 5-35s -> recap 35-45s; proposed timing.
- **Inputs:** Three supplied product images; actual site steps still need confirmation.
- **Route:** Script -> storyboard -> later media and editing, using only the selected planning skills now.
- **Requirements:** No renderer or paid generation for this planning stage.
- **Next:** Confirm the missing site steps, then finish the script and shot list.

The example is not a fixed video prescription. A tiny local edit may need only 3 useful bullets. If the objective remains unclear, ask the decisive questions first; any route offered is provisional. Do not require approval of a routine plan when the user has already authorized execution. Ask again only for a material unresolved choice.

After execution, report what actually happened and what remains blocked. Update the brief and route when an answer, inspected file or failed check changes a planning assumption. Hand the confirmed brief, selected assets, acceptance criteria and unresolved questions to the next child skill.
