"""Choose a per-shot route from stated needs and estimate local resources. No installation."""
import argparse
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys


ROUTES = {
    "edit": ("edit", "Keep measured footage and its timing.", "Inspect the real event and both joins."),
    "screen": ("edit", "Keep the real interface and its response.", "Read the result on a phone after the click."),
    "graphics": ("remotion", "Drive native layers from the action clock.", "Check text wrapping and the landing frame."),
    "product": ("image-to-video", "Use one verified view and stay within the visible geometry.",
                "Check the engraving, clasp and silhouette against the source."),
    "performance": ("reference-to-video", "Anchor the lead with one approved view.",
                    "Check gaze, reaction timing and identity after occlusion."),
    "staging": ("preview", "Resolve contact, geography and occlusion with simple articulated stand-ins.",
                "Check contacts, eyelines, travel and silhouettes before transfer."),
    "transfer": ("video-edit", "Use the approved motion clip and one matching target.",
                 "Compare entry, contact, occlusion and exit on the same clock."),
}
CONTROL = {
    "depth": "near/far order, occlusion and moving volumes",
    "mask": "isolate one subject or region",
    "pose": "supported skeleton and joint motion",
    "edge": "outline and straight-line stability",
    "normal": "surface orientation",
    "vectors": "screen motion in the selected renderer's convention",
}


def choose(spec):
    """Use explicit task facts. Never infer online rights, pricing or model slots."""
    kind = spec["need"]
    if kind not in ROUTES:
        raise ValueError("Choose a supported shot need")
    route, reason, check = ROUTES[kind]
    pending, controls = [], {}
    locks = spec.get("locks", [])
    engine = spec.get("engine") or None
    if isinstance(engine, str) and engine.casefold() in {"blender", "remotion", "hyperframes"}:
        engine = engine.casefold()
    if spec.get("offline") is True and spec.get("execution") == "hosted":
        pending.append("Keep the operation offline. Select a verified local engine.")
    if kind == "graphics" and engine:
        if engine in {"hyperframes", "remotion"}:
            route = engine
        else:
            route = "graphics"
            pending.append("Confirm the selected graphics engine and the operation it supports.")
    verdict = spec.get("pilot_verdict")
    accepted = verdict == "accepted" if "pilot_verdict" in spec else spec.get("pilot_approved") is True
    if "free_only" in locks and spec.get("cost") == "paid":
        pending.append("Hold paid work. Choose a verified free route within the budget.")
    if kind == "product" and (spec.get("exact_marks") is True or "exact_marks" in locks):
        route = "edit"
        reason = "Composite a moving reflection over the verified plate, masking the original marks."
        check = "Compare the protected region at entry, peak and exit against the original."
    if spec.get("pilot_verdict") in {"revise", "rejected"} or spec.get("identity_drift") is True:
        pending.append("Hold the batch. Compare the failed interval to the approved view and review a corrected pilot.")
    elif kind != "transfer" and (spec.get("pilot_required") or "pilot_verdict" in spec) and not accepted:
        pending.append("Approve the pilot before repeating this approach.")
    if kind == "product" and spec.get("hidden_view"):
        pending.append("Supply the missing view or narrow the move. Do not invent hidden details.")
    if kind == "performance" and not spec.get("identity"):
        pending.append("Request one approved hero view or limit the angle.")
    if kind == "staging":
        if spec.get("preview_approved") is True:
            route, reason, check = ROUTES["transfer"]
        else:
            pending.append("Show the motion proof. Preserve the lead sheet for final appearance.")
    if route == "video-edit":
        engine = spec.get("transfer_engine") or engine
        if engine and engine.casefold() in {"blender", "remotion", "hyperframes"}:
            pending.append("Keep the rehearsal engine separate. Confirm a transfer model and its exact mode.")
            engine = None
        if spec.get("preview_approved") is not True:
            pending.append("Approve the motion first.")
        if not accepted and not any("pilot" in item.lower() for item in pending):
            pending.append("Test and approve a single difficult pilot shot before the batch.")
        if not spec.get("target"):
            pending.append("Prepare one matching target frame, including protected facts.")
        for name in spec.get("controls", []):
            if name not in CONTROL or name not in spec.get("verified_slots", []):
                pending.append(f"Remove or verify the unsupported {name} control.")
            elif name == "pose" and spec.get("quadruped") and not spec.get("animal_pose"):
                pending.append("Verify animal topology or choose supported depth instead.")
            else:
                controls[name] = CONTROL[name]
    if route == "edit" and kind == "product":
        engine = spec.get("edit_engine") or "edit"
    if route == "image-to-video" and not spec.get("front_view"):
        pending.append("Confirm one supported opening view before image animation.")
    if route in {"image-to-video", "reference-to-video", "video-edit"}:
        if not engine and not any("transfer model" in item for item in pending):
            pending.append("Identify the exact generation engine for this shot.")
        if spec.get("execution") not in {"hosted", "local"} or spec.get("model_mode_verified") is not True:
            pending.append("Check exact model, interface, slots and raw duration before timing.")
        if spec.get("execution") == "hosted" and spec.get("offline") is not True and (
                spec.get("offline") is not False or spec.get("upload") is not True):
            pending.append("Keep files local. Resolve online access and upload scope.")
        if spec.get("cost") != "free" and not (spec.get("cost") == "paid" and spec.get("spend") is True):
            pending.append("Verify cost and permission for this operation.")
    return {"route": route, "requested_engine": spec.get("engine"), "engine": engine or
            {"preview": "blender", "edit": "edit", "remotion": "remotion"}.get(route),
            "reason": reason, "check": check, "controls": controls, "pending": pending,
            "next": pending[0] if pending else check, "permission_to_execute": False}


