# Validation Evidence and Limits

## Version 0.4.0

On 2026-11-14, all 37 behavioral tests passed on Windows/Python 3.13. New checks cover free-budget exclusion of hosted and conditional-cost routes, independent offline constraints, scoped alternative lookup, legacy unreviewed costs, rejected missing/wrong-stage free coverage, and refusal of an uncovered paid candidate without catalog changes.

All 50 entries now have dated cost classification: 16 Free, 10 Paid and 24 Mixed. Each Paid/Mixed entry references at least one documented free route covering its stage. The 12 new routes use reviewed repository revisions and explain actual hardware/model/license and capability differences. Official pricing and provider documentation were inspected; no exact dollar-price promise is embedded in the catalog.

These are source/documentation reviews, not new model execution evidence. No new runtime, model weights, paid account, upload or media job was installed or executed. The prior FFmpeg result remains revision-bound to its previously tested operations; it does not certify the new composed routes. Read [Costs and free production routes](skills/video-library-skills/references/costs.md).

## Version 0.3.0

The practical evaluation on 2026-11-14 used Windows, Python 3.13.14 and native FFmpeg/ffprobe 9.0.1. Completed checks:

- All 31 behavioral tests passed. New regressions cover missing, old, unrecognized, failing and timed-out tools; incomplete inventory; malformed catalog/profile/lock/review data; pending candidate exclusion; scoped audits; and failure exit codes. The original admission and protected-state checks remain.
- A valid skill can be locked when an optional default root does not exist. Explicitly supplied unavailable roots still block locking without writing a lock file.
- Official skill-structure validation and all 50 catalog entries passed.
- Independent forward testing completed three simulated conversations and 18 isolated diagnostic cases, including real CLI calls and explicitly injected tool failures. No blocking defect was demonstrated in that scope; absent real inputs remained visible limitations.
- README links cover all 50 child guides, internal documentation links resolve, versions and licenses agree, the requested author footer is exact, and guide/README regeneration preserves identical bytes.
- The pinned FFmpeg child created a six-second synthetic clip, accurately cut it to three seconds and produced a 360x640, 30 fps, 90-frame output. All six applicable child output checks passed, and three sampled frames were viewed.
- Deliberate aspect mismatch, corrupt media and an attempted source overwrite were rejected with specific errors. The original file's hash remained unchanged; the dry-run did not create output.
- The complete staged FFmpeg skill was resource-locked, and `verify-lock` reported a matching tree. This verifies resource identity independently of the media result.

See [Practical runtime evaluation](skills/video-library-skills/references/runtime-validation.md) for exact operations, revision binding, conversational evaluation and untested scope. The new discovery guidance requires material questions, a grounded proposed structure and a short route report; it preserves planning-only, existing-engine and local-only constraints.

## Version 0.2.0

Local checks on 2026-11-14 used Windows and Python 3.13. The renamed English distribution passed:

- Official skill-structure validation and validation of all 50 catalog entries.
- The existing 17 behavioral tests, including rejection without catalog mutation, changed candidate/guide/source resources, embedded dependencies, invalid paths, duplicate installations, network failure and invocation from another directory.
- Comparison against 0.1.0: child identities, source commits and hashes, local observations, profiles, routing sequences and execution-status flags are unchanged. The library CLI code differs only in its user-agent name.
- English-language inspection of documentation and display descriptions; Persian routing aliases remain intentionally available.
- README table coverage: exactly one linked entry for each of the 50 children. Internal documentation links resolve.
- Guide and README regeneration produced identical bytes on a second pass.
- The requested author footer is at the end of `SKILL.md`; root and packaged MIT licenses are identical.
- The 63-file installable ZIP matches the prepared skill tree and its checksum. A separate extraction passed catalog validation and offline local-edit routing.
- Native Trivy 0.76.2 secret scanning of the exact extracted package passed with no findings. No third-party runtime libraries are bundled in this standard-library/text distribution.

The test suite is configured for Linux, macOS and Windows with Python 3.10 and 3.13. Read [GitHub Actions](https://github.com/pooyahayati/Video-Library-Skills/actions) for the result tied to a specific commit or release tag; configuration alone does not establish a passing run.

Release delivery additionally checks the built ZIP, an independently extracted package, the native Trivy release scan and the installed resource tree. Exact artifact checksums are distributed beside each ZIP in [Releases](https://github.com/pooyahayati/Video-Library-Skills/releases). Detailed local execution and scan reports are retained outside product source.

## Initial 0.1.0 evidence

The initial release also received independent behavioral review of local routing, preservation of an existing project and harmless fixture admission. Resource locking and verification were exercised against an installed skill, and a real read-only public upstream revision request completed. An extracted installable package passed validation and routing checks. Native Trivy secret scanning reported no blocking findings for that prepared release.

## Limits

This work does not test media generation through every child skill, paid services, Persian voice-model quality or installation of every video engine. Only `ffmpeg-skill` has revision-bound runtime evidence for the operations documented above; the other 49 entries retain `runtime_verified: false`. The FFmpeg check does not verify Persian subtitles, audio quality or the child's other operations.

The starting catalog contains 34 public entrypoints pinned to exact sources and 16 observed local references with unresolved public paths. Source license signals, installation completeness, engine-generation compatibility and actual media execution each require their own evidence. The English translation preserves the original source-review dates and does not claim a new upstream review.
