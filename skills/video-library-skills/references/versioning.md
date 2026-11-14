# Versions, Installation and Rollback

Record three distinct things: this library's version, each child's exact source revision, and the project's actual runtime versions. A review date or release label alone does not prove that installed files match upstream.

## Source identity and installation

For resolved public sources, `catalog.json` records repository, entrypoint path, full commit, entrypoint hash, review date and an observed license signal. Local observations separately record complete resource-tree hashes without publishing personal installation paths.

`install-plan` returns a plan only. Before using an installer, inspect the entrypoint, scripts, required references and license at that revision. Preserve root-level and sibling resources. The initial catalog is not a complete execution-code review of every publisher.

When the host provides `skill-installer`, pass the reviewed repository, directory and full commit as `--ref`. This is a template; obtain real values from the installation plan and confirm the installer's current interface:

```text
python <installer>/scripts/install-skill-from-github.py --repo <owner/repo> --path <verified-directory> --ref <full-commit> --name <skill-name>
```

Root skills need the complete package and an explicit destination name. If the installer cannot preserve that package layout, stage the exact repository revision separately and copy the complete reviewed skill tree. Copying only `SKILL.md` is insufficient.

For `ffmpeg-skill`, the plugin subfolder references scripts at the repository root; the subfolder alone is incomplete. The reviewed Remotion entrypoint similarly needs its companion guides. An unknown license must not be treated as an open redistribution license. Engine, service and output-asset licenses remain separate from guide licensing.

## Duplicate installations and local changes

```powershell
python scripts/library.py audit
python scripts/library.py audit --skills-dir "C:\path\to\skills"
```

`conflict` indicates multiple copies with the same frontmatter name. Resolve the authoritative copy from the project, host configuration or user choice. Folder names do not establish which copy is newer. `unrecognized-or-changed` can mean a local edit or a legitimate version absent from the baseline; inspect the difference before relying on it.

## Lock a project

```powershell
python scripts/library.py lock --skill ffmpeg-skill --skills-dir "C:\path\to\skills" --out "C:\project\video-skills.lock.json"
python scripts/library.py verify-lock "C:\project\video-skills.lock.json"
```

The lock hashes the selected skill's resources. Git metadata, caches and installed `node_modules` are excluded from the portable skill fingerprint. Local locks contain installation paths; review them before sharing. Engine dependencies still require the project's native lockfiles. `verify-lock` detects resource drift; it does not prove engine compatibility or successful rendering.

## Check upstream changes

```powershell
python scripts/library.py updates --skill hyperframes
```

The CLI compares each public repository's default-branch head with the recorded revision. A repository change requires review but may not affect the selected skill. This policy accommodates repositories where engine releases and skill guides have different lifecycles. If a publisher offers independent skill releases, select an appropriate stable release during review and record its full commit.

Network failures and rate limits produce `unknown`, not a freshness claim. Updates never modify installations automatically or upgrade a locked project in place.

To upgrade, review the source and resource diff, preserve the current complete installation and local changes, stage the new version, and execute a relevant authorized smoke test. After acceptance, create a new project lock. To roll back, restore the complete old package and corresponding lock and recheck drift. The library CLI does not delete or overwrite installed children.

## Library releases and the 0.2.0 rename

Git history and release tags version the mother skill. Keep the version in `SKILL.md`, `catalog.json`, README and release notes synchronized. Document incompatible format or identity changes; use a minor version for a new pre-1.0 identity, a compatible feature release when appropriate, and a patch version for isolated corrections.

Version 0.2.0 changes the display name to **Video Library Skills** and the installation/invocation ID from `video-skill-library` to `video-library-skills`. Back up the previous mother skill outside active discovery roots, install and validate the new complete package, then archive the old discovery entry. Reconcile any local edits before replacement. Existing child hashes and revisions are unchanged; existing schema-1 resource locks remain readable.

The catalog retains schema-1 field names, including legacy `*_fa` keys. Their display values are now English, indicated by `content_language: en`; Persian keywords remain search aliases. This preserves CLI and candidate field compatibility. Recreate an intake review after changing candidate or guide bytes; a language update cannot reuse acceptance for different bytes.
