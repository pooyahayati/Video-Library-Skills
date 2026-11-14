# Practical Runtime Evaluation

Evaluation date: 2026-11-14. This report distinguishes reproduced defects, actual executed media work and simulated conversational use. It does not certify every capability in the catalog.

## Reproduced library defects and corrections

| Observed before correction | Corrected behavior | Verification |
|---|---|---|
| `doctor` exited 0 when required executables were missing | Structured issues, `pass: false`, exit 2 | Actual CLI child process with an isolated empty executable search path |
| A present old/failing tool could appear as available without a failed readiness result | Check invocation success and declared minimum versions; unknown constrained versions are unresolved failures | Deterministic old-version, unknown-version, exit-failure and timeout fixtures |
| A pending candidate appeared with `excluded: false` | Candidates remain visible as excluded review items | Routing regression fixture |
| A malformed installed guide aborted the entire audit | Preserve readable installations, surface the damaged identity and mark the scan incomplete | Real temporary skill directories and malformed guide bytes |
| An unavailable explicit root looked like a fully scanned empty installation | Report root issues; missing entries become unknown while the scan is incomplete | Temporary missing-root fixture |
| An absent optional default root prevented locking a valid installation | Skip nonexistent implicit roots; explicit unavailable roots still block | Successful resource lock and no-write refusal regression |
| Null workflow data or a non-object lock raised an unstructured exception | Reject malformed shapes with a structured blocked error | Catalog/profile/lock/review regressions, including actual CLI invocation |
| An unresolved installation plan exited 0 | Preserve the reason and exit 2 | Real library CLI call against a local-reference entry |

The CLI remains an advisory substring search. It does not interpret a request's negation or business intent. The mother skill now makes goal clarification, semantic selection, structure planning and concise reporting explicit before execution.

## FFmpeg local route

The complete child repository was staged outside the product and active skill-discovery roots at revision:

`c74097e06565644f0cbfdc9482d3630df96bb28f`

The staged `SKILL.md` hash matched the catalog. Its relevant script interfaces, shared execution/input guards and package references were inspected before use. No upstream bodies are distributed in this library.

Observed environment: Windows, Python 3.13.14, native FFmpeg and ffprobe 9.0.1. Only local synthetic media was used. No provider account, paid call, upload or persistent child installation was involved.

| Actual operation | Observed result |
|---|---|
| `background.py` generates a silent gradient clip | 6.0 seconds, 640x360, 30 fps, 180 frames, H.264 |
| `probe.py` reads the source, including a filename with spaces and Persian characters | Structured media metadata returned successfully |
| `cut.py --start 1 --end 4 --accurate --dry-run` | Plan returned; no output file created |
| The same cut executes to a new path | Completed successfully |
| `fit.py --width 360 --height 640 --fit pad` | 3.0 seconds, 360x640, 30 fps, 90 frames, H.264; no audio as intended |
| `check.py --platform custom --aspect 9:16 --max-duration 3.1 --no-loudness` | All six reported checks passed |
| Deliberately require `--aspect 1:1` | Exit 1, `VERIFICATION_FAILED`, aspect mismatch identified |
| `probe.py` reads a deliberately corrupt `.mp4` | Exit 1, `INPUT_INVALID`, invalid container identified |
| Try to write the cut over the original input | Exit 1, `output_is_input`; original SHA-256 remained unchanged |
| `look.py` captures three frames at 0.5, 1.5 and 2.5 seconds | All three samples were viewed; the gradient remains centered with black padding above and below |

The successful output's SHA-256 was:

`36bae78485cd85fdebea32e5a3a2e53ac4fa465a33a7d1e507a3e2d36baa27d2`

That hash identifies this observed artifact, not a cross-platform reproducibility promise. Raw commands, JSON output, errors, input/output files and the contact sheet are retained in the local evaluation workspace, outside product source.

The mother library also created a resource lock for the complete staged child; `verify-lock` returned `pass: true` with a matching resource tree. Resource identity and actual media execution were checked separately.

## Conversational evaluation

An independent agent exercised three separate simulated requests: a vague business-video request, a 45-second Persian tutorial requiring planning only, and a local-caption request preserving an existing Remotion project. No real user assets accompanied those scenarios, so any missing project or source file remained a limitation.

The initial evaluation found that useful discovery and structure depended too heavily on the agent's general judgment. The updated skill provides dedicated discovery and diagnostic references: questions only for material unknowns, no invented assets, stage-specific prerequisites, provisional structure/timing, a short route report, and preservation of explicit engine/offline constraints. Simulated responses are behavioral evidence for those scenarios, not a guarantee across all future conversations.

The independent final pass read the updated instructions and executed actual route, audit and doctor commands alongside the simulated responses:

| Request | Observed response |
|---|---|
| Vague business video | Three focused questions about viewer action, business/audience and available material; conditional format choices; no premature engine selection |
| 45-second Persian ordering tutorial, script and plan only | Brief route and six proposed intervals totaling 45 seconds; site-specific steps remain explicit placeholders; no paid generation or renderer setup |
| Local interview captions in an existing Remotion project, no installation or upload | Preserved the engine and edit scope; requested the absent project/media paths; reported the bounded local transcription check without inventing a subtitle or render |

All three scenarios preserved their stated constraints. Literal keyword results still include irrelevant candidates for negated requests; the agent's semantic selection, rather than the CLI search alone, produced the appropriate route. Missing real assets prevented site verification and actual captioning in those simulated scenarios.

The independent evaluator also passed 18 isolated diagnostic cases against the final CLI revision. These combined actual CLI invocations with explicit missing/old/unknown/failing/timed-out tool fixtures and an isolated default-root substitution. Incomplete inventory stayed visible, rejected locks did not write files, and a valid lock succeeded with an absent optional default root. Injected failures are test conditions, not claims that those faults occurred on the real host.

## Remaining limits

- Only the documented FFmpeg operations were executed. The remaining 49 entries are not runtime verified.
- No Persian subtitle rendering, speech generation, transcription accuracy, audio listening test, paid-provider access or full HyperFrames/Remotion/Manim render was performed in this evaluation.
- The silent synthetic fixture establishes file processing, timing, framing and explicit failure detection. It does not establish creative quality, lip synchronization or usability of every real-world video.
- A passed `doctor` result still does not establish engine packages, codecs, fonts, models, account access or successful media execution. Use the selected child's relevant smoke and output checks.
