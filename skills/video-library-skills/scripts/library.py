#!/usr/bin/env python3
"""Video skill catalog, advisory routing, revision checks and reviewed intake.

Python standard library only. Never installs or executes candidate skill code.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT = Path(__file__).resolve().parents[1]
IDENT = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")
SKIP = {".git", "__pycache__", "node_modules", ".pytest_cache", ".DS_Store"}
REVIEW_FIELDS = ("need", "source", "license", "instructions", "dependencies", "guide", "smoke")


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def read_json(path):
    path = Path(path)
    if path.stat().st_size > 8_000_000:
        raise ValueError("JSON exceeds the 8 MB limit")
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path, value, replace=False):
    path = Path(path)
    if path.is_symlink() or (path.exists() and not replace):
        raise ValueError(f"Output already exists or is a link: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".video-library-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(json_bytes(value))
        if replace:
            os.replace(temporary, path)
        else:
            # Exclusive creation also protects against a file appearing after the check.
            with path.open("xb") as stream:
                stream.write(Path(temporary).read_bytes())
    finally:
        Path(temporary).unlink(missing_ok=True)


def relative_path(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise ValueError("Expected a portable relative path")
    p = PurePosixPath(value)
    if p.is_absolute() or any(x in ("..", ".") for x in value.split("/")):
        raise ValueError("Path escapes its root")
    return p


def inside(root, value):
    relative_path(value)
    root = Path(root).resolve()
    p = (root / value).resolve()
    if p == root or not p.is_relative_to(root):
        raise ValueError("Path escapes its root")
    return p


def fingerprint(folder, portable_only=True):
    """Hash the complete bounded skill tree, not only its frontmatter/version."""
    folder = Path(folder).resolve()
    if not (folder / "SKILL.md").is_file():
        raise ValueError("Skill directory has no SKILL.md")
    records, size = [], 0
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder)
        excluded = SKIP if portable_only else {".git"}
        if any(part in excluded for part in rel.parts) or (portable_only and p.suffix == ".pyc"):
            continue
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError("Skill tree contains a symbolic link or junction")
        if not p.is_file():
            continue
        size += p.stat().st_size
        if size > 200_000_000 or len(records) >= 10000:
            raise ValueError("Skill tree exceeds audit limits")
        records.append([rel.as_posix(), digest(p.read_bytes())])
    return {"tree_sha256": digest(json_bytes(records)), "files": len(records), "bytes": size,
            "skill_sha256": digest((folder / "SKILL.md").read_bytes())}


def skill_name(path):
    path = Path(path)
    if path.stat().st_size > 2_000_000:
        raise ValueError("SKILL.md exceeds the 2 MB inspection limit")
    body = path.read_text(encoding="utf-8-sig")
    header = re.match(r'\A---[ \t]*\r?\n(.*?)\r?\n---(?:\r?\n|$)', body, re.S)
    match = re.search(r'^name:\s*[\"\']?([a-zA-Z0-9-]+)[\"\']?\s*$', header[1] if header else "", re.M)
    return match.group(1).lower() if match else None


def inventory(roots, issues=None):
    found = {}
    issues = issues if issues is not None else []
    visited = set()
    if not roots:
        issues.append({"kind": "no-roots", "action": "Select an existing skill directory with --skills-dir."})
    for root in roots:
        root = Path(root).expanduser()
        if not root.is_dir():
            issues.append({"path": str(root), "kind": "root-unavailable", "action": "Select an existing readable skill directory."})
            continue
        candidates = list(root.glob("*/SKILL.md")) + list(root.glob(".system/*/SKILL.md"))
        if (root / "SKILL.md").is_file():
            candidates.append(root / "SKILL.md")
        for p in candidates:
            resolved = str(p.parent.resolve())
            if resolved in visited:
                continue
            visited.add(resolved)
            try:
                name = skill_name(p)
                if not name:
                    raise ValueError("Missing or invalid name/frontmatter")
            except (OSError, ValueError) as exc:
                issues.append({"path": str(p), "kind": "unreadable-identity", "error": str(exc),
                               "action": "Repair the guide or select a narrower verified skill root."})
                continue
            entries = found.setdefault(name, [])
            if any(x["path"] == resolved for x in entries):
                continue
            try:
                entries.append({"path": resolved, **fingerprint(p.parent)})
            except (OSError, ValueError) as exc:
                entries.append({"path": resolved, "error": str(exc)})
                issues.append({"path": resolved, "kind": "unreadable-resources", "error": str(exc),
                               "action": "Inspect the skill resources before use or locking."})
    return found


def default_roots():
    return [Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "skills", Path.home() / ".agents" / "skills"]


def validate_entry(entry, root, profiles, guides=True):
    if not isinstance(entry, dict):
        raise ValueError("Entry must be a JSON object")
    for key in ("id", "name", "title_fa", "purpose_fa", "input_fa", "output_fa", "limits_fa", "guide", "stage", "stage_fa", "cost_fa", "persian_fa", "status"):
        if not isinstance(entry.get(key), str) or not entry[key].strip():
            raise ValueError(f"Missing entry field: {key}")
    if not IDENT.fullmatch(entry["id"]) or not IDENT.fullmatch(entry["name"]):
        raise ValueError("Invalid skill identity")
    if entry["status"] not in ("source-reviewed", "local-reference", "candidate", "blocked"):
        raise ValueError("Invalid review status")
    for key in ("profiles", "tags", "steps_fa", "checks_fa"):
        if not isinstance(entry.get(key), list) or not entry[key] or not all(isinstance(x, str) and x.strip() for x in entry[key]):
            raise ValueError(f"Missing nonempty list: {key}")
    if not set(entry["profiles"]) <= set(profiles):
        raise ValueError("Unknown runtime profile")
    guide = inside(root, entry["guide"])
    if guides and (not guide.is_file() or len(guide.read_text(encoding="utf-8")) < 400):
        raise ValueError("Missing or incomplete guide")
    source = entry.get("source")
    if not isinstance(source, dict):
        raise ValueError("source must be an object; use null values inside it for unknown fields")
    for key in ("repo", "path", "commit", "skill_sha256", "checked_at", "license"):
        if source.get(key) is not None and not isinstance(source[key], str):
            raise ValueError(f"source.{key} must be a string or null")
    if source.get("repo") and not REPO.fullmatch(source["repo"]):
        raise ValueError("Invalid GitHub repository")
    if source.get("path"):
        relative_path(source["path"])
    if source.get("commit") and not SHA.fullmatch(source["commit"]):
        raise ValueError("A source revision must be an immutable full commit")
    if source.get("skill_sha256") and not HASH.fullmatch(source["skill_sha256"]):
        raise ValueError("Invalid source content hash")
    if entry["status"] == "source-reviewed" and not all(source.get(k) for k in ("repo", "path", "commit", "skill_sha256", "checked_at")):
        raise ValueError("Source-reviewed entry lacks exact provenance")
    if not isinstance(entry.get("runtime_verified"), bool):
        raise ValueError("Runtime verification must be explicit")
    if entry["runtime_verified"] and not entry.get("runtime_evidence"):
        raise ValueError("Runtime verification requires concrete execution evidence")
    if not isinstance(entry.get("cloud_required"), bool):
        raise ValueError("cloud_required must be explicit")
    if set(entry["profiles"]) & {"fal", "elevenlabs", "heygen", "openai-audio"} and not entry["cloud_required"]:
        raise ValueError("Selected provider profiles require network access")
    observations = entry.get("observed_local", [])
    if not isinstance(observations, list) or any(not isinstance(x, dict) or not isinstance(x.get("tree_sha256"), str) or not HASH.fullmatch(x["tree_sha256"]) for x in observations):
        raise ValueError("observed_local must contain objects with valid tree hashes")


def validate_catalog(catalog, root, profiles, guides=True):
    if not isinstance(catalog, dict) or catalog.get("schema_version") != 1 or not isinstance(catalog.get("entries"), list):
        raise ValueError("Unsupported catalog schema")
    seen = set()
    for entry in catalog["entries"]:
        validate_entry(entry, root, profiles, guides)
        if entry["id"] in seen:
            raise ValueError("Duplicate catalog identity")
        seen.add(entry["id"])
    workflows = catalog.get("workflows", {})
    if not isinstance(workflows, dict):
        raise ValueError("workflows must be an object")
    for flow in workflows.values():
        if not isinstance(flow, dict) or not isinstance(flow.get("skills"), list) or not all(isinstance(x, str) for x in flow["skills"]):
            raise ValueError("Each workflow must contain a list of skill IDs")
        if not set(flow["skills"]) <= seen:
            raise ValueError("Workflow references an unknown skill")
    if catalog.get("cost_policy_version") is not None:
        validate_costs(catalog, root, guides)


def validate_costs(catalog, root, guides=True):
    if catalog.get("cost_policy_version") != 1:
        raise ValueError("Unsupported cost policy version")
    routes = catalog.get("free_routes")
    if not isinstance(routes, dict) or not routes:
        raise ValueError("Cost policy requires free routes")
    entries = {e["id"]: e for e in catalog["entries"]}
    for identity, option in routes.items():
        if not IDENT.fullmatch(identity) or not isinstance(option, dict):
            raise ValueError("Invalid free route identity")
        if option.get("kind") not in ("runtime-route", "skill-route", "composed-route") or option.get("usage_cost") != "free":
            raise ValueError("Free route must identify its kind and no-fee usage")
        for key in ("title", "scope", "tradeoffs", "checked_at"):
            if not isinstance(option.get(key), str) or not option[key].strip():
                raise ValueError(f"Free route lacks {key}")
        for key in ("stages", "requirements"):
            if not isinstance(option.get(key), list) or not option[key] or not all(isinstance(x, str) and x.strip() for x in option[key]):
                raise ValueError(f"Invalid free route {key}")
        if not isinstance(option.get("skill_ids"), list) or not all(isinstance(x, str) and x in entries for x in option["skill_ids"]):
            raise ValueError("Free route references an unknown skill")
        guide = inside(root, option.get("guide"))
        if guides and (not guide.is_file() or len(guide.read_text(encoding="utf-8")) < 400):
            raise ValueError("Missing free route guide")
        if not isinstance(option.get("runtime_verified"), bool) or (option["runtime_verified"] and not option.get("runtime_evidence")):
            raise ValueError("Free route runtime evidence must be explicit")
        sources = option.get("sources")
        if not isinstance(sources, list) or not sources:
            raise ValueError("Free route requires pinned source evidence")
        for source in sources:
            if not isinstance(source, dict) or not isinstance(source.get("repo"), str) or not REPO.fullmatch(source["repo"]) or not isinstance(source.get("commit"), str) or not SHA.fullmatch(source["commit"]):
                raise ValueError("Invalid free route source revision")
    for entry in entries.values():
        cost = entry.get("usage_cost")
        if cost not in ("free", "paid", "mixed"):
            raise ValueError("Each skill requires Free, Paid or Mixed usage_cost")
        evidence = entry.get("cost_evidence")
        if not isinstance(evidence, dict) or not isinstance(evidence.get("checked_at"), str) or not evidence["checked_at"] or not isinstance(evidence.get("sources"), list) or not evidence["sources"] or not all(isinstance(x, str) and x.startswith("https://") for x in evidence["sources"]):
            raise ValueError("Cost classification requires dated source links")
        options = entry.get("free_alternatives")
        if not isinstance(options, list) or not all(isinstance(x, str) and x in routes for x in options):
            raise ValueError("Unknown free alternative")
        if cost != "free" and not options:
            raise ValueError("Paid or mixed usage needs an explicit free alternative")
        if options and not any(entry["stage"] in routes[x]["stages"] for x in options):
            raise ValueError("Free alternatives do not cover the skill's stage")


def free_options(catalog, identities):
    selected = {}
    for entry in catalog["entries"]:
        if entry["id"] not in identities:
            continue
        for identity in entry.get("free_alternatives", []):
            option = catalog.get("free_routes", {}).get(identity)
            if option:
                selected.setdefault(identity, {"id": identity, **option, "for_skills": []})["for_skills"].append(entry["id"])
    return list(selected.values())


def normalize(text):
    return text.lower().replace("ي", "ی").replace("ك", "ک").replace("\u200c", " ")


def local_routes(query, offline, budget, excluded_engines=None):
    """Native tools have no child skill ID. Preserve an explicit engine before matching tags."""
    choices = []
    hints = [
        ("blender", r"blender|بلندر", "preview" if re.search(r"preview|rehears|تمرین|پیش نمایش|بلاک", query) else "blender"),
        ("remotion", r"remotion|ریموشن|ری موشن", "remotion"),
        ("hyperframes", r"hyperframes|هایپرفریمز|هایپر فریمز|هایپرفریم|هایپر فریم", "hyperframes"),
        ("ffmpeg", r"ffmpeg|ffprobe|تدوین آفلاین|برش محلی|local edit", "edit"),
        ("yt-dlp", r"yt-dlp|ریتم ویدیو|reference video", "reference" if offline else "url"),
    ]
    for engine, aliases, action in hints:
        match = re.search(r"(?<!\w)(?:" + aliases + r")(?!\w)", query)
        if not match:
            continue
        if re.search(r"(?:without|no|بدون)\s+$", query[:match.start()]) or re.match(
                r"\s+(?:رو |را )?(?:نمی خوام|استفاده نکن|نباشه)", query[match.end():]):
            if excluded_engines is not None:
                excluded_engines.add(engine)
            continue
        choices.append({"engine": engine, "route": action,
                        "check": f"python scripts/local_video.py {action} --project PATH" + (" --offline" if offline else ""),
                        "budget": budget, "guide": "references/local-production.md",
                        "permission_to_execute": False, "verify_cost": True})
    return choices


def route(catalog, query, workflow=None, stage=None, offline=False, roots=None, budget="any"):
    if budget not in ("any", "free"):
        raise ValueError("Unknown budget preference")
    q = normalize(query)
    flow = catalog.get("workflows", {}).get(workflow) if workflow else None
    if workflow and flow is None:
        raise ValueError("Unknown workflow")
    if stage and stage not in {e["stage"] for e in catalog["entries"]}:
        raise ValueError("Unknown stage")
    if re.search(r"\b(?:فقط آفلاین|آفلاین باشه|بدون اینترنت|بدون آپلود|offline only|no uploads?|without internet)\b", q):
        offline = True
    if re.search(r"\b(?:فقط رایگان|بدون هزینه|هیچ پولی نمی خوام بدم|بدون پرداخت|free only|no paid tools)\b", q):
        budget = "free"
    blocked_engines = set()
    tools = local_routes(q, offline, budget, blocked_engines)
    if flow or stage:
        tools = []
    scored = []
    issues = []
    local = inventory(roots, issues) if roots is not None else {}
    checked = roots is not None and not issues
    for entry in catalog["entries"]:
        if stage and entry["stage"] != stage:
            continue
        if any(entry["id"] == e or entry["id"].startswith(e + "-") for e in blocked_engines):
            continue
        tags = [t for t in entry["tags"] if normalize(t) not in {"با", "به", "و", "از", "در", "for", "the"}
                and re.search(r"(?<!\w)" + re.escape(normalize(t)) + r"(?!\w)", q)]
        score = sum(max(1, len(t.split())) for t in tags)
        if q.strip() in {normalize(entry["name"]), entry["id"]} or (
                tools and entry["id"] in {"remotion-best-practices", "hyperframes"} and
                any(t["engine"] in entry["id"] for t in tools)):
            score += 100
        if re.search(r"(?<!\w)" + re.escape(normalize(entry["name"])) + r"(?!\w)", q):
            score += 20
        if flow:
            if entry["id"] not in flow["skills"]:
                continue
            score += 100 - flow["skills"].index(entry["id"])
        if not score and not stage:
            continue
        reason = entry["status"]
        excluded = entry["status"] in ("candidate", "blocked")
        if not excluded and offline and entry.get("cloud_required", False):
            excluded, reason = True, "cloud-required"
        if not excluded and budget == "free" and entry.get("usage_cost") != "free":
            excluded, reason = True, "budget-paid" if entry.get("usage_cost") == "paid" else "free-route-selection-required"
        scored.append({"id": entry["id"], "title_fa": entry["title_fa"], "score": score,
                       "matched": tags, "status": entry["status"], "profiles": entry["profiles"],
                       "guide": entry["guide"], "excluded": excluded,
                       "reason": reason, "usage_cost": entry.get("usage_cost", "unreviewed"),
                       "cost_note": entry["cost_fa"], "free_alternatives": entry.get("free_alternatives", []),
                       "installed_copies": len(local.get(entry["name"], [])) if checked else None,
                       "installation_checked": checked,
                       "runtime_verified": entry["runtime_verified"]})
    scored.sort(key=lambda x: (-x["score"], x["id"]))
    return {"advisory_only": True, "offline": offline, "local_routes": tools, "semantic_selection_required": True, "workflow": workflow, "budget": budget,
            "inventory_issues": issues,
            "free_alternatives": free_options(catalog, {x["id"] for x in scored}),
            "matches": scored, "note": "Read selected guide and actual installed SKILL.md. Keyword matching does not understand negation or intent. No match means clarify; do not choose a default engine."}


def audit(catalog, roots):
    issues = []
    installed = inventory(roots, issues)
    rows = []
    for entry in catalog["entries"]:
        copies = installed.get(entry["name"], [])
        known = {x["tree_sha256"] for x in entry.get("observed_local", [])}
        state = ("unknown" if issues else "missing") if not copies else "conflict" if len(copies) > 1 else "unreadable" if copies[0].get("error") else "baseline-match" if copies[0]["tree_sha256"] in known else "unrecognized-or-changed"
        rows.append({"id": entry["id"], "state": state, "copies": copies})
    return {"checked_at": now(), "upstream_currency": "not-checked", "skills": rows,
            "pass": not issues, "scan_complete": not issues, "inventory_issues": issues,
            "note": "pass describes inventory completeness, not installation or readiness of every catalog entry."}


COMMANDS = {"python": [sys.executable, "--version"], "git": ["git", "--version"],
            "node": ["node", "--version"], "ffmpeg": ["ffmpeg", "-version"],
            "ffprobe": ["ffprobe", "-version"], "uv": ["uv", "--version"],
            "latex": ["latex", "--version"]}


def validate_profiles(profiles):
    if not isinstance(profiles, dict) or not profiles:
        raise ValueError("Runtime profiles must be a nonempty object")
    for name, profile in profiles.items():
        if not isinstance(profile, dict):
            raise ValueError(f"Invalid runtime profile: {name}")
        for key in ("commands", "required", "optional"):
            if not isinstance(profile.get(key), list) or not all(isinstance(x, str) for x in profile[key]):
                raise ValueError(f"Invalid runtime profile list: {name}.{key}")
        if not set(profile["commands"]) <= set(COMMANDS):
            raise ValueError(f"Unknown executable in profile: {name}")
        minimums = profile.get("minimum_versions", {})
        if not isinstance(minimums, dict) or any(k not in profile["commands"] or not isinstance(v, str) or not re.fullmatch(r'\d+(?:\.\d+)+', v) for k, v in minimums.items()):
            raise ValueError(f"Invalid minimum versions in profile: {name}")


def version_tuple(value):
    parts = tuple(int(x) for x in value.split("."))
    return parts + (0,) * max(0, 4 - len(parts))


def doctor(profiles, selected):
    validate_profiles(profiles)
    required = set()
    minimums = {}
    for name in selected:
        if name not in profiles:
            raise ValueError("Unknown runtime profile")
        required.update(profiles[name].get("commands", []))
        for tool, minimum in profiles[name].get("minimum_versions", {}).items():
            if tool not in minimums or version_tuple(minimum) > version_tuple(minimums[tool]):
                minimums[tool] = minimum
    observations = []
    issues = []
    for name in sorted(required):
        args = COMMANDS[name]
        executable = shutil.which(args[0])
        row = {"tool": name, "available": bool(executable), "status": "missing"}
        if executable:
            try:
                proc = subprocess.run([executable, *args[1:]], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10, shell=False)
                lines = (proc.stdout or proc.stderr).splitlines()
                row.update(exit_code=proc.returncode, version=lines[0] if lines else "unknown", path=executable,
                           status="ok" if proc.returncode == 0 else "unusable")
                if row["status"] == "ok" and name in minimums:
                    prefix = r'v?' if name == "node" else re.escape(name) + (r'\s+version\s+n?' if name in ("ffmpeg", "ffprobe") else r'\s+v?')
                    match = re.search(prefix + r'(\d+(?:\.\d+)+)', row["version"], re.I)
                    row["minimum_version"] = minimums[name]
                    if not match:
                        row["status"] = "version-unknown"
                    elif version_tuple(match[1]) < version_tuple(minimums[name]):
                        row["status"] = "below-minimum"
            except (OSError, subprocess.TimeoutExpired) as exc:
                row.update(error=type(exc).__name__, status="unusable")
        if row["status"] != "ok":
            issues.append({"tool": name, "kind": row["status"],
                           "action": "Install or select a working compatible executable for the chosen profile, then rerun doctor. Do not upgrade unrelated tools."})
        observations.append(row)
    return {"pass": not issues, "status": "blocked" if issues else "checks-passed", "issues": issues,
            "scope": "executable presence, exit status and declared minimum versions", "ready_to_render": False,
            "tools": observations, "profiles": {x: profiles[x] for x in selected},
            "next": "Inspect the selected engine, project locks, fonts, models, credentials and input files; run its relevant smoke check. These requirements are not established by doctor.",
            "compatibility": "review-exact-requirements; executable presence is not a render test"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Redirect refused; review the repository move")


def github(path):
    """Only allow fixed-host GitHub API reads; no candidate-supplied URL execution."""
    request = Request("https://api.github.com/repos/" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "video-library-skills"})
    with build_opener(NoRedirect).open(request, timeout=15) as response:
        data = response.read(4_000_001)
    if len(data) > 4_000_000:
        raise ValueError("Remote response too large")
    return json.loads(data)


def updates(catalog, ids=None, fetch=github):
    reports, cache = [], {}
    for entry in catalog["entries"]:
        if ids and entry["id"] not in ids:
            continue
        source = entry["source"]
        repo = source.get("repo")
        if not repo or not source.get("path") or not source.get("commit"):
            reports.append({"id": entry["id"], "state": "source-unresolved"})
            continue
        if repo not in cache:
            try:
                meta = fetch(repo)
                head = fetch(repo + "/commits/" + quote(meta["default_branch"], safe=""))["sha"]
                if not SHA.fullmatch(head):
                    raise ValueError("Invalid upstream revision")
                cache[repo] = {"head": head, "archived": bool(meta.get("archived")), "branch": meta["default_branch"]}
            except (OSError, URLError, ValueError, KeyError, TypeError) as exc:
                cache[repo] = {"error": type(exc).__name__}
        result = cache[repo]
        if "error" in result:
            reports.append({"id": entry["id"], "state": "unknown", **result})
        else:
            reports.append({"id": entry["id"], "state": "repository-unchanged" if source["commit"] == result["head"] else "review-update", "pinned": source["commit"], **result})
    return {"checked_at": now(), "modified": False, "policy": "default-branch observation; repo changes do not prove skill changes", "skills": reports}


def make_lock(catalog, ids, roots, profiles):
    issues = []
    installed = inventory(roots, issues)
    if issues:
        raise ValueError("Resolve inventory issues or select a narrower readable skill root before locking")
    by_id = {e["id"]: e for e in catalog["entries"]}
    skills, selected_profiles = [], set()
    for identity in ids:
        if identity not in by_id:
            raise ValueError("Unknown skill identity")
        e = by_id[identity]
        copies = installed.get(e["name"], [])
        if len(copies) != 1 or copies[0].get("error"):
            raise ValueError(f"Select one readable installation before locking: {identity}")
        skills.append({"id": identity, "source": e["source"], **copies[0]})
        selected_profiles.update(e["profiles"])
    return {"schema_version": 1, "created_at": now(), "catalog_sha256": digest(json_bytes(catalog)),
            "skills": skills, "runtime_observation": doctor(profiles, sorted(selected_profiles)),
            "note": "Pins observed local resources; does not certify upstream provenance or successful media execution."}


def verify_lock(lock):
    if not isinstance(lock, dict) or lock.get("schema_version") != 1 or not isinstance(lock.get("skills"), list) or not lock["skills"]:
        raise ValueError("Unsupported or empty lock")
    results = []
    for item in lock["skills"]:
        if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k] for k in ("id", "path", "tree_sha256")) or not HASH.fullmatch(item["tree_sha256"]) or not Path(item["path"]).is_absolute():
            raise ValueError("Invalid lock entry: expected identity, absolute path and resource hash")
        try:
            current = fingerprint(item["path"])
            results.append({"id": item["id"], "state": "match" if current["tree_sha256"] == item["tree_sha256"] else "drift"})
        except (OSError, ValueError) as exc:
            results.append({"id": item["id"], "state": "unavailable", "error": type(exc).__name__})
    return {"pass": all(x["state"] == "match" for x in results), "skills": results,
            "runtime": "observations only; use doctor and the selected engine's native frozen lockfile before rendering"}


def install_plan(entry):
    src = entry["source"]
    if not all(src.get(k) for k in ("repo", "path", "commit")):
        return {"id": entry["id"], "state": "blocked", "reason": "Source path/revision unresolved. Preserve local copy; do not guess a remote installation."}
    if entry["status"] not in ("source-reviewed",):
        return {"id": entry["id"], "state": "review-required"}
    directory = str(PurePosixPath(src["path"]).parent)
    return {"id": entry["id"], "state": "plan-only", "repo": src["repo"], "ref": src["commit"],
            "skill_path": directory, "name": entry["name"], "guide": entry["guide"],
            "license_review": src.get("license") or "unknown", "runtime_verified": entry["runtime_verified"],
            "next": "Inspect the pinned tree, scripts, referenced sibling skills and license. Use an available host installer with --ref and --path under existing authorization. Do not overwrite duplicate/local changes. Root skills may need explicit --name. Re-audit and smoke-test afterward."}


def intake(candidate_path, catalog, root, profiles):
    entry = read_json(candidate_path)
    validate_entry(entry, root, profiles)
    if entry["id"] in {x["id"] for x in catalog["entries"]}:
        raise ValueError("Identity already exists; perform a reviewed update instead")
    if catalog.get("cost_policy_version") is not None:
        validate_costs({**catalog, "entries": [*catalog["entries"], entry]}, root)
    submission = entry.get("submission")
    if not isinstance(submission, dict):
        raise ValueError("submission must be an object containing local_path")
    submitted_path = submission.get("local_path")
    if not isinstance(submitted_path, str) or not Path(submitted_path).is_absolute():
        raise ValueError("Candidate submission.local_path must identify the complete staged skill directory")
    staged = Path(submitted_path).resolve()
    binding = {"path": str(staged), "scope": "all-staged-files-except-git-metadata", **fingerprint(staged, portable_only=False)}
    if skill_name(staged / "SKILL.md") != entry["name"]:
        raise ValueError("Staged skill name differs from the candidate identity")
    expected_hash = entry["source"].get("skill_sha256")
    if expected_hash and binding["skill_sha256"] != expected_hash:
        raise ValueError("Staged entrypoint differs from the recorded source hash")
    return {"schema_version": 1, "candidate_sha256": digest(Path(candidate_path).read_bytes()),
            "guide_sha256": digest(inside(root, entry["guide"]).read_bytes()),
            "source_binding": binding,
            "decision": "pending", "reviewer": "", "checks": {k: "" for k in REVIEW_FIELDS},
            "note": "Record specific evidence for every check; intake does not accept or execute the skill."}


def admit(candidate_path, review_path, catalog_path, root, profiles, apply=False):
    catalog = read_json(catalog_path)
    expected = intake(candidate_path, catalog, root, profiles)
    review = read_json(review_path)
    if not isinstance(review, dict):
        raise ValueError("Review must be an object")
    if any(review.get(k) != expected[k] for k in ("schema_version", "candidate_sha256", "guide_sha256", "source_binding")):
        raise ValueError("Review does not bind the exact candidate, guide and staged skill tree")
    if review.get("decision") != "accept" or not isinstance(review.get("reviewer"), str) or not review["reviewer"].strip():
        raise ValueError("An explicit reviewer acceptance is required")
    checks = review.get("checks", {})
    if not isinstance(checks, dict):
        raise ValueError("Review checks must be an object")
    if not all(isinstance(checks.get(k), str) and len(checks[k].strip()) >= 12 for k in REVIEW_FIELDS):
        raise ValueError("Specific review evidence is incomplete")
    entry = read_json(candidate_path)
    if entry["status"] not in ("source-reviewed", "local-reference"):
        raise ValueError("A pending or blocked entry cannot be admitted")
    updated = copy.deepcopy(catalog)
    entry.pop("submission", None)
    public_review = copy.deepcopy(review)
    public_review["source_binding"].pop("path", None)
    entry["admission"] = {"review": public_review, "at": now()}
    updated["entries"].append(entry)
    validate_catalog(updated, root, profiles)
    if apply:
        target = Path(catalog_path)
        backup = target.with_name(target.name + "." + digest(target.read_bytes())[:12] + ".bak")
        if backup.exists() and (backup.is_symlink() or read_json(backup) != catalog):
            raise ValueError("Existing backup does not match the protected catalog")
        if not backup.exists():
            write_json(backup, catalog)
        write_json(target, updated, replace=True)
    return {"id": entry["id"], "applied": apply, "state": "accepted" if apply else "ready", "next": "Refresh the guide index; run validate; version the reviewed catalog change."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("list")
    show = sub.add_parser("show"); show.add_argument("id")
    router = sub.add_parser("route"); router.add_argument("query", nargs="?", default="")
    router.add_argument("--workflow"); router.add_argument("--stage"); router.add_argument("--offline", action="store_true")
    router.add_argument("--skills-dir", action="append")
    router.add_argument("--budget", choices=("any", "free"), default="any")
    alternatives = sub.add_parser("alternatives"); alternatives.add_argument("--skill", action="append")
    au = sub.add_parser("audit"); au.add_argument("--skills-dir", action="append"); au.add_argument("--skill", action="append")
    doc = sub.add_parser("doctor"); doc.add_argument("--profile", action="append", required=True)
    up = sub.add_parser("updates"); up.add_argument("--skill", action="append")
    lock = sub.add_parser("lock"); lock.add_argument("--skill", action="append", required=True); lock.add_argument("--skills-dir", action="append"); lock.add_argument("--out", required=True)
    vl = sub.add_parser("verify-lock"); vl.add_argument("file")
    plan = sub.add_parser("install-plan"); plan.add_argument("id")
    inc = sub.add_parser("intake"); inc.add_argument("candidate"); inc.add_argument("--out", required=True)
    ad = sub.add_parser("admit"); ad.add_argument("candidate"); ad.add_argument("--review", required=True); ad.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    catalog_path = root / "catalog.json"
    catalog = read_json(catalog_path)
    profiles = read_json(root / "runtimes.json")["profiles"]
    validate_profiles(profiles)
    validate_catalog(catalog, root, profiles)
    entries = {e["id"]: e for e in catalog["entries"]}
    command = args.command
    if command == "validate":
        result = {"pass": True, "entries": len(entries), "library_version": catalog["version"]}
    elif command == "list":
        result = {"entries": [{**{k: e[k] for k in ("id", "title_fa", "stage", "status")}, "usage_cost": e.get("usage_cost", "unreviewed")} for e in entries.values()], "workflows": catalog["workflows"]}
    elif command == "show":
        result = entries[args.id]
    elif command == "route":
        result = route(catalog, args.query, args.workflow, args.stage, args.offline, args.skills_dir, args.budget)
    elif command == "alternatives":
        if args.skill and not set(args.skill) <= set(entries):
            raise ValueError("Unknown skill identity")
        result = {"advisory_only": True, "free_alternatives": free_options(catalog, set(args.skill or entries)),
                  "note": "Free means no extra provider/software fee for the documented local route. Check hardware, model rights and scope; these routes are not automatically installed or runtime verified."}
    elif command == "audit":
        if args.skill and not set(args.skill) <= set(entries):
            raise ValueError("Unknown skill identity")
        selected_catalog = {"entries": [e for e in entries.values() if not args.skill or e["id"] in args.skill]}
        result = audit(selected_catalog, args.skills_dir or [p for p in default_roots() if p.is_dir()])
    elif command == "doctor":
        result = doctor(profiles, args.profile)
    elif command == "updates":
        if args.skill and not set(args.skill) <= set(entries):
            raise ValueError("Unknown skill identity")
        result = updates(catalog, args.skill)
    elif command == "lock":
        result = make_lock(catalog, args.skill, args.skills_dir or [p for p in default_roots() if p.is_dir()], profiles)
        write_json(args.out, result)
    elif command == "verify-lock":
        result = verify_lock(read_json(args.file))
    elif command == "install-plan":
        result = install_plan(entries[args.id])
    elif command == "intake":
        result = intake(args.candidate, catalog, root, profiles); write_json(args.out, result)
    elif command == "admit":
        result = admit(args.candidate, args.review, catalog_path, root, profiles, args.apply)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result.get("pass") is False or result.get("state") in ("blocked", "review-required") else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"error": str(exc), "state": "blocked"}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
