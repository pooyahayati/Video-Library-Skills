"""Exercise route selection without a model, user media or network."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/video-library-skills/scripts"))
import planning


class Planning(unittest.TestCase):
    def test_select_minimum_route(self):
        for need, method in [("screen", "edit"), ("performance", "reference-to-video"),
                             ("product", "image-to-video"), ("staging", "preview")]:
            result = planning.choose({"need": need})
            self.assertEqual(result["route"], method)
            self.assertFalse(result["permission_to_execute"])
        self.assertIn("missing view", planning.choose({"need": "product", "hidden_view": True})["next"])
        self.assertEqual(planning.choose({"need": "graphics", "engine": "hyperframes"})["engine"], "hyperframes")

    def test_evidence_for_controls_and_spend(self):
        request = dict(need="staging", preview_approved=True, transfer_engine="test-adapter", controls=["depth", "pose", "mask"],
                       verified_slots=["depth", "pose"], quadruped=True, execution="hosted", offline=True,
                       model_mode_verified=True, cost="paid", target=True)
        result = planning.choose(request)
        self.assertEqual(result["route"], "video-edit")
        self.assertEqual(list(result["controls"]), ["depth"])
        self.assertEqual(len(result["pending"]), 5)
        request.update(controls=["depth"], execution="local", cost="free", pilot_approved=True)
        self.assertEqual(planning.choose(request)["pending"], [])

    def test_exact_marks_and_failed_face_pilot(self):
        product = planning.choose(dict(need="product", exact_marks=True))
        self.assertEqual(product["route"], "edit")
        self.assertEqual(product["pending"], [])
        self.assertEqual(planning.choose(dict(need="product", locks=["exact_marks"]))["route"], "edit")
        self.assertIn("Hold paid", planning.choose(dict(need="screen", locks=["free_only"], cost="paid"))["next"])
        face = planning.choose(dict(need="performance", identity=True, identity_drift=True,
                                    pilot_approved=True, cost="free", model_mode_verified=True, execution="local"))
        self.assertIn("Hold the batch", face["next"])

    def test_resources(self):
        result = planning.resources(Path.cwd(), 1080, 1920, 24, 36, gpu=False, quoted_cost=3, budget=0)
        self.assertEqual(result["frames"], 864)
        self.assertEqual(result["estimated_bytes"], 864 * 1080 * 1920 * 4)
        self.assertTrue(result["issues"])
        self.assertIsNone(result["estimated_seconds"])
        self.assertIsNone(result["gpu_name_total_free_MiB"])
        sample = planning.resources(Path.cwd(), 100, 100, 30, 2, bytes_per_frame=1024, seconds_per_frame=.2, gpu=False)
        self.assertEqual((sample["estimated_seconds"], sample["estimated_bytes"]), (12, 61440))
        with self.assertRaises(ValueError):
            planning.resources(Path.cwd(), 100, 120, 25, -2)
