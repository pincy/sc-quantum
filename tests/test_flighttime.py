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


if __name__ == "__main__":
    unittest.main()