def resources(project, width, height, fps, seconds, *, bytes_per_frame=None, seconds_per_frame=None,
              quoted_cost=None, budget=None, gpu=True):
    """Uncompressed planning estimate or a measurement from a representative proof."""
    values = (width, height, fps, seconds, bytes_per_frame, seconds_per_frame)
    if any(type(n) not in (int, float) or not math.isfinite(n) or n <= 0
           for n in values[:4] + tuple(v for v in values[4:] if v is not None)):
        raise ValueError("Use positive finite dimensions, time, fps and sample values")
    if any(v is not None and (type(v) not in (int, float) or not math.isfinite(v) or v < 0)
           for v in (quoted_cost, budget)):
        raise ValueError("Use non-negative amounts in the same currency")
    frames = math.ceil(fps * seconds)
    size = math.ceil(frames * (bytes_per_frame or width * height * 4))
    free = shutil.disk_usage(project).free
    issues = []
    if size > free:
        issues.append("Insufficient space for this estimate. Recheck caches and other passes.")
    if budget is not None and (quoted_cost is None or quoted_cost > budget):
        issues.append("Resolve the missing or over-budget quote before spending.")
    devices = None
    if gpu and (tool := shutil.which("nvidia-smi")):
        try:
            r = subprocess.run([tool, "--query-gpu=name,memory.total,memory.free",
                                "--format=csv,noheader,nounits"], capture_output=True,
                               text=True, timeout=8, errors="replace")
            if not r.returncode and r.stdout.strip():
                devices = r.stdout.strip().splitlines()
        except (OSError, subprocess.SubprocessError):
            pass
    return {"frames": frames, "estimated_bytes": size, "free_bytes": free, "gpu_name_total_free_MiB": devices,
            "basis": "measured frame" if bytes_per_frame else "one RGBA8 sequence excluding caches and extra passes",
            "estimated_seconds": frames * seconds_per_frame if seconds_per_frame else None,
            "quote": quoted_cost, "budget": budget, "issues": issues, "ready_to_render": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    args = parser.parse_args()
    data = json.loads(args.request.read_text(encoding="utf-8-sig"))
    result = {"shots": {sid: choose(spec) for sid, spec in data["shots"].items()}}
    if "resources" in data:
        result["resources"] = resources(args.request.resolve().parent, **data["resources"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as error:
        sys.exit(f"Planning: {error}")
