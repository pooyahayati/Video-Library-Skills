# Getting Started

Video Tools & Skills Library chooses suitable skills for each stage and explains installation and version requirements. Specialist children perform the actual media work. The initial catalog contains 50 entries; inclusion does not establish installation or successful execution.

## Install the mother skill

Verify the release archive against its SHA-256 file. Extract the complete `video-library-skills` directory into the agent's configured skills root. The usual Codex user location is:

```text
~/.codex/skills/video-library-skills/
```

`SKILL.md` must be directly inside that directory. Keep its scripts, references, metadata, catalogs and license together. If the host does not refresh discovery immediately, reload its skill list or start a new conversation. Do not install individual integration guides as child skills; obtain a child's complete package from its reviewed publisher source when needed.

For upgrades, inspect existing local changes before replacement and preserve a full backup outside active discovery roots. Version 0.1.0 used the name `video-skill-library`; version 0.2.0 uses `video-library-skills`. After verifying the replacement, archive the older installation so that both entrypoints are not active accidentally. The child source revisions have not changed with this rename.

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
