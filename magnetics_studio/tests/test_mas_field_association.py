"""MAS geometry keeps explicit Studio source/layer/turn association."""
import unittest
from unittest.mock import patch

from engine.mas_coil_geometry import coil_geometry


class MasAssociationTests(unittest.TestCase):
    def test_geometry_mapping_contains_source_bound_turn_identity(self):
        project = {
            "family": "e_core",
            "packing": {},
            "regions": [
                {"id": "limb_1_0", "x0": 0.0, "x1": 0.01},
                {"id": "bottom_yoke", "z1": 0.01},
                {"id": "top_yoke", "z0": 0.03},
            ],
            "windings": [{"id": "source_w1", "display_build_m": 0.002}],
        }
        turn = {
            "id": "turn_1", "layer_id": "layer_1", "source_id": "source_w1",
            "electrical_winding_id": "w1", "series_group": "sg1", "limb": 1,
            "turn_in_section": 1, "centre_m": [0.02, 0.0, 0.02],
            "limb_width_m": 0.004, "stack_depth_m": 0.006,
            "source_window_m": {"x1": 0.025, "z0": 0.015, "z1": 0.025},
            "path_offset_m": 0.001, "width_m": 0.001, "height_m": 0.001,
            "insulation_per_side_m": 0.0001, "path_length_m": 0.03, "profile": "rectangular",
            "radial_row": 0,
        }
        plan = {"project": {"regions": project["regions"], "windings": project["windings"]}, "turns": [turn]}
        functional = [{"name": "sg1", "numberTurns": 1}]
        with patch("engine.mas_coil_geometry.build", return_value={"project": plan["project"]}), patch("engine.mas_coil_geometry.turn_plan", return_value=plan):
            _, mapping = coil_geometry(project, functional)
        assoc = mapping["studio_association"]
        self.assertEqual(assoc["format"], "magnetics-studio.mas-field-association/1")
        self.assertEqual(assoc["turns"][0]["studio_turn_id"], "turn_1")
        self.assertEqual(assoc["turns"][0]["electrical_winding_id"], "w1")
        self.assertEqual(assoc["layers"][0]["turn_count"], 1)


if __name__ == "__main__":
    unittest.main()
