# Build and Editing Prerequisites

`runtimes.json` is the machine-readable profile list. Select only profiles needed by the requested route; installing the entire list is unnecessary.

| Work | Main requirement | Conditional requirement |
|---|---|---|
| Library CLI | Python 3.10+ standard library | Git for source history |
| Script and storyboard | A compatible text agent | Research or source review |
| Trimming and conversion | Native FFmpeg and ffprobe | Required codecs, filters or hardware encoders |
| Browser-rendered composition | Selected engine, compatible Node.js and render browser | Fonts, image tools or local models |
| Scientific animation | Manim in an isolated Python environment | LaTeX for formula rendering |
| Editable timeline | Shotcut and compatible MLT | melt for headless rendering |
| Cloud generation | Provider account and supported tool | Credits, credentials and authorization to upload media |
| Video web application | Next.js only when the application architecture calls for it | Render workers and storage justified by workload |

FFmpeg is a standalone executable. A similarly named Python wrapper does not supply the native program or its codecs. Next.js is not a prerequisite for ordinary video creation, local editing or library use.

## Check actual tool versions

`doctor` checks executable presence, version-command success and declared minimum versions. Missing, failing, too-old or unrecognized constrained versions produce actionable issues and exit 2. Its successful result is limited to those checks: `ready_to_render` remains false. Then inspect the actual engine packages, installed build, operating system, models, fonts and provider access. See [Diagnostics](diagnostics.md).

```powershell
python scripts/library.py doctor --profile library
python scripts/library.py doctor --profile ffmpeg
python scripts/library.py doctor --profile hyperframes --profile captions
```

For JavaScript projects, keep the existing package manager and exact project lockfile. Use its native frozen-install method. A host plugin may own a specific CLI; do not replace it with an arbitrary latest version.

For Python projects, use an isolated environment and recorded versions. Formula tools, fonts, speech models and render browsers may require separate downloads. Local execution does not necessarily mean an offline first installation.

Before adding a dependency, inspect the exact package and version, provenance, license, installation scripts, relevant vulnerabilities and actual need. Check changing prices and language support in current provider documentation and the available account. The catalog makes no fixed-price or guaranteed Persian-quality claim.

## Primary references

- [FFmpeg downloads](https://ffmpeg.org/download.html)
- [Next.js installation](https://nextjs.org/docs/app/getting-started/installation)
- [Manim installation](https://docs.manim.community/en/stable/installation.html)
- [Remotion documentation](https://www.remotion.dev/docs)

These references support further checks; always bind compatibility claims to the exact engine release selected for the project.
