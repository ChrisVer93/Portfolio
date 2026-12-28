"""Explicit bobbin collision guards, separate from field-region physics."""
import json
import unittest
from pathlib import Path

from engine.bobbin_cad import bobbin_plan, draft_bobbin

ROOT = Path(__file__).resolve().parents[1]


def part(part_id, anchor, z0, z1):
    return {
        "id": part_id,
        "kind": "sleeve_segment",
        "anchor_layer_id": anchor,
        "owner_layer_ids": [anchor],
        "inner_offset_m": 0.001,
        "radial_thickness_m": 0.0005,
        "z0_m": z0,
        "z1_m": z1,
    }


class BobbinCadTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / "examples" / "builder_saved_circuits_3d.json").open() as handle:
            self.project = json.load(handle)
        self.packet = draft_bobbin(self.project)
        self.anchor = self.project["layers"][0]["id"]

    def test_positive_volume_overlap_is_rejected(self):
        packet = dict(self.packet)
        packet["parts"] = [
            part("a", self.anchor, 0.020, 0.030),
            part("b", self.anchor, 0.025, 0.035),
        ]
        with self.assertRaisesRegex(ValueError, "positive-volume overlap"):
            bobbin_plan(self.project, packet)

    def test_touching_segments_are_allowed(self):
        packet = dict(self.packet)
        packet["parts"] = [
            part("a", self.anchor, 0.020, 0.030),
            part("b", self.anchor, 0.030, 0.040),
        ]
        result = bobbin_plan(self.project, packet)
        self.assertEqual(len(result["bodies"]), 2)


if __name__ == "__main__":
    unittest.main()
