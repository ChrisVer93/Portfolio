"""Source-bound lead/inter-turn connection metadata guards."""
import json
import unittest
from pathlib import Path

from engine.turn_ports import connection_plan, draft_connections

ROOT = Path(__file__).resolve().parents[1]


class TurnConnectionTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / "examples" / "builder_saved_circuits_3d.json").open() as handle:
            self.project = json.load(handle)
        self.draft = draft_connections(self.project)
        self.first = self.draft["anchors"][0]
        self.second = next(t for t in self.draft["anchors"] if t["id"] != self.first["id"])

    def test_lead_and_inter_turn_connections_validate(self):
        packet = dict(self.draft)
        packet["connections"] = [
            {
                "from_turn_id": self.first["id"],
                "from_terminal": "left",
                "to_turn_id": None,
                "to_terminal": "external",
                "kind": "lead",
                "wire_length_m": 0.005,
            },
            {
                "from_turn_id": self.first["id"],
                "from_terminal": "right",
                "to_turn_id": self.second["id"],
                "to_terminal": "left",
                "kind": "inter_turn",
                "wire_length_m": 0.001,
            },
        ]
        result = connection_plan(self.project, packet)
        self.assertEqual(len(result["connections"]), 2)
        self.assertEqual(result["connections"][0]["to_turn_id"], None)

    def test_connection_endpoint_cannot_be_consumed_twice(self):
        packet = dict(self.draft)
        packet["connections"] = [
            {
                "from_turn_id": self.first["id"],
                "from_terminal": "left",
                "to_turn_id": None,
                "to_terminal": "external",
                "kind": "lead",
                "wire_length_m": 0.005,
            },
            {
                "from_turn_id": self.first["id"],
                "from_terminal": "left",
                "to_turn_id": None,
                "to_terminal": "external",
                "kind": "lead",
                "wire_length_m": 0.006,
            },
        ]
        with self.assertRaisesRegex(ValueError, "already consumed"):
            connection_plan(self.project, packet)


if __name__ == "__main__":
    unittest.main()
