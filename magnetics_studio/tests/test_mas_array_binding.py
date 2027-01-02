"""MAS arrays remain bound to the Studio association map."""
import unittest
from engine.mas_coil_geometry import consume_geometry


class MasArrayBindingTests(unittest.TestCase):
    def setUp(self):
        self.mapping = {
            "studio_association": {
                "format": "magnetics-studio.mas-field-association/1",
                "sections": [{"studio_layer_id": "section_1", "turn_count": 1}],
                "layers": [{"studio_layer_id": "section_1:row:1", "studio_section_id": "section_1", "turn_count": 1}],
                "turns": [{"studio_turn_id": "turn_1", "studio_layer_id": "section_1:row:1", "series_group": "sg1"}],
            },
            "sectionsDescription": [{"name": "section_1"}],
            "layersDescription": [{"name": "section_1:row:1"}],
            "turnsDescription": [{"name": "turn_1"}],
        }

    def test_matching_arrays_are_consumed(self):
        result = consume_geometry(self.mapping, [{"name": "sg1", "numberTurns": 1}])
        self.assertTrue(result["turn_conservation_ok"])
        self.assertEqual(result["turns"], 1)

    def test_renamed_turn_array_is_rejected(self):
        self.mapping["turnsDescription"][0]["name"] = "wrong_turn"
        with self.assertRaisesRegex(ValueError, "turn arrays"):
            consume_geometry(self.mapping, [{"name": "sg1", "numberTurns": 1}])


if __name__ == "__main__":
    unittest.main()
