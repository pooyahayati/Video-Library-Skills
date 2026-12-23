# Getting Started

Video Tools & Skills Library chooses suitable skills for each stage and explains installation and version requirements. Specialist children perform the actual media work. The current catalog contains 55 entries; inclusion does not establish installation or successful execution.

## Install the mother skill

Verify the release archive against its SHA-256 file. Extract the complete `video-library-skills` directory into the agent's configured skills root. The usual Codex user location is:

```text
~/.codex/skills/video-library-skills/
```

`SKILL.md` must be directly inside that directory. Keep its scripts, references, metadata, catalogs and license together. If the host does not refresh discovery immediately, reload its skill list or start a new conversation. Do not install individual integration guides as child skills; obtain a child's complete package from its reviewed publisher source when needed.

For upgrades, inspect existing local changes before replacement and preserve a full backup outside active discovery roots. Version 0.1.0 used the name `video-skill-library`; version 0.2.0 uses `video-library-skills`. After verifying the replacement, archive the older installation so that both entrypoints are not active accidentally. The child source revisions have not changed with this rename.

## Recommended tools for local video

Tell the agent what you want to make, where your project is and whether it must stay offline. For advice alone, you can copy this request.

> Use $video-library-skills to check my setup for ____. Tell me what you found, why each missing tool matters, where to get it and how to verify it. Do not install anything yet.

For scripts and prompts, you can start without these programs. For a local movie, start with the three media helpers below and add the tools that fit the shot. Use the linked official instructions for your operating system. Ask the agent to run the checks if you are unfamiliar with a terminal.

| Tool | When and how to install it | Check and use it |
| --- | --- | --- |
| [Python](https://www.python.org/downloads/) | Choose Python 3.10+ for the library scripts. Try an existing launcher first. | Check `python --version`, `python3 --version` or `py -3 --version` on Windows. Use the working launcher for `scripts/local_video.py`. |
| [FFmpeg](https://ffmpeg.org/download.html) | For local editing and delivery, choose a native build for your operating system with FFmpeg and FFprobe. | Run `ffmpeg -version`. Test a short export with H.264 and, when sound is needed, AAC. |
| [FFprobe](https://ffmpeg.org/ffprobe.html) | Find `ffprobe` next to FFmpeg in the same distribution. If absent, get a [build with both tools](https://ffmpeg.org/download.html). | Run `ffprobe -version`, then `ffprobe -hide_banner "sample.mp4"` on your export. Check dimensions, duration and audio. |
| [Node.js](https://nodejs.org/en/download) | Use the version required by the existing web project. For a new one, choose a compatible LTS release before setting up the animation engine. | Run `node --version` and check the project's package manager, such as `npm --version`. |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | For HTML animation, use the project's pinned CLI or compatible plugin. For a new film, follow the upstream quick start in a fresh project folder. | Check the installed CLI with `hyperframes --version` when on PATH. Render a short HTML scene using a compatible browser. |
| [Remotion](https://www.remotion.dev/docs/) | For React video templates, restore the project's locked dependencies or follow the new project guide. Match the Remotion packages and check the [license](https://www.remotion.dev/license). | In that project, use the installed CLI's [versions command](https://www.remotion.dev/docs/cli/versions), then render a short composition. |
| [Blender](https://www.blender.org/download/) | For 3D camera moves, materials, lighting and physics, choose the installer for your operating system. | Run `blender --version` or use the installed executable's full path. Try one frame and a short simulation before the full sequence. |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp#installation) | Use a verified build only if an authorized online reference must be downloaded. Skip this tool for a supplied file or directly viewable reference. | Run `yt-dlp --version`. Check [site-specific JavaScript requirements](https://github.com/yt-dlp/yt-dlp/wiki/EJS) before a permitted download. |

**Choose by task.** Editing existing clips needs no animation engine. For web motion choose HyperFrames or Remotion with Node.js and the appropriate browser. Blender can handle a 3D production independently of both web engines. A reference downloader retrieves media. The director still needs to see and hear it.

**Already installed?** If a command fails, give the agent the application's location or the project folder. A desktop app may be installed outside the terminal search path. A project may have its own tools. Reopen the terminal after changing its search path. The agent should verify the existing installation before proposing a new one.

**After setup**, use the [project checks](local-production.md#choose-a-route). Ask the agent to test the hardest movement or edit and show the result. A reported version alone cannot establish that the project renders.

## When you want a preview

Send the approved framing and the action that worries you. For example, “Show the jump and landing with simple figures first. Keep my character images for the finished look.” Check timing and contact. If the movement works, authorize one trial in the intended style. Approve the remaining shots only when that test succeeds. An existing screen recording or product shot usually skips this rehearsal. The [shot guide](shot-planning.md) covers resource checks and handoff.

## Example requests

```text
Use $video-library-skills to plan and create a 60-second Persian product video.
I have product images and a short brief. Choose the required skills, inspect
prerequisites and installed versions, and continue from the next ready stage.
Recommend installation only when necessary for this project.
```

```text
Use $video-library-skills to trim and reduce the size of my existing clip.
Keep all processing local and preserve the source file.
```

```text
Use $video-library-skills to review this new skill. If it adds useful capability
and its source and dependencies are acceptable, prepare its complete English
guide and admit it with evidence. State any tests that were not performed.
```

```text
Use $video-library-skills to record the exact skills used by this project in
a new resource lock, then check for file changes before the next stage.
```

Include known input paths, expected output, language, duration, aspect ratio and cost constraints. The agent should reuse information already available in the project.

## Run the library CLI

From the installed mother skill directory, using Python 3.10+:

```powershell
python scripts/library.py validate
python scripts/library.py list
python scripts/library.py route --workflow preproduction
python scripts/library.py route --workflow local-edit --offline
python scripts/library.py show ffmpeg-skill
python scripts/library.py doctor --profile ffmpeg
python scripts/library.py audit
python scripts/library.py updates --skill ffmpeg-skill
```

No third-party Python packages are required. Commands produce structured output; the agent should explain the relevant result in plain language. See [Routing](routing.md) and the [child guides](catalog.md).

## Understand evidence

- `source-reviewed`: the exact source entrypoint was inspected; this is not an execution guarantee.
- `local-reference`: a local installation was observed, but its current public source path is unresolved.
- `candidate`: review is incomplete.
- `blocked`: the entry should not be recommended for execution until the cause is resolved.
- `runtime_verified`: true only within recorded execution evidence. The FFmpeg entry has a limited Windows local-edit test; the other 49 entries remain unverified.

Read [Versioning](versioning.md) before installing or upgrading a selected child. Do not interpret an unknown version or network failure as proof of freshness.

For a new video, the agent follows [Needs discovery](discovery.md): clarify the goal, ask only missing material questions, propose a structure, and report the route briefly. For tool or output failures, use [Diagnostics](diagnostics.md). The [runtime evaluation](runtime-validation.md) describes the operations actually tested.
