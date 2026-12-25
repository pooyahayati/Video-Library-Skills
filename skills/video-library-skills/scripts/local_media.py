"""Local-only review samples, direct cuts and checks for an SDR H.264 MP4."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

# Local files only. Reject playlists, URLs, image sequences and indirect inputs.
FORMATS = "mov,matroska,webm,avi,wav,mp3,flac,ogg,aac"
SAFE = ["-protocol_whitelist", "file", "-format_whitelist", FORMATS]


def run(args, timeout=600):
    result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", "replace")[-1400:] or f"{args[0]} failed")
    return result.stdout


def ff(*args):
    return run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-xerror", "-n", *args])


def local(path):
    if str(path).startswith(("//", "\\\\")) or not path.is_file():
        raise ValueError(f"Expected a local media file: {path}")
    return path.resolve()


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path, audio_only=False):
    data = json.loads(run(["ffprobe", "-v", "error", *SAFE, "-show_streams", "-show_format",
                           "-of", "json", str(local(path))], 60))
    streams = data.get("streams", [])
    video = next((s for s in streams if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    target = audio if audio_only else video
    if not target:
        raise ValueError("Missing requested audio or moving picture stream")
    duration = float(target.get("duration") or data["format"].get("duration", 0))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Measure a positive stream duration before proceeding")
    return video, audio, duration


def rhythm(path, threshold=0.12):
    """Report likely hard cuts from the decoded video, with no claims about meaning."""
    if not 0 < threshold < 1:
        raise ValueError("Choose a scene score threshold between zero and one")
    v, a, duration = probe(path)
    chain = f"scale=320:-2,select='gt(scene,{threshold})',metadata=mode=print:key=lavfi.scene_score:file=-"
    data = ff(*SAFE, "-i", str(local(path)), "-map", f"0:{v['index']}", "-vf", chain, "-an", "-f", "null", "-")
    candidates = []
    for moment, value in re.findall(rb"pts_time:([0-9.e+-]+)\s+lavfi.scene_score=([0-9.e+-]+)", data):
        t = float(moment)
        if 0 < t < duration and (not candidates or t > candidates[-1]["s"]):
            candidates.append({"s": t, "score": float(value)})
    marks = [0, *(item["s"] for item in candidates), duration]
    return {"duration_s": duration, "audio_present": bool(a), "threshold": threshold, "candidates": candidates,
            "intervals_s": [round(e - s, 6) for s, e in zip(marks, marks[1:])],
            "note": "Check both sides of each candidate. Fast motion and flashes can trigger it. Slow transitions may be missed."}


def sample(path, out, start=0, end=None, count=10):
    """Sample an authorized reference or a returned master. Keep time and audio evidence."""
    v, a, duration = probe(path)
    end = duration if end is None else end
    if not (0 <= start < end <= duration + 1e-6 and 2 <= count <= 48):
        raise ValueError("Choose a window inside the video and 2 to 48 samples")
    out.mkdir(parents=True, exist_ok=False)
    metadata = {"sha256": digest(path), "duration_s": duration, "size": [v["width"], v["height"]],
                "avg_rate": v["avg_frame_rate"], "audio_present": bool(a), "window_s": [start, end],
                "frames": [], "note": "Time targets, not verified cuts. Inspect dense windows and listen before drawing conclusions."}
    for i in range(count):
        t = start + (end - start) * (i + 0.5) / count
        name = f"sample-{i:02d}.jpg"
        ff("-ss", str(t), *SAFE, "-i", str(local(path)), "-map", f"0:{v['index']}", "-frames:v", "1",
           "-vf", "scale='min(960,iw)':-2", "-q:v", "2", str(out / name))
        if not (out / name).is_file():
            raise ValueError(f"No picture at {t:.3f}. Inspect actual stream timing")
        metadata["frames"].append({"target_s": round(t, 6), "file": name})
    if a and end - start <= 60:
        ff("-ss", str(start), *SAFE, "-i", str(local(path)), "-map", f"0:{a['index']}", "-t", str(end - start),
           "-vn", "-ar", "24000", "-ac", "1", str(out / "listen.wav"))
        metadata["audio_excerpt"] = "listen.wav"
    elif a:
        metadata["audio_note"] = "Sample a window up to 60 seconds for an audio excerpt. Listen to the full source separately."
    (out / "index.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return metadata


def cut_digest(doc):
    payload = {k: v for k, v in doc.items() if k != "cut_sha256"}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False, allow_nan=False,
                                     separators=(",", ":")).encode()).hexdigest()


def verify_release(file, doc):
    """Check handoff freshness before starting FFmpeg. Digests detect drift, not consent."""
    if cut_digest(doc) != doc.get("cut_sha256"):
        raise ValueError("Cut changed. Re-export from the reviewed plan")
    root = file.resolve().parent
    name = Path(doc["plan"])
    path = (root / name).resolve()
    if name.name != str(name) or path.parent != root or path.suffix.lower() != ".json":
        raise ValueError("Keep the approved JSON plan beside the cut")
    data = local(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != doc.get("plan_sha256"):
        raise ValueError("Plan changed. Recheck decisions, affected takes and joins before exporting")
    plan = json.loads(data.decode("utf-8-sig"))
    for filename, expected in doc.get("review_files", {}).items():
        relative = Path(filename)
        if relative.is_absolute() or relative.drive or ".." in relative.parts:
            raise ValueError("Keep the reviewed files in the project")
        linked = (root / relative).resolve()
        if not linked.is_relative_to(root) or not linked.is_file() or digest(local(linked)) != expected:
            raise ValueError(f"{filename}: reviewed evidence changed. Recheck the board and inputs before assembly")
    w = plan.get("workflow", {})
    action = w.get("allow", {}).get("assemble", {})
    if (plan.get("kind") != "shot_handoff" or w.get("scope") != "film" or
            plan.get("timeline_scope", "full") != "full" or action.get("sound") != doc["sound"]
            or action.get("state") not in {"approved", "delegated"} or not action.get("evidence")
            or "shots" in action):
        raise ValueError("Missing full assembly approval or wrong sound choice")
    stages = ("concept", "brief", "script", "style", "cast", "environment", "board")
    if w.get("path") == "existing-edit" and all(
            shot.get("method") in {"footage", "edit", "capture"} for shot in plan["shots"]):
        stages = ("edit",)
    elif w.get("path", "film") != "film":
        raise ValueError("Check the assembly path against the source shots")
    for stage in stages:
        item = w.get("decisions", {}).get(stage, {})
        if not item.get("evidence") or "shots" in item or not (
                item.get("state") in {"approved", "delegated"} or
                stage in ("cast", "environment") and item.get("state") == "not-applicable"):
            raise ValueError(f"{stage}: resolve the pending decision before assembly")
    if len(plan["shots"]) != len(doc["shots"]) or plan["delivery"]["fps"] != doc["fps"]:
        raise ValueError("Changed timeline")
    for row, shot in zip(doc["shots"], plan["shots"]):
        relative = Path(row["file"])
        if relative.is_absolute() or relative.drive or ".." in relative.parts:
            raise ValueError("Use media under the cut directory")
        quiet = shot.get("audio_mode") == "silent" or "audio" in shot.get("locks", [])
        if row.get("silence", quiet) is not quiet:
            raise ValueError(f"{row['shot_id']}: silence changed. Export the cut again")
        if doc["sound"] == "original" and (quiet or shot.get("audio_mode") == "post"):
            raise ValueError(f"{row['shot_id']}: original audio conflicts with the approved edit")
        rev = shot.get("take_review", {})
        asset = plan["assets"][shot["take"]]
        if (row["shot_id"] != shot["shot_id"] or row["take"] != shot["take"] or
                asset.get("asset_role") != "final_take" or asset.get("file") != row["file"] or
                rev.get("verdict") != "accepted" or rev.get("sha256") != row["sha256"] or
                rev.get("source_range_s") != row["source_range_s"] or
                shot.get("source_range_s") != row["source_range_s"] or
                not row.get("review_key") or row["review_key"] != rev.get("review_key") or
                [round(t*doc["fps"]) for t in shot["edit_range_s"]] != row["frames"]):
            raise ValueError(f"{row['shot_id']}: expected the approved final take and exact trim")
    # Normalise old v2 cuts only after verifying their original digest.
    for row, shot in zip(doc["shots"], plan["shots"]):
        row["silence"] = shot.get("audio_mode") == "silent" or "audio" in shot.get("locks", [])
        row["locks"] = shot.get("locks", [])
    if doc["sound"] != "silent" and all(row["silence"] for row in doc["shots"]):
        raise ValueError("The plan requires a silent master")
    return action


def read_cut(file):
    doc = json.loads(local(file).read_text(encoding="utf-8-sig"))
    if doc.get("kind") != "directed_cut" or doc.get("version") != 2 or doc.get("sound") not in {"silent", "original", "mix"}:
        raise ValueError("Expected a directed_cut v2. Re-export legacy cuts after explicit review")
    if any(type(doc[k]) is not int or doc[k] <= 0 for k in ("width", "height", "frames")):
        raise ValueError("Positive dimensions and frame count required")
    fps = doc["fps"]
    if type(fps) not in (int, float) or not math.isfinite(fps) or not 0 < fps <= 240 or any(doc[k] % 2 for k in ("width", "height")):
        raise ValueError("Choose a supported fps and even SDR dimensions")
    cursor, seen = 0, set()
    for shot in doc["shots"]:
        i, j = shot["frames"]
        sid = shot["shot_id"]
        if not isinstance(sid, str) or not sid.strip() or sid in seen or type(i) is not int or type(j) is not int or i != cursor or j <= i:
            raise ValueError("Each shot must extend the cut in order")
        t0, t1 = shot["source_range_s"]
        if any(type(t) not in (int, float) or not math.isfinite(t) for t in (t0, t1)) or t0 < 0 or abs((t1 - t0) * fps - (j - i)) > 1e-4:
            raise ValueError("Expected a measured source interval without retiming")
        seen.add(sid)
        cursor = j
    if cursor != doc["frames"]:
        raise ValueError("Incomplete cut")
    action = verify_release(file, doc)
    return doc, action


def verify_silence(path, shots, fps, *, encoded=False):
    """Measure approved silent edit intervals, excluding at most 20 ms of AAC edge ringing."""
    if not any(row.get("silence") for row in shots):
        return
    _, audio, _ = probe(path, audio_only=True)
    for row in shots:
        if not row.get("silence"):
            continue
        start, stop = (n / fps for n in row["frames"])
        pad = min(.020, (stop - start) / 4) if encoded else 0
        # Select before mixing channels so opposite-phase stereo cannot cancel.
        args = ["ffmpeg", "-nostdin", "-v", "info", "-xerror", *SAFE, "-i", str(local(path)),
                "-map", f"0:{audio['index']}", "-af",
                f"asetpts=PTS-STARTPTS,atrim=start={start+pad}:end={stop-pad},volumedetect",
                "-f", "null", "-"]
        result = subprocess.run(args, capture_output=True, timeout=600)
        level = re.search(rb"max_volume:\s+(-?\d+(?:\.\d+)?) dB", result.stderr)
        if result.returncode or not level or float(level[1]) > -80:
            raise ValueError(f"{row['shot_id']}: check silence {start:g}–{stop:g}s in "
                             + ("decoded master" if encoded else "mix"))


def motion_holds(hashes, windows, fps):
    """Look for long exact holds and isolated cuts. These are review cues only."""
    holds = []
    for shot in windows:
        a, b = shot["frames"]
        sample = hashes[a:b]
        if len(sample) < max(3, round(fps / 2)):
            continue
        changes = [i for i in range(1, len(sample)) if sample[i-1] != sample[i]]
        edges = [0, *changes, len(sample)]
        length, start = max((j-i, i) for i, j in zip(edges, edges[1:]))
        if length >= fps or (length >= len(sample) * .5 and len(changes) <= 2):
            holds.append({"shot_id": shot["shot_id"], "range_s": [(a+start)/fps, (a+start+length)/fps],
                          "changes": len(changes), "no_slideshow": "no_slideshow" in shot.get("locks", [])})
    return holds


def inspect_master(path, width, height, fps, frames, sound, shots=None):
    v, a, duration = probe(path)
    with local(path).open("rb") as source:
        header = source.read(12)
    if path.suffix.lower() != ".mp4" or header[4:8] != b"ftyp" or header[8:12] == b"qt  ":
        raise ValueError("Check the MP4 container with its actual encoded contents")
    if v.get("sample_aspect_ratio") not in ("1:1", None, "N/A") or any(d.get("rotation") for d in v.get("side_data_list", [])):
        raise ValueError("Review rotated or non-square pixels separately")
    if not (math.isfinite(fps) and fps > 0 and frames > 0):
        raise ValueError("Invalid expected frame rate or count")
    if (v["width"], v["height"], v["codec_name"], v["pix_fmt"]) != (width, height, "h264", "yuv420p"):
        raise ValueError("Wrong size, codec or pixel format for the requested H.264 delivery")
    if not math.isclose(float(Fraction(v["avg_frame_rate"])), fps, abs_tol=0.0001) or abs(duration * fps - frames) > 0.51:
        raise ValueError("Duration or frame rate does not match the cut")
    if (a is not None) != sound:
        raise ValueError("Audio stream disagrees with the sound decision")
    if a and (a["codec_name"] != "aac" or abs(float(a.get("duration", 0)) - duration) > max(0.06, 1 / fps)
              or abs(float(a.get("start_time", 0)) - float(v.get("start_time", 0))) > max(0.06, 1 / fps)):
        raise ValueError("Check AAC duration and stream alignment")
    # Decode every frame. Hash at reduced resolution to flag locked images for a human read.
    raw = ff(*SAFE, "-i", str(local(path)), "-map", f"0:{v['index']}", "-vf", "scale=96:-2,format=gray",
             "-fps_mode", "passthrough", "-f", "framemd5", "-")
    hashes = [l.rsplit(b",", 1)[-1].strip() for l in raw.splitlines() if l and not l.startswith(b"#")]
    if len(hashes) != frames:
        raise ValueError("Decoded frame count differs from the intended cut")
    if a:
        # Force full audio decoding and distinguish an empty/silent track from an audible mix.
        info = run_audio(path, a["index"])
        if info is None or info <= -90:
            raise ValueError("No audible samples detected. Review the intended mix")
    else:
        info = None
    windows = shots or [{"shot_id": "whole", "frames": [0, frames]}]
    holds = motion_holds(hashes, windows, fps)
    if a:
        verify_silence(path, windows, fps, encoded=True)
    locked = [s["shot_id"] for s in windows if s["frames"][1] - s["frames"][0] > 1
              and len(set(hashes[s["frames"][0]:s["frames"][1]])) == 1]
    if frames > 1 and len(set(hashes)) == 1:
        raise ValueError("No picture change detected across the entire movie")
    return {"file": str(path), "sha256": digest(path), "frames": frames, "fps": fps, "size": [width, height],
            "duration_s": duration, "audio_peak_dbfs": info, "inspect_static_shots": locked,
            "inspect_holds": holds,
            "technical_check": "decoded", "creative_review": "required",
            "next": "Watch every promised action and cut. Check the mix, titles and final frame. Frame differences alone do not prove action."}


def run_audio(path, index):
    args = ["ffmpeg", "-nostdin", "-v", "info", "-xerror", *SAFE, "-i", str(local(path)),
            "-map", f"0:{index}", "-af", "volumedetect", "-f", "null", "-"]
    result = subprocess.run(args, capture_output=True, timeout=600)
    match = re.search(rb"max_volume:\s+(-?\d+(?:\.\d+)?) dB", result.stderr)
    if result.returncode or not match:
        raise ValueError("Unable to decode and measure the entire audio stream")
    return float(match[1])


def assemble(cut, output, mix=None):
    doc, action = read_cut(cut)
    root = cut.resolve().parent
    audio = doc["sound"]
    if (mix is not None) != (audio == "mix"):
        raise ValueError("Supply --mix exactly when the cut calls for a finished mix")
    if output.exists() or output.is_symlink() or output.suffix.lower() != ".mp4":
        raise ValueError("Choose a new MP4 destination")
    fps = doc["fps"]
    inputs, filters, streams = [], [], []
    checked = {}
    for i, shot in enumerate(doc["shots"]):
        relative = Path(shot["file"])
        if relative.is_absolute() or relative.drive or ".." in relative.parts:
            raise ValueError("Use media under the cut directory")
        path = (root / relative).resolve()
        if not path.is_relative_to(root):
            raise ValueError("Media outside the cut directory")
        if path not in checked:
            checked[path] = (digest(local(path)), *probe(path))
        hash_, v, a, duration = checked[path]
        start, stop = shot["source_range_s"]
        if hash_ != shot["sha256"] or stop > duration + 1e-5:
            raise ValueError(f"{shot['shot_id']}: changed take or invalid range. Recheck the actual file")
        if (v["width"], v["height"]) != (doc["width"], doc["height"]) or v.get("sample_aspect_ratio") not in ("1:1", None, "N/A") or any(d.get("rotation") for d in v.get("side_data_list", [])):
            raise ValueError("Prepare upright square-pixel takes at the intended size first. Do not silently crop")
        if v.get("color_transfer") in {"smpte2084", "arib-std-b67"}:
            raise ValueError("Finish HDR in a color-managed workflow")
        if abs(float(v.get("start_time", 0))) > 1e-4 or (audio == "original" and a and abs(float(a.get("start_time", 0))) > 1e-4):
            raise ValueError("Normalize stream origins and review synchronization before a direct cut")
        if audio == "original" and not a:
            raise ValueError("A take lacks audio. Supply a finished mix or agree on silence")
        inputs.extend([*SAFE, "-i", str(path)])
        filters.append(f"[{i}:{v['index']}]trim=start={start}:end={stop},setpts=PTS-STARTPTS,fps={fps},setsar=1,format=yuv420p[v{i}]")
        streams.append(f"[v{i}]")
        if audio == "original":
            filters.append(f"[{i}:{a['index']}]atrim=start={start}:end={stop},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{i}]")
            streams.append(f"[a{i}]")
    n = len(doc["shots"])
    original = audio == "original"
    filters.append("".join(streams) + f"concat=n={n}:v=1:a={int(original)}[v]" + ("[a]" if original else ""))
    if mix is not None:
        if digest(local(mix)) != action.get("mix_sha256"):
            raise ValueError("Check the approved mix file before assembly")
        _, a, seconds = probe(mix, audio_only=True)
        if abs(seconds - doc["frames"] / fps) > 0.04:
            raise ValueError("Match the mix length to the picture first")
        verify_silence(mix, doc["shots"], fps)
        inputs.extend([*SAFE, "-i", str(local(mix))])
        filters.append(f"[{n}:{a['index']}]asetpts=PTS-STARTPTS[a]")
    mapping = ["-map", "[v]"] + (["-an"] if audio == "silent" else ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"])
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        dest = Path(temp) / "check.mp4"
        ff(*inputs, "-filter_complex", ";".join(filters), *mapping, "-r", str(fps), "-c:v", "libx264",
           "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest))
        report = inspect_master(dest, doc["width"], doc["height"], fps, doc["frames"], audio != "silent", doc["shots"])
        with dest.open("rb") as src, output.open("xb") as target:
            shutil.copyfileobj(src, target)
    report["file"] = str(output)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    timing = sub.add_parser("rhythm")
    timing.add_argument("path", type=Path)
    timing.add_argument("--threshold", type=float, default=0.12)
    view = sub.add_parser("sample")
    view.add_argument("path", type=Path)
    view.add_argument("out", type=Path)
    view.add_argument("--start", type=float, default=0)
    view.add_argument("--end", type=float)
    view.add_argument("--count", type=int, default=10)
    build = sub.add_parser("assemble")
    build.add_argument("cut", type=Path)
    build.add_argument("output", type=Path)
    build.add_argument("--mix", type=Path)
    check = sub.add_parser("check")
    check.add_argument("path", type=Path)
    for k in ("width", "height", "frames"):
        check.add_argument("--" + k, type=int, required=True)
    check.add_argument("--fps", type=float, required=True)
    check.add_argument("--sound", choices=("present", "absent"), required=True)
    args = vars(parser.parse_args())
    command = args.pop("action")
    if command == "check":
        args["sound"] = args["sound"] == "present"
    result = {"rhythm": rhythm, "sample": sample, "assemble": assemble, "check": inspect_master}[command](**args)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, AttributeError, ArithmeticError, subprocess.SubprocessError) as exc:
        sys.exit(f"Media: {exc}")
