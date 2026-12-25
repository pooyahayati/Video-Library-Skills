"""Beginner routing across the tool catalog and shot planner."""
import json
from pathlib import Path
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/video-library-skills"
sys.path.insert(0, str(SKILL / "scripts"))
import library
import planning


class ShotRoutes(unittest.TestCase):
    def test_intended_engine_with_language_variants(self):
        catalog = json.loads((SKILL / "catalog.json").read_text(encoding="utf-8-sig"))
        for query, engine in [("با بلندر پیش نمایش بده", "blender"), ("هایپر فریمز آفلاین", "hyperframes"),
                              ("با ریموشن", "remotion"), ("Remotion", "remotion"),
                              ("با FFmpeg برش بده", "ffmpeg")]:
            result = library.route(catalog, query, offline=True, budget="free")
            route = result["local_routes"][0]
            self.assertEqual(engine, route["engine"])
            self.assertIn("--offline", route["check"])
            self.assertEqual("free", route["budget"])
        self.assertFalse(library.local_routes("بدون بلندر", True, "free"))
        self.assertFalse(library.local_routes("hyperframes استفاده نکن", True, "free"))

    def test_native_constraints_survive_a_fallback(self):
        catalog = json.loads((SKILL / "catalog.json").read_text(encoding="utf-8-sig"))
        row = library.route(catalog, "بدون Remotion با هایپر فریمز بدون اینترنت و فقط رایگان")
        self.assertTrue(row["offline"])
        self.assertEqual(row["budget"], "free")
        self.assertNotIn("remotion-best-practices", [x["id"] for x in row["matches"]])
        self.assertEqual(row["local_routes"][0]["engine"], "hyperframes")
        self.assertIn("--offline", row["local_routes"][0]["check"])

    def test_graphics_and_protected_product(self):
        for requested in ("HyperFrames", "Remotion"):
            result = planning.choose(dict(need="graphics", engine=requested))
            self.assertEqual(requested.casefold(), result["route"])
        spec = dict(need="product", locks=["exact_marks", "free_only"], front_view=True,
                    engine="named-provider", cost="paid", edit_engine="ffmpeg")
        result = planning.choose(spec)
        self.assertEqual("edit", result["route"])
        self.assertEqual("ffmpeg", result["engine"])
        self.assertTrue(any("free" in p for p in result["pending"]))

    def test_rehearsal_transfer_and_overriding_verdict(self):
        spec = dict(need="staging", engine="blender", preview_approved=True, pilot_approved=True,
                    execution="local", cost="free", model_mode_verified=True, target=True)
        result = planning.choose(spec)
        self.assertNotEqual("blender", result["engine"])
        self.assertTrue(result["pending"])
        spec.update(transfer_engine="fixture", pilot_verdict="pending")
        result = planning.choose(spec)
        self.assertTrue(any("pilot" in p for p in result["pending"]))
        spec.update(pilot_verdict="accepted", offline=True, execution="hosted", upload=True)
        self.assertTrue(planning.choose(spec)["pending"])


if __name__ == "__main__":
    unittest.main()
