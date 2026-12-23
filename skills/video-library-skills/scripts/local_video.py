"""Inspect only the selected local route. Never install, fetch media or run a project's code."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import library

ROUTES = ("edit", "hyperframes", "remotion", "blender", "preview", "reference", "url", "youtube")
SOURCES = {
    "python": "https://www.python.org/downloads/",
    "node": "https://nodejs.org/",
    "ffmpeg": "https://ffmpeg.org/download.html",
    "ffprobe": "https://ffmpeg.org/download.html",
    "hyperframes": "https://github.com/heygen-com/hyperframes",
    "browser": "https://pptr.dev/browsers-api",
    "remotion": "https://www.remotion.dev/docs",
    "blender": "https://www.blender.org/download/",
    "yt-dlp": "https://github.com/yt-dlp/yt-dlp/releases",
    "youtube-js": "https://github.com/yt-dlp/yt-dlp/wiki/EJS",
}


def browser(explicit):
    if explicit:
        return explicit if Path(explicit).is_file() else None
    for cmd in ("chrome-headless-shell", "google-chrome", "chrome", "chromium", "chromium-browser"):
        path = shutil.which(cmd)
        if path:
            return path
    for root in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(root):
            path = Path(os.environ[root]) / "Google/Chrome/Application/chrome.exe"
            if path.is_file():
                return str(path)
    mac = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    return str(mac) if mac.is_file() else None


def package(project, name):
    manifest = project / "node_modules" / name / "package.json"
    if not manifest.is_file():
        return None
    data = library.read_json(manifest)
    if data.get("name") != name or not isinstance(data.get("version"), str):
        raise ValueError(f"Check identity of {manifest}")
    return data["version"]


def inspect(route, project, silent=False, offline=False, browser_path=None):
    if route not in ROUTES or not project.is_dir():
        raise ValueError("Select an existing project directory and a supported route")
    web = route in ("hyperframes", "remotion")
    reference = route in ("url", "youtube", "reference")
    profiles = library.read_json(library.ROOT / "runtimes.json")["profiles"]
    checks = library.doctor(profiles, ["ffmpeg"] + ([route] if web else []))
    evidence = {t["tool"]: t for t in checks["tools"]}
    needs, pending = [], []

    def need(tool, action, kind="missing"):
        needs.append({"component": tool, "reason": kind, "action": action,
                      "source": SOURCES[tool]})

    for i in checks["issues"]:
        need(i["tool"], i["action"], i["kind"])
    if not reference and evidence["ffmpeg"]["status"] == "ok":
        result = subprocess.run([evidence["ffmpeg"]["path"], "-hide_banner", "-encoders"],
                                capture_output=True, encoding="utf-8", errors="replace", timeout=15)
        available = set(re.findall(r"^\s*[A-Z.]{6}\s+(\S+)", result.stdout, re.M))
        wanted = {"libx264"} if silent else {"libx264", "aac"}
        evidence["mp4_encoders"] = sorted(wanted & available)
        if result.returncode or not wanted <= available:
            need("ffmpeg", "Check H.264 and requested audio encoders. Select a compatible build or a verified alternative.", "preset-unverified")
    if web:
        override = browser_path or (os.getenv("HYPERFRAMES_BROWSER_PATH") if route == "hyperframes" else None)
        found = browser(override)
        evidence["browser"] = found
        if not found:
            need("browser", "Locate the selected renderer's compatible cached browser first. Check the override before requesting a download.", "unconfirmed")
        wanted = ["hyperframes"] if route == "hyperframes" else ["remotion", "@remotion/cli", "react", "react-dom"]
        versions = {name: package(project, name) for name in wanted}
        evidence["project_packages"] = versions
        evidence["locks"] = [s for s in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock") if (project / s).is_file()]
        pending.append("Confirm exact package lock, supported Node and browser, local assets, fonts and a rendered scene with visible movement.")
        if route == "hyperframes":
            cli = shutil.which("hyperframes")
            evidence["global_cli_candidate"] = cli
            manifest = project / "package.json"
            declared = library.read_json(manifest) if manifest.is_file() else {}
            pinned = any("hyperframes" in declared.get(k, {}) for k in ("dependencies", "devDependencies"))
            if not versions["hyperframes"] and (pinned or not cli):
                need("hyperframes", "Resolve the project's exact CLI from its lock or a compatible plugin before installing a new local CLI.")
            if evidence["node"]["status"] == "ok":
                version = re.match(r"^v(\d+\.\d+\.\d+)", evidence["node"]["version"])
                if not version or library.version_tuple(version[1]) < library.version_tuple("22.19"):
                    need("node", "Check the selected HyperFrames release. The current upstream guide targets Node 22.19+.", "review-version")
        else:
            if not all(versions.values()) or versions["remotion"] != versions["@remotion/cli"]:
                need("remotion", "Use the project's package manager to restore matching Remotion and CLI versions plus compatible React peers.", "missing-or-mismatched")
            pending.append("Verify Remotion license eligibility and peer versions for this project.")
    if route in ("blender", "preview"):
        evidence["blender"] = shutil.which("blender")
        if not evidence["blender"]:
            need("blender", "Locate Blender outside PATH first. If absent, request a supported build for this scene.", "unconfirmed")
        if route == "preview":
            pending.append("Use Workbench or a viewport playblast with simple proxies. Check blocking, contact, camera and timing. No hero sheets or final output.")
        else:
            pending.append("Test a representative frame, short animation, memory use, materials and temporal stability.")
    blocked = offline and route in ("url", "youtube")
    if blocked:
        pending.append("Offline. Ask for the authorized local file or excerpt and use reference.")
    elif route in ("url", "youtube"):
        evidence["yt-dlp"] = shutil.which("yt-dlp")
        if not evidence["yt-dlp"]:
            need("yt-dlp", "For authorized downloads only. Check an existing standalone or isolated installation before requesting a verified build.")
        if route == "youtube":
            candidates = {}
            for name, minimum in (("deno", "2.3.0"), ("node", "22.0.0")):
                path = shutil.which(name)
                if path:
                    version = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10)
                    match = re.match(r"(?:deno\s+|v)(\d+\.\d+\.\d+)", version.stdout)
                    if not version.returncode and match and library.version_tuple(match[1]) >= library.version_tuple(minimum):
                        candidates[name] = match[1]
            evidence["js_candidates"] = candidates
            if not candidates:
                need("youtube-js", "Check a supported JavaScript runtime and matching local yt-dlp-ejs distribution.")
            pending.append("Check bundled EJS. Select Node explicitly with --js-runtimes node when using it instead of the default Deno.")
        pending.append("Confirm download permission and site terms. Use a single public item without credentials or bypasses.")
    if route != "preview":
        pending.append("Review timestamps, decoded picture and sound." if reference else
                       "Render and inspect a short proof, then check the actual master and its shot events.")
    return {"route": route, "evidence": evidence, "pass": not (needs or blocked),
            "status": "blocked-offline" if blocked else ("resolve-prerequisites" if needs else "check-operation"),
            "ready_to_render": False, "requirements_to_resolve": needs,
            "install_policy": "Use matching installed tools first. Install only within authorization, otherwise request the minimum change. Repeat this check and the operation.",
            "offline": offline, "remaining_checks": pending}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route", choices=ROUTES)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--silent", action="store_true", help="No audio encoder needed for this output")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--browser", dest="browser_path", help="Selected existing render browser executable")
    try:
        result = inspect(**vars(parser.parse_args()))
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        result = {"pass": False, "status": "blocked", "error": str(exc)}
    print(json.dumps(result, indent=2))
    return 0 if result["pass"] else 2


if __name__ == "__main__":
    sys.exit(main())
