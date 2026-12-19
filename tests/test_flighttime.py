import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from flighttime import qt_time


class QuantumTravelTest(unittest.TestCase):
    def setUp(self):
        self.erebos = {
            "drive_speed": 629281300.0,
            "engage_speed": 190000000.0,
            "stage_one_accel_rate": 4152769.0,
            "stage_two_accel_rate": 5772488.0,
        }

    def test_long_trip_matches_guide_two_stage_profile(self):
        total, peak = qt_time(100e9, self.erebos)
        self.assertAlmostEqual(total, 301.76, places=1)
        self.assertEqual(peak, self.erebos["drive_speed"])

    def test_short_trip_ramps_stage_two_acceleration(self):
        total, peak = qt_time(30e9, self.erebos)
        self.assertAlmostEqual(total, 168.98, places=1)
        self.assertAlmostEqual(peak, 364600860, delta=1)

    def test_comparison_survives_changed_ship_display_name(self):
        ship = {"class_name": "CRUS_Starlifter_C2", "name": "Starlifter C2",
                "scm": 200, "max": 1000, "zero_to_scm": 5, "zero_to_max": 25, "max_to_zero": 30}
        drive = {"name": "Erebos", "size": 3, "drive_speed": 100000000, "engage_speed": 1000000,
                 "stage_one_accel_rate": 1000000, "stage_two_accel_rate": 2000000,
                 "spool_up_time": 5, "cooldown_time": 10}
        cache = {"schema_version": 1, "ships": {"ship": ship}, "drives": {"drive": drive},
                 "active": {"ships": ["ship"], "drives": ["drive"]}}
        with tempfile.TemporaryDirectory() as root:
            for name, value in (("data_cache.json", cache),
                                ("data_origins.json", {"schema_version": 1})):
                with open(os.path.join(root, name), "w", encoding="utf-8") as file:
                    json.dump(value, file)
            script = Path(__file__).resolve().parent.parent / "flighttime.py"
            subprocess.run([sys.executable, str(script)], cwd=root, capture_output=True, check=True)
            with open(os.path.join(root, "flighttime.json"), encoding="utf-8") as file:
                rows = json.load(file)
        self.assertEqual([(row["ship"], row["drive"]) for row in rows], [("Starlifter C2", "Erebos")])


if __name__ == "__main__":
    unittest.main()
