"""Exercise local discovery, reference timing, technical QA and verified assembly."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/video-library-skills/scripts"))
import local_media as media
import local_video as runtime


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_no_network_tools_for_local_study_or_offline_link(self):
        with patch.object(runtime.shutil, "which", return_value=None):
            for name in ("reference", "url", "youtube"):
                result = runtime.inspect(name, self.root, offline=True)
                self.assertFalse(result["pass"])
                self.assertFalse(result["ready_to_render"])
                self.assertNotIn("yt-dlp", result["evidence"])
                self.assertNotIn("node", result["evidence"])
                if name != "reference":
                    self.assertEqual("blocked-offline", result["status"])

    def test_missing_engine_and_browser_are_distinct(self):
        with patch.object(runtime.shutil, "which", return_value=None):
            result = runtime.inspect("hyperframes", self.root, browser_path=str(self.root / "no-chrome"))
        needs = {i["component"] for i in result["requirements_to_resolve"]}
        self.assertTrue({"browser", "hyperframes", "node"} <= needs)
        self.assertNotIn("remotion", needs)

    def test_project_install_does_not_run_scripts_or_imply_readiness(self):
        path = self.root / "node_modules/hyperframes"
        path.mkdir(parents=True)
        (path / "package.json").write_text(json.dumps({"name": "hyperframes", "version": "0.8.181",
                                                       "scripts": {"postinstall": "never-run"}}))
        with patch.object(runtime.shutil, "which", return_value=None), patch.object(runtime.subprocess, "run") as call:
            result = runtime.inspect("hyperframes", self.root)
            call.assert_not_called()
        self.assertEqual(result["evidence"]["project_packages"]["hyperframes"], "0.8.181")
        self.assertFalse(result["ready_to_render"])

    def test_unrelated_or_mismatched_engine_is_not_accepted(self):
        for name, version in (("remotion", "4.0.0"), ("@remotion/cli", "4.0.1"), ("react", "18"), ("react-dom", "18")):
            root = self.root / "node_modules" / name
            root.mkdir(parents=True)
            (root / "package.json").write_text(json.dumps({"name": name, "version": version}))
        with patch.object(runtime.shutil, "which", return_value=None):
            result = runtime.inspect("remotion", self.root)
        self.assertIn("remotion", {i["component"] for i in result["requirements_to_resolve"]})


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Native FFmpeg required")
class MediaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "my take.mp4"
        self.cut = self.root / "cut.json"
        self.out = self.root / "movie.mp4"
        media.ff("-f", "lavfi", "-i", "testsrc2=s=160x90:r=24:d=1",
                 "-f", "lavfi", "-i", "sine=frequency=370:duration=1:sample_rate=48000",
                 "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(self.file))
        self.doc = {"kind": "directed_cut", "version": 1, "width": 160, "height": 90,
                    "frames": 24, "fps": 24, "sound": "original", "shots": [
                        {"shot_id": str(i), "file": self.file.name, "sha256": media.digest(self.file),
                         "frames": [i*12, (i+1)*12], "source_range_s": span}
                        for i, span in enumerate([[.5, 1], [0, .5]])]}

    def save(self):
        self.doc["version"] = 2
        ok = {"state": "approved", "evidence": "Fixture approval for this local edit"}
        plan = {"kind": "shot_handoff", "delivery": {"fps": 24}, "assets": {}, "shots": [],
                "workflow": {"scope": "film", "decisions": dict.fromkeys(
                    ("concept", "brief", "script", "style", "cast", "environment", "board"), ok),
                    "allow": {"assemble": dict(ok, sound=self.doc["sound"], mix_sha256=media.digest(self.file))}}}
        for row in self.doc["shots"]:
            row.update(take="clip", review_key="fixture-review")
            plan["assets"]["clip"] = {"asset_role": "final_take", "file": row["file"]}
            plan["shots"].append({"shot_id": row["shot_id"], "take": "clip",
                                  "source_range_s": row["source_range_s"],
                                  "edit_range_s": [f / 24 for f in row["frames"]],
                                  "take_review": {"verdict": "accepted", "review_key": row["review_key"],
                                                  "source_range_s": row["source_range_s"], "sha256": row["sha256"]}})
        self.plan = self.root / "production.json"
        self.plan.write_text(json.dumps(plan))
        self.doc.update(plan=self.plan.name, plan_sha256=media.digest(self.plan))
        self.doc["cut_sha256"] = media.cut_digest(self.doc)
        self.cut.write_text(json.dumps(self.doc))
        return self.cut

    def test_revoked_plan_or_changed_cut_cannot_start_ffmpeg(self):
        self.save()
        self.plan.write_text("{}")
        with self.assertRaisesRegex(ValueError, "Plan changed"):
            media.assemble(self.cut, self.out)
        self.save()
        self.doc["sound"] = "silent"
        self.cut.write_text(json.dumps(self.doc))
        with self.assertRaisesRegex(ValueError, "Cut changed"):
            media.assemble(self.cut, self.out)
        self.doc["version"] = 1
        self.cut.write_text(json.dumps(self.doc))
        with self.assertRaisesRegex(ValueError, "Re-export"):
            media.assemble(self.cut, self.out)
        self.assertFalse(self.out.exists())

    def test_original_and_silent_cuts(self):
        report = media.assemble(self.save(), self.out)
        self.assertEqual(report["frames"], 24)
        self.assertEqual(report["creative_review"], "required")
        self.assertIsNotNone(report["audio_peak_dbfs"])
        with self.assertRaisesRegex(ValueError, "new MP4"):
            media.assemble(self.cut, self.out)
        self.doc["sound"] = "silent"
        path = self.root / "silent.mp4"
        self.assertIsNone(media.assemble(self.save(), path)["audio_peak_dbfs"])
        with self.assertRaisesRegex(ValueError, "Audio"):
            media.inspect_master(path, 160, 90, 24, 24, True)

    def test_finished_mix_and_study(self):
        self.doc["sound"] = "mix"
        with self.assertRaisesRegex(ValueError, "mix"):
            media.assemble(self.save(), self.out)
        media.assemble(self.cut, self.out, self.file)
        dest = self.root / "reference"
        data = media.sample(self.out, dest, .25, .75, 3)
        self.assertAlmostEqual(data["frames"][1]["target_s"], .5)
        self.assertTrue((dest / "listen.wav").is_file())
        self.assertEqual(len(list(dest.glob("*.jpg"))), 3)
        with self.assertRaises(FileExistsError):
            media.sample(self.out, dest)

    def test_reject_stale_or_outside_media(self):
        self.doc["shots"][0]["sha256"] = "old"
        with self.assertRaisesRegex(ValueError, "changed take"):
            media.assemble(self.save(), self.out)
        self.doc["shots"][0]["file"] = "../old.mp4"
        with self.assertRaisesRegex(ValueError, "under"):
            media.assemble(self.save(), self.out)
        self.assertFalse(self.out.exists())

    def test_cut_candidates_are_timed_and_threshold_is_checked(self):
        path = self.root / "contrast.mp4"
        media.ff("-f", "lavfi", "-i", "color=black:s=160x90:r=24:d=0.5",
                 "-f", "lavfi", "-i", "color=white:s=160x90:r=24:d=0.5",
                 "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0", "-c:v", "libx264", str(path))
        info = media.rhythm(path)
        self.assertEqual(info["intervals_s"], [.5, .5])
        self.assertEqual([x["s"] for x in info["candidates"]], [.5])
        with self.assertRaises(ValueError):
            media.rhythm(path, 0)
        with self.assertRaises(ValueError):
            media.rhythm(path, float("nan"))

    def test_renamed_container_is_not_a_master(self):
        disguised = self.root / "wrong.mp4"
        media.ff("-i", str(self.file), "-c", "copy", "-f", "matroska", str(disguised))
        with self.assertRaisesRegex(ValueError, "MP4 container"):
            media.inspect_master(disguised, 160, 90, 24, 24, True)

    def test_no_fake_final_video(self):
        path = self.root / "still.mp4"
        media.ff("-f", "lavfi", "-i", "color=black:s=160x90:r=24:d=1", "-c:v", "libx264", str(path))
        with self.assertRaisesRegex(ValueError, "No picture change"):
            media.inspect_master(path, 160, 90, 24, 24, False)
        with self.assertRaisesRegex(ValueError, "Duration"):
            media.inspect_master(self.file, 160, 90, 24, 36, True)
        with self.assertRaisesRegex(ValueError, "Wrong size"):
            media.inspect_master(self.file, 320, 180, 24, 24, True)


if __name__ == "__main__":
    unittest.main()
