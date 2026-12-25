# Video Tools & Skills Library

An AI video skill library that selects and coordinates existing skills from script and storyboard through media generation, editing, captions and final delivery. It recommends the skills and prerequisites appropriate to the request, tracks exact versions, and reviews new submissions before adding them.

**Version:** 0.7.0 · **Skill ID:** `video-library-skills` · **License:** MIT

The library includes **55 child-skill guides**, **17 suggested workflows** and **20 conditional runtime profiles**. Each guide covers users and AI agents: purpose, inputs, outputs, requirements, example prompts, workflow, handoffs, quality checks, troubleshooting and source evidence. The child skills themselves are installed separately when needed.

The [November 27 submission review](skills/video-library-skills/references/reviews/2026-11-27-submissions.md) covers all 14 submitted identities: five admitted skills and nine existing entries, with findings, costs, free choices and source-version decisions. The additions are source-reviewed, not runtime-tested.

## Recommended tools for local video

[Choose, install and check the eight tools](skills/video-library-skills/references/getting-started.md#recommended-tools-for-local-video) for your project. Python runs the local helpers. FFmpeg and FFprobe handle editing and inspection. Add Node.js with HyperFrames or Remotion for web animation, Blender for 3D and physics, or yt-dlp for a permitted download when needed. A writing or prompt request can start immediately.

> Use $video-library-skills. I want to make ____. Check my project first. Which tools can I reuse, which should I install and what will each do? Ask before downloading anything.

## Usage costs and free choices

The skill table labels each route **Free**, **Paid** or **Mixed**. Free means no extra software/provider usage fee for the documented local or supplied-input route; agent access, hardware, electricity and rented compute are separate. Paid means the described execution route requires paid usage or licensing. Mixed means the provider, quota, optional services or license eligibility determines the cost. Downloading a public skill is not proof that its service is free.

Every Paid or Mixed entry links to at least one documented free alternative in its guide. Before paid work, the agent compares the relevant paid and free routes, explains setup/quality differences, and reuses the user's existing budget choice. It does not silently switch engines or reduce the requested capability. See [Cost policy and sources](skills/video-library-skills/references/costs.md).

The following **13 free routes** use existing child skills, real upstream runtimes or a documented public-source research recipe. They are distinct from the 55 child skills; runtime repositories and composed recipes are not presented as installable agent skills. Their guides include inputs, setup/version checks, workflow, acceptance and limitations. These added integrations are source-reviewed, not runtime-tested.

<!-- free-routes:start -->

| Free route and guide | Covers | Requirements and tradeoffs |
|---|---|---|
| [Local script and storyboard planning](skills/video-library-skills/references/alternatives/local-planning.md) | Create a script, shot list and storyboard descriptions from supplied facts and references without purchasing generated media. | No extra media-service fee; does not generate finished pictures, speech or video. |
| [ComfyUI local image generation](skills/video-library-skills/references/alternatives/local-images.md) | Generate still images locally with ComfyUI and a downloadable model such as FLUX.1-schnell. | Setup and memory demands vary by model; reference identity, image editing and text quality are not equivalent across models. |
| [Wan local generated shots](skills/video-library-skills/references/alternatives/local-video.md) | Generate actual video shots locally with the reviewed Wan2.1 family, then assemble them with the editing route. | Local compute can be slow; image conditioning, identity continuity and camera control depend on the chosen checkpoint. This is not an API-compatible replacement. |
| [Piper or recorded narration](skills/video-library-skills/references/alternatives/local-speech.md) | Create local narration with Piper and a suitable voice, or record the user's own voice when a suitable model is unavailable. | Voice expressiveness and language quality vary. This route does not promise voice cloning; recording requires human effort. |
| [Whisper local transcription](skills/video-library-skills/references/alternatives/local-transcription.md) | Transcribe local audio and prepare timed subtitle text with the open-source Whisper repository. | Transcripts and timings need correction; speaker diarization is not supplied by the basic Whisper route. |
| [SadTalker local talking portrait](skills/video-library-skills/references/alternatives/local-avatar.md) | Animate an authorized portrait using a supplied narration track with SadTalker. | An older talking-portrait pipeline, not a full-body studio avatar or multilingual translation service. Visual quality and modern-platform setup are unverified here. |
| [ACE-Step local music](skills/video-library-skills/references/alternatives/local-music.md) | Generate music locally with ACE-Step 1.5 and an appropriate downloaded model. | Model setup and generation time vary; local output is not guaranteed to match a hosted music service's style or vocals. |
| [Audacity recording, effects and mixing](skills/video-library-skills/references/alternatives/local-audio.md) | Record narration or original sound effects, synthesize basic tones/noise, and edit/mix local audio in Audacity. | Manual recording and sound design replace prompt-based effects generation; this is not equivalent to a text-to-sound API. |
| [Ultimate Vocal Remover local separation](skills/video-library-skills/references/alternatives/local-separation.md) | Separate vocals and accompaniment locally using Ultimate Vocal Remover and a suitable separation model. | Music-source separation differs from speech denoising; test the real noise/music condition and expect artifacts. |
| [Local transcription, translation and new narration](skills/video-library-skills/references/alternatives/local-dubbing.md) | Combine local transcription, reviewed translation, recorded/Piper narration and local editing to make a dubbed version. | More manual work; does not promise cloned voices, automatic lip synchronization or identical speaker identity. |
| [FFmpeg and Shotcut local editing](skills/video-library-skills/references/alternatives/local-editing.md) | Trim, combine, encode, mix and add ordinary captions locally, with an editable Shotcut timeline when needed. | Ordinary captions and editing do not reproduce every depth-aware/VFX caption treatment or proprietary-editor interchange format. |
| [HyperFrames local motion and supplied assets](skills/video-library-skills/references/alternatives/local-motion.md) | Render HTML motion, presentations and explainers locally using supplied assets or separately selected free media routes. | Local rendering has no per-render fee; optional hosted media/cloud compute are separate. This does not silently migrate an existing Remotion project or replace private Figma access. |
| [Public browser and supplied-source research](skills/video-library-skills/references/alternatives/public-source-research.md) | Research video claims and references with public browser search, primary pages and supplied documents without a paid search API. | Manual research does not reproduce structured provider datasets, bulk scraping or automatic multimodal file analysis. |

<!-- free-routes:end -->

From the installed mother skill directory, inspect a free-only plan or one skill's alternatives:

```powershell
python scripts/library.py route --workflow generative-film --budget free
python scripts/library.py alternatives --skill heygen-avatar
```

The output explains choices and requirements; it does not install a model or submit a generation job.

## Install

Download the installable ZIP and its SHA-256 file from [Releases](https://github.com/pooyahayati/Video-Library-Skills/releases). Verify the archive checksum and extract the complete `video-library-skills` folder into your agent's skills directory. For a normal Codex user installation:

```text
~/.codex/skills/video-library-skills/SKILL.md
```

Keep the companion `scripts`, `references`, `agents`, JSON files and license together. Use the configured skills root if your environment differs. From a source checkout, the installable folder is [skills/video-library-skills](skills/video-library-skills).

**Upgrading from 0.1.0:** the old skill ID was `video-skill-library`. Review local changes and retain a backup outside active skill-discovery directories, then replace that installation with the new complete package. Use `$video-library-skills` in new prompts. Existing child-skill source pins are unchanged. See [Getting started](skills/video-library-skills/references/getting-started.md).

## Usage prompt

The skill starts by identifying the viewer, goal, message, available inputs and requested deliverable. It reuses known facts, asks only useful missing questions, proposes the video structure, checks requirements, and reports the route in a few short headed bullets. It does not require users to choose a technical stack or fill out a long form. See [Needs discovery](skills/video-library-skills/references/discovery.md).

Copy this prompt and replace the bracketed project details:

```text
Use $video-library-skills to help me create or edit this video:

Goal and audience: [what the video should achieve and who will watch it]
Available inputs: [script, footage, audio, references, or local file paths]
Target output: [duration, aspect ratio, resolution, language, and file format]
Existing project or preferred engine: [if any]
Constraints: [budget, local-only processing, deadline, or other requirements]
Cost preference: [free local route, paid convenience, or compare both]

First clarify my goal and needs. Ask only missing questions that change the
result, and propose a video structure grounded in my inputs. Give a very short
headed-bullet report: goal/output, proposed structure, inputs/gaps, selected
route, requirements/blockers, and next step. Label assumptions and tentative
timing. Choose the smallest suitable workflow. Check actual installations,
version conflicts and required runtimes. Recommend installation only for missing
skills or dependencies needed by this task. Preserve my chosen engine and files.
For paid or mixed-cost steps, show a relevant free alternative and its hardware,
quality and license conditions. Reuse my budget choice; do not submit a paid job
or silently reduce the requested capability to make the plan appear free.
Continue from the next ready stage within my instructions and report the actual
output, checks performed, versions used and any remaining limitations.
```

### Local editing

```text
Use $video-library-skills to trim and compress my existing video locally.
Input: [local file path]
Keep: [time ranges]
Output: [format, resolution and size or quality target]
Inspect the source, choose the necessary editing skill and prerequisites,
preserve the original file, and verify the exported file's picture and sound.
```

### Check versions and lock a project

```text
Use $video-library-skills to audit the skills used by this project: [project path].
Identify duplicate installations and local changes, check upstream revisions,
and explain any uncertainty. Record the selected installed resources in a new
project lock. Review proposed upgrades before changing the existing toolchain.
```

### Review a new skill

```text
Use $video-library-skills to review this proposed child skill: [URL or local path].
Compare it with the current catalog. Inspect its exact source, companion files,
license, instructions, dependencies and costs without executing candidate code
during intake. If it adds useful capability and the review supports admission,
write its complete English user and agent guide and add it to the library.
Record actual evidence and any execution limitations; do not mark it runtime
verified without a real test.
```

## Child skills

All 55 entries are listed below. Click a name for its complete guide. `source-reviewed` means the exact upstream entrypoint was inspected. `local-reference` means a local copy was observed but its current public source path remains unresolved. Neither status proves successful media generation.

<!-- catalog:start -->

| Skill and guide | Stage | Purpose | Usage cost | Source status |
|---|---|---|---|---|
| [persian-writing](skills/video-library-skills/references/skills/persian-writing.md) | Idea and script | Write and edit Persian narration and on-screen text. | Free | `source-reviewed` |
| [hyperframes-creative](skills/video-library-skills/references/skills/hyperframes-creative.md) | Idea and script | Define narrative, pacing, visual style and composition. | Free | `local-reference` |
| [reels-scripting](skills/video-library-skills/references/skills/reels-scripting.md) | Idea and script | Analyze a reference Reel and write a script in the user's voice. | Mixed | `local-reference` |
| [video-skill](skills/video-library-skills/references/skills/video-skill.md) | Idea and script | Write narration, storyboards and educational design specifications. | Free | `source-reviewed` |
| [storyboard-prompt-assistant](skills/video-library-skills/references/skills/storyboard-prompt-assistant.md) | Storyboard | Turn ideas and scripts into shots and generation prompts. | Free | `source-reviewed` |
| [imagegen](skills/video-library-skills/references/skills/imagegen.md) | Image creation | Create images, backgrounds and transparent assets, or edit existing images. | Mixed | `source-reviewed` |
| [character-sheet-skill](skills/video-library-skills/references/skills/character-sheet-skill.md) | Image creation | Build a consistent reference of a real person across views and poses. | Mixed | `local-reference` |
| [character-design](skills/video-library-skills/references/skills/character-design.md) | Image creation | Design characters and manage identity references and outfit changes. | Paid | `source-reviewed` |
| [cinematography](skills/video-library-skills/references/skills/cinematography.md) | Image creation | Specify framing, lighting, lenses, color and camera movement. | Paid | `source-reviewed` |
| [media-use](skills/video-library-skills/references/skills/media-use.md) | Voice and narration | Acquire and manage images, voiceover, music, effects and other assets. | Mixed | `source-reviewed` |
| [text-to-speech](skills/video-library-skills/references/skills/text-to-speech.md) | Voice and narration | Generate narration from text with voice and delivery choices. | Mixed | `source-reviewed` |
| [speech](skills/video-library-skills/references/skills/speech.md) | Voice and narration | Generate single-file or batch narration using available preset voices. | Paid | `source-reviewed` |
| [voice-isolator](skills/video-library-skills/references/skills/voice-isolator.md) | Voice and narration | Reduce background noise and isolate speech. | Mixed | `source-reviewed` |
| [dubbing](skills/video-library-skills/references/skills/dubbing.md) | Voice and narration | Dub audio or video while preserving speaker characteristics. | Paid | `source-reviewed` |
| [genmedia](skills/video-library-skills/references/skills/genmedia.md) | Video generation | Discover models, inspect inputs and pricing, submit jobs and retrieve results. | Paid | `source-reviewed` |
| [storytelling](skills/video-library-skills/references/skills/storytelling.md) | Storyboard | Plan shot sequences and continuity of characters, setting and story. | Paid | `source-reviewed` |
| [storyboard-to-short-film](skills/video-library-skills/references/skills/storyboard-to-short-film.md) | Video generation | Generate shots, review continuity and assemble picture and sound. | Paid | `source-reviewed` |
| [heygen-avatar](skills/video-library-skills/references/skills/heygen-avatar.md) | Video generation | Create a reusable visual and voice identity for a virtual presenter. | Paid | `source-reviewed` |
| [heygen-video](skills/video-library-skills/references/skills/heygen-video.md) | Video generation | Produce presenter-led tutorials, product introductions and other videos. | Paid | `source-reviewed` |
| [music](skills/video-library-skills/references/skills/music.md) | Music and sound design | Generate instrumental or vocal music with a planned musical structure. | Mixed | `source-reviewed` |
| [sound-effects](skills/video-library-skills/references/skills/sound-effects.md) | Music and sound design | Generate sound effects from text descriptions. | Mixed | `source-reviewed` |
| [hyperframes-audio](skills/video-library-skills/references/skills/hyperframes-audio.md) | Music and sound design | Adjust gain, fades, ducking and layered audio. | Mixed | `local-reference` |
| [hyperframes-animation](skills/video-library-skills/references/skills/hyperframes-animation.md) | Animation | Animate elements, entrances, exits and scene transitions. | Free | `local-reference` |
| [hyperframes-keyframes](skills/video-library-skills/references/skills/hyperframes-keyframes.md) | Animation | Control zooms, camera moves, motion paths and precise timing. | Free | `local-reference` |
| [hyperframes-registry](skills/video-library-skills/references/skills/hyperframes-registry.md) | Animation | Find and use editable titles, transitions, charts and other components. | Free | `source-reviewed` |
| [motion-graphics](skills/video-library-skills/references/skills/motion-graphics.md) | Animation | Create animated titles, logo reveals, charts and other short pieces. | Free | `local-reference` |
| [remotion-best-practices](skills/video-library-skills/references/skills/remotion-best-practices.md) | Animation | Guide code-based video composition, animation, audio and rendering. | Mixed | `source-reviewed` |
| [manim](skills/video-library-skills/references/skills/manim.md) | Animation | Animate formulas, charts and scientific concepts. | Free | `source-reviewed` |
| [general-video](skills/video-library-skills/references/skills/general-video.md) | Editing | Create montages and custom compositions or edit existing video. | Mixed | `local-reference` |
| [embedded-captions](skills/video-library-skills/references/skills/embedded-captions.md) | Captions | Add plain or designed captions to a single-subject talking-head video. | Mixed | `local-reference` |
| [hyperframes-cli](skills/video-library-skills/references/skills/hyperframes-cli.md) | Quality and delivery | Scaffold, inspect, preview, review frames and render projects. | Free | `source-reviewed` |
| [ffmpeg-skill](skills/video-library-skills/references/skills/ffmpeg-skill.md) | Editing | Trim, concatenate, remove silence, reframe, process audio and inspect outputs. | Free | `source-reviewed` |
| [shotcut-mlt](skills/video-library-skills/references/skills/shotcut-mlt.md) | Editing | Edit timelines for continued manual work in Shotcut. | Free | `source-reviewed` |
| [video-editor](skills/video-library-skills/references/skills/video-editor.md) | Editing | Analyze speech and select clips for import into a professional editor. | Mixed | `source-reviewed` |
| [faceless-explainer](skills/video-library-skills/references/skills/faceless-explainer.md) | Complete workflow | Turn a topic or text into an explainer with designed visuals. | Mixed | `local-reference` |
| [product-launch-video](skills/video-library-skills/references/skills/product-launch-video.md) | Complete workflow | Introduce a website, application, company or product. | Mixed | `local-reference` |
| [talking-head-recut](skills/video-library-skills/references/skills/talking-head-recut.md) | Complete workflow | Add information cards, quotes and graphics synchronized with speech. | Mixed | `local-reference` |
| [music-to-video](skills/video-library-skills/references/skills/music-to-video.md) | Complete workflow | Build a clip around the beat and structure of a music track. | Mixed | `local-reference` |
| [pr-to-video](skills/video-library-skills/references/skills/pr-to-video.md) | Complete workflow | Turn the actual changes in a pull request into a visual explanation. | Mixed | `local-reference` |
| [remotion-to-hyperframes](skills/video-library-skills/references/skills/remotion-to-hyperframes.md) | Complete workflow | Migrate an existing project to HyperFrames on an explicit migration request. | Mixed | `source-reviewed` |
| [vox-explainer](skills/video-library-skills/references/skills/vox-explainer.md) | Specialized styles | Create a collage-style explainer from a topic or source. | Mixed | `source-reviewed` |
| [camera-3d-captions](skills/video-library-skills/references/skills/camera-3d-captions.md) | Specialized styles | Place caption groups at different depths around a speaker. | Mixed | `source-reviewed` |
| [p5-paint-animation](skills/video-library-skills/references/skills/p5-paint-animation.md) | Specialized styles | Turn text, images or short clips into drawing and writing motion. | Free | `source-reviewed` |
| [hyperframes](skills/video-library-skills/references/skills/hyperframes.md) | Workflow coordination | Identify the request and select a composition, editing or rendering route. | Free | `source-reviewed` |
| [hyperframes-core](skills/video-library-skills/references/skills/hyperframes-core.md) | Workflow coordination | Define composition structure, timing, layers and media playback. | Free | `local-reference` |
| [hyperframes-studio](skills/video-library-skills/references/skills/hyperframes-studio.md) | Workflow coordination | Interpret feedback and revise a project in Studio. | Mixed | `local-reference` |
| [slideshow](skills/video-library-skills/references/skills/slideshow.md) | Presentation | Create slides, progressive reveals and presenter notes. | Free | `source-reviewed` |
| [figma](skills/video-library-skills/references/skills/figma.md) | Image creation | Import design assets and specifications to reconstruct motion. | Mixed | `source-reviewed` |
| [speech-to-text](skills/video-library-skills/references/skills/speech-to-text.md) | Captions | Convert audio into timestamped text. | Mixed | `source-reviewed` |
| [transcribe](skills/video-library-skills/references/skills/transcribe.md) | Captions | Extract speech text with optional speaker diarization. | Paid | `source-reviewed` |
| [video-scriptwriter](skills/video-library-skills/references/skills/video-scriptwriter.md) | Script and narration planning | Develop natural spoken narration through conversation, factual review and a scene handoff. | Free | `source-reviewed` |
| [video-production](skills/video-library-skills/references/skills/video-production.md) | Editorial workflow and delivery | Coordinate recorded, animated or hybrid edits, compare versions in a portable review player, and verify requested delivery packages. | Mixed | `source-reviewed` |
| [gemini-api-cli](skills/video-library-skills/references/skills/gemini-api-cli.md) | Research and project discovery | Analyze authorized project files and references through the official Gemini API shell client; use other media commands only when the brief needs them. | Mixed | `source-reviewed` |
| [firecrawl-search](skills/video-library-skills/references/skills/firecrawl-search.md) | Research and project discovery | Find and inspect web evidence and reference URLs for video planning, with optional structured-source discovery. | Mixed | `source-reviewed` |
| [gemini-omni-flash-api](skills/video-library-skills/references/skills/gemini-omni-flash-api.md) | Video generation and shot revision | Generate or revise short shots from text, reference images, first/last frames or supported source videos using Gemini Omni. | Paid | `source-reviewed` |

<!-- catalog:end -->

## Make or study a movie locally

First [plan each shot and its resources](skills/video-library-skills/references/shot-planning.md) before choosing a renderer. A simple preview, a style trial and an approved take have different uses. For direct assembly, use the v2 cut exported by Video Directing 0.10.0 beside the approved plan. Keep the linked files with the plan. Review the selected takes and export a fresh cut to enable checks for changed board panels and references. When you need silence in one shot, the library checks that interval in both the mix and the decoded movie.

For a finished movie, start in [Video Directing 0.10.0](https://github.com/pooyahayati/Video-Directing-Skill/releases/tag/v0.10.0) or ask the library to check a project. The [local production guide](skills/video-library-skills/references/local-production.md) shows how to check a selected runtime, request only missing tools, inspect an authorized reference and finish a reviewed cut. The [tool comparison](skills/video-library-skills/references/movie-tools.md) separates renderers, motion guides and optional downloads. The helpers use native media tools. Third-party packages remain separate.

## Requirements and tools

The library CLI uses **Python 3.10+ and its standard library**. It has no third-party Python package requirement. Rendering engines and provider accounts are conditional:

| Task | Relevant requirements |
|---|---|
| Script and storyboard | A compatible text agent |
| Local media editing | Native FFmpeg and ffprobe; required codecs and filters |
| HyperFrames composition | The selected release's CLI, Node.js, renderer and project dependencies |
| Remotion video | Compatible Node.js, matching Remotion packages, React peers and render dependencies |
| Scientific animation | Manim and its system libraries; LaTeX when needed for formulas |
| Editable timeline | Shotcut and compatible MLT |
| Cloud media generation | An available provider tool, account, credentials and appropriate budget |
| A web application | Next.js only when that application architecture is actually requested |

FFmpeg is a native media tool; installing a similarly named Python package does not provide its executable. Next.js is not required to use this library or produce a video. See [Dependencies](skills/video-library-skills/references/dependencies.md) for profile-specific checks.

Run these commands from the repository root:

```powershell
python skills/video-library-skills/scripts/library.py validate
python skills/video-library-skills/scripts/library.py list
python skills/video-library-skills/scripts/library.py route --workflow local-edit --offline
python skills/video-library-skills/scripts/library.py audit
python skills/video-library-skills/scripts/library.py doctor --profile ffmpeg
python skills/video-library-skills/scripts/library.py install-plan ffmpeg-skill
```

The CLI's routing is advisory substring matching. The agent must interpret intent, negation, inputs and engine preferences. An installation plan does not execute installation. A remote repository change signals review, not automatic upgrading.

## Guides

- [Skill instructions](skills/video-library-skills/SKILL.md)
- [Getting started](skills/video-library-skills/references/getting-started.md)
- [Needs discovery, questions and concise route reports](skills/video-library-skills/references/discovery.md)
- [Runtime diagnostics and recovery](skills/video-library-skills/references/diagnostics.md)
- [Practical runtime evaluation](skills/video-library-skills/references/runtime-validation.md)
- [Workflow routing and handoffs](skills/video-library-skills/references/routing.md)
- [Child-skill catalog](skills/video-library-skills/references/catalog.md)
- [Requirements and prerequisites](skills/video-library-skills/references/dependencies.md)
- [Installation, versions, project locks and rollback](skills/video-library-skills/references/versioning.md)
- [Reviewing and adding new skills](skills/video-library-skills/references/intake.md)
- [Output quality and acceptance](skills/video-library-skills/references/quality.md)
- [Validation evidence and limits](VALIDATION.md)

## Evidence boundaries

The initial review on 2026-11-14 recorded **34 exact public entrypoints** and **16 local references with unresolved public paths**. Version 0.3.0 additionally exercised the pinned FFmpeg child's local editing route on Windows: a 6-second synthetic clip became a 3-second vertical output, and wrong-aspect, corrupt-input and source-overwrite cases were rejected. The FFmpeg entry's `runtime_verified: true` is limited to that recorded scope; the other 49 entries remain false. See the [runtime evaluation](skills/video-library-skills/references/runtime-validation.md). No claim of universal engine, voice or provider compatibility is made.

Third-party skill bodies are not bundled. These are original integration guides linked to their sources. Source inspection does not verify every upstream script, provider operation or media result. Older split HyperFrames skills and newer consolidated upstream guidance must be kept in compatible families.

`doctor` reports missing, failing, below-minimum or unrecognized constrained executable versions as failures with exit 2. A passed check still does not prove render readiness. `audit` surfaces malformed/unreadable guides and missing explicit roots without discarding readable entries; incomplete inventory prevents resource locking. Pending candidates are excluded from execution routes. The selected child's actual media tools own file validation and decoding.

## Maintenance

```powershell
python -m unittest discover -s tests -v
python scripts/render_guides.py skills/video-library-skills --readme README.md
python scripts/package.py --out dist
```

Edit `catalog.json` before regenerating a child guide. The generator also refreshes this README's table when `--readme` is supplied. Schema 1 retains its legacy `*_fa` field names for compatibility; display strings are English and `content_language` is `en`. Persian search aliases remain in `tags` to support Persian requests. Keep source revisions, source hashes and observed installation evidence separate from translated descriptions.

Candidate admission binds the candidate, guide and staged source tree to the recorded review. It preserves a catalog backup and refuses duplicate identities. Local locks and backups are excluded from Git. Engine package lockfiles still control engine dependency reproducibility.

The MIT license covers this repository's original code and guides. Upstream skill, engine, service and media licenses remain separate; see each entry's recorded source information.

## Author and license

Pooya Hayati · [Website](https://pooyahayati.com/) · [MIT](LICENSE)
