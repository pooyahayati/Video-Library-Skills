# Usage Costs and Free Production Routes

Cost review date: 2026-11-14. Read each selected entry's `cost_evidence`, current official terms and actual account/tool access before execution. Prices, quotas and license eligibility can change; this library records dated evidence and does not hardcode a dollar estimate.

## Labels

| Label | Meaning |
|---|---|
| Free | The documented local or supplied-input route needs no extra software/provider usage fee. Agent access, hardware, electricity, storage and rented compute are separate. |
| Paid | The described execution route requires paid usage or licensing. A trial balance does not make it a durable free route. |
| Mixed | Free and paid branches, limited quotas, optional services or conditional licensing determine the cost. This does not promise that the skill's API is free. |

Guide licensing, engine licensing, model/voice terms, media rights and usage charges are different facts. A public repository can call a paid service. A free website plan does not establish API entitlement or commercial output rights. Local-only and free also differ: cloud quotas can be free, and rented compute costs money.

## Give the user a real choice

After needs discovery, compare the relevant options for each cost-bearing stage. Usually one paid route and one feasible free route are enough. State the actual output, setup/hardware, capability differences and remaining checks in one short sentence per option. Include the chosen cost path in the short production-route report.

Reuse an existing free-only or paid-service preference. If no preference is known and it changes spending or the result, ask a concise choice question before paid work. Do not ask users to choose packages. Do not replace an explicitly selected engine, omit an essential feature, or label a slideshow as generated cinematic footage merely to claim a free path.

For free-only requests, select supplied assets or a documented local route. If hardware, model availability or licensing makes it infeasible, explain the concrete blocker. The user may choose a smaller model, manual recording, a narrower result or the paid route; silence does not select payment. No alternative is automatically installed or executed.

- Generated shots: compare hosted generation with local Wan; check the actual checkpoint/GPU. Supplied footage is another creative choice.
- Narration: compare hosted speech with a suitable Piper voice or the user's recording. Inspect exact voice rights and listen to the requested language.
- Captions: local Whisper supplies reviewed text/timestamps for the existing project's caption implementation. Basic Whisper does not supply speaker diarization or prove Persian shaping.
- Avatar: a local talking portrait is narrower than a full studio presenter; inspect a sample before promising equivalence.
- Music/effects: ACE-Step provides generated music; recording/synthesis in Audacity is a manual sound-effects alternative.
- Existing Remotion: check free-license eligibility first. A different engine requires a separate user-visible choice.

## CLI inspection

Run from the mother skill directory:

```powershell
python scripts/library.py route --workflow generative-film --budget free
python scripts/library.py route --stage voice --budget free --offline
python scripts/library.py alternatives --skill heygen-avatar
python scripts/library.py alternatives --skill text-to-speech --skill speech-to-text
```

`route` exposes `usage_cost`, a cost note and free-route IDs. Top-level `free_alternatives` includes the matching recipes, source pins and tradeoffs. `--budget free` keeps Paid/Mixed candidates visible but excluded; Mixed needs a verified free branch. `--offline` is an independent constraint. These results are advisory choices, not installed-capability certificates or automatic plan rewrites.

The media alternatives run locally after setup; the public-source research recipe uses an existing browser and needs internet for new web evidence. No additional paid search API is required by that recipe. Downloads may need network access and account/terms acceptance. Check hardware, selected model hashes and real output before promising readiness; `doctor` cannot establish these from a version banner.

## Official cost evidence

- [Google API pricing](https://aistudio.google.com/docs/pricing): the API CLI is Mixed because model/operation access differs; the reviewed Omni video route is Paid. New classifications checked on 2026-11-27.
- [Firecrawl pricing](https://www.firecrawl.dev/pricing): limited free usage and paid plans coexist; provider contracts may add requirements. New classification checked on 2026-11-27. Public browser research is a separate free recipe, not unlimited free API access.

- [fal pricing](https://fal.ai/pricing): metered generation; planning text is separate.
- [HeyGen API pricing](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained): paid API use is separate from website plans.
- [ElevenLabs product plans](https://elevenlabs.io/pricing), [API pricing](https://elevenlabs.io/pricing/api) and [output-use conditions](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform): distinguish limited free products, metered endpoints and commercial rights. Mixed does not guarantee a free API allowance; the selected dubbing API/Studio route is Paid.
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing): metered speech/transcription. Host image access is account-dependent and Mixed; open-source Whisper is a separate local tool.
- [Remotion pricing](https://www.remotion.dev/pricing) and [license eligibility](https://www.remotion.dev/docs/license/faq): conditional free use and company licensing. Check the organization/use, not just the number of developers.
- [HyperFrames source](https://github.com/heygen-com/hyperframes): local framework versus optional hosted models/plans. [Shotcut](https://shotcut.org/) supplies a free local editor.
- [Figma plans](https://www.figma.com/pricing/), [Apify plans](https://apify.com/pricing) and [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing): check the exact file, actor, model and access branch.

Free-route guides contain reviewed repository revisions and model references. These are original integration recipes around existing software, not newly discovered upstream `SKILL.md` packages. None of the new runtime integrations was executed in this cost review; earlier scoped FFmpeg evidence remains separate.

## Maintenance and compatibility

Catalog schema 1 now has `cost_policy_version: 1`. Each current entry has `usage_cost`, `cost_evidence` and `free_alternatives`. Every Paid/Mixed entry needs a documented free route covering its stage. Validation rejects incomplete metadata and unknown references; reviewers still assess actual capability and tradeoffs.

Legacy schema-1 catalogs without this policy remain readable, but their unreviewed costs cannot pass free-budget selection automatically. Existing lock format is unchanged. New intake into this catalog requires cost evidence and alternatives before acceptance.

Source pins, guide instructions and model/package locks are separate. `updates` checks child skill repositories, not every alternative runtime/model. Inspect an alternative's upstream diff and model revision during setup or an explicit update. Preserve the previous working environment and project-selected versions.
