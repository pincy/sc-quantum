import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

from data_cache import CACHE_FILE, ORIGINS_FILE, _drive, _merge, _price_version, active_records, merge_import, row_warnings
import update_data


class DataCacheTest(unittest.TestCase):
    def test_merge_preserves_field_versions_and_zero(self):
        old = {"max_to_zero": 30, "cargo": 5}
        origins = {
            "max_to_zero": {"version": "4.10", "source": "database"},
            "cargo": {"version": "4.10", "source": "api"},
        }
        values, provenance = _merge(old, origins, {"max_to_zero": None, "cargo": 0}, "4.11", "api")
        self.assertEqual(values, {"max_to_zero": 30, "cargo": 0})
        self.assertEqual(provenance["max_to_zero"]["version"], "4.10")
        self.assertEqual(provenance["cargo"]["version"], "4.11")
        values, provenance = _merge(values, provenance, {"max_to_zero": None}, "4.12", "database")
        self.assertEqual(provenance["max_to_zero"]["version"], "4.10")
        _, provenance = _merge(values, provenance, {"max_to_zero": 20}, "4.12", "database")
        self.assertEqual(provenance["max_to_zero"]["version"], "4.12")

    def test_warnings_propagate_only_to_dependent_columns(self):
        origins = {
            "target_version": "4.11",
            "ships": {"ship": {"max_to_zero": {"version": "4.10", "source": "database"}}},
            "drives": {"drive": {"consumption": {"version": None, "source": "legacy"}}},
        }
        warnings = row_warnings(origins, {"ship_id": "SHIP", "drive_id": "DRIVE"})
        self.assertIn("4", warnings)
        self.assertIn("5", warnings)
        self.assertIn("14", warnings)
        self.assertIn("19", warnings)
        self.assertNotIn("15", warnings)
        self.assertNotIn("10", warnings)
        self.assertIn("unknown version", warnings["5"][0])

    def test_api_price_version_and_missing_consumption_do_not_refresh_old_values(self):
        record = {"quantum_drive": {"quantum_fuel_requirement": 0.02},
                  "uex_prices": {"purchase": [{"price_buy": 100, "game_version": "4.10"}]}}
        self.assertEqual(_price_version(record), "4.10")
        fresh = _drive(record)
        values, origins = _merge(
            {"consumption": 5}, {"consumption": {"version": "4.10", "source": "database"}},
            fresh, "4.11", "api",
        )
        self.assertEqual(values["consumption"], 5)
        self.assertEqual(values["legacy_consumption"], 20)
        self.assertEqual(origins["consumption"]["version"], "4.10")

    def test_same_version_fallback_is_not_marked(self):
        origins = {"target_version": "4.10", "ships": {
            "ship": {"max_to_zero": {"version": "4.10", "source": "database"}},
        }, "drives": {}}
        self.assertNotIn("14", row_warnings(origins, {"ship_id": "ship"}))

    def test_snapshot_identity_and_legacy_provenance(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as output:
            for directory in (root, output):
                os.mkdir(os.path.join(directory, "ships"))
                os.mkdir(os.path.join(directory, "drives"))
            def ship(uuid, speed):
                return {"uuid": uuid, "class_name": uuid, "game_name": "Same Name",
                        "is_spaceship": True, "speed": speed}
            with open(os.path.join(root, "ships", "p1.json"), "w", encoding="utf-8") as file:
                json.dump({"data": [ship("one", {"max_to_zero": 10}),
                                    ship("two", {"max_to_zero": 20}),
                                    ship("removed", {"max_to_zero": 30})]}, file)
            with open(os.path.join(output, "ships", "p1.json"), "w", encoding="utf-8") as file:
                json.dump({"data": [ship("one", {"max_to_zero": None}),
                                    ship("two", {"max_to_zero": None})]}, file)
            merge_import(root, output, "4.11", "api")
            with open(os.path.join(output, CACHE_FILE), encoding="utf-8") as file:
                cache = json.load(file)
            with open(os.path.join(output, ORIGINS_FILE), encoding="utf-8") as file:
                origins = json.load(file)
            self.assertEqual(set(cache["ships"]), {"one", "two", "removed"})
            _, records = active_records(output)
            self.assertEqual({row["uuid"] for row in records["ships"]}, {"one", "two"})
            self.assertEqual(cache["ships"]["one"]["max_to_zero"], 10)
            self.assertEqual(cache["ships"]["two"]["max_to_zero"], 20)
            self.assertIsNone(origins["ships"]["one"]["max_to_zero"]["version"])

    def test_api_then_database_retains_original_field_version(self):
        def write_ship(root, speed, generated=False):
            with open(os.path.join(root, "ships", "p1.json"), "w", encoding="utf-8") as file:
                json.dump({"data": [{
                    "uuid": "ship", "class_name": "TEST_Ship", "game_name": "Test Ship",
                    "is_spaceship": True, "_generated_name": generated, "speed": speed,
                }]}, file)

        with tempfile.TemporaryDirectory() as old, tempfile.TemporaryDirectory() as first, \
                tempfile.TemporaryDirectory() as second:
            for root in (old, first, second):
                os.mkdir(os.path.join(root, "ships"))
                os.mkdir(os.path.join(root, "drives"))
            write_ship(first, {"scm": 200, "max_to_zero": 30})
            merge_import(old, first, "4.10", "api")
            write_ship(second, {"scm": 220, "max_to_zero": None}, generated=True)
            merge_import(first, second, "4.11", "database")
            with open(os.path.join(second, CACHE_FILE), encoding="utf-8") as file:
                values = json.load(file)["ships"]["ship"]
            with open(os.path.join(second, ORIGINS_FILE), encoding="utf-8") as file:
                origins = json.load(file)
            self.assertEqual((values["scm"], values["max_to_zero"]), (220, 30))
            self.assertEqual(origins["ships"]["ship"]["max_to_zero"]["version"], "4.10")
            self.assertEqual(origins["ships"]["ship"]["scm"]["version"], "4.11")
            self.assertIn("14", row_warnings(origins, {"ship_id": "ship"}))

    def test_api_update_rebuilds_web_with_cached_braking_provenance(self):
        project = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with tempfile.TemporaryDirectory() as root:
            for name in ("update_data.py", "database_import.py", "data_cache.py", "flighttime.py",
                         "build_ranking.py", "build_web.py", "README.md"):
                shutil.copyfile(os.path.join(project, name), os.path.join(root, name))
            for name in ("ships", "drives", "web"):
                os.mkdir(os.path.join(root, name))
            ship = {
                "uuid": "ship", "class_name": "TEST_Ship", "game_name": "Test Ship",
                "is_spaceship": True, "mass_total": 100, "cargo_capacity": 0,
                "quantum": {"quantum_fuel_capacity": 1},
                "speed": {"scm": 200, "max": 1000, "zero_to_scm": 5,
                          "zero_to_max": 25, "max_to_zero": 30},
                "ports": [{"equipped_item": {
                    "type": "QuantumDrive", "uuid": "drive", "name": "Test Drive", "size": 1,
                }}],
                "uex_prices": {"purchase": [{"price_buy": 100}]},
            }
            drive = {
                "uuid": "drive", "class_name": "QDRV_Test", "name": "Test Drive",
                "size": 1, "grade": "A", "class": "Civilian", "classification_label": "Quantum Drive",
                "quantum_drive": {"quantum_fuel_consumption_mscu_per_gm": 5, "modes": [{
                    "drive_speed": 100000000, "engage_speed": 1000000, "stage_one_accel_rate": 1000000,
                    "stage_two_accel_rate": 2000000, "spool_up_time": 5, "cooldown_time": 10,
                }]},
                "uex_prices": {"purchase": [{"price_buy": 10}]},
            }
            with tempfile.TemporaryDirectory() as fresh:
                os.mkdir(os.path.join(fresh, "ships"))
                os.mkdir(os.path.join(fresh, "drives"))
                with open(os.path.join(fresh, "ships", "p1.json"), "w", encoding="utf-8") as file:
                    json.dump({"data": [ship]}, file)
                with open(os.path.join(fresh, "drives", "drive.json"), "w", encoding="utf-8") as file:
                    json.dump({"data": drive}, file)
                merge_import(root, fresh, "4.10", "database")
                for name in (CACHE_FILE, ORIGINS_FILE):
                    shutil.copyfile(os.path.join(fresh, name), os.path.join(root, name))

            def fetch_snapshot(tmp):
                os.mkdir(os.path.join(tmp, "ships"))
                os.mkdir(os.path.join(tmp, "drives"))
                ship["speed"]["max_to_zero"] = None
                with open(os.path.join(tmp, "ships", "p1.json"), "w", encoding="utf-8") as file:
                    json.dump({"data": [ship]}, file)
                with open(os.path.join(tmp, "drives", "drive.json"), "w", encoding="utf-8") as file:
                    json.dump({"data": drive}, file)
                version = {"code": "4.11-LIVE.123", "released_at": "2027-01-01"}
                with open(os.path.join(tmp, "version.json"), "w", encoding="utf-8") as file:
                    json.dump(version, file)
                return version

            cwd = os.getcwd()
            try:
                with patch.object(update_data, "ROOT", root), patch.object(update_data, "fetch_all", fetch_snapshot), \
                        patch.object(sys, "argv", ["update_data.py"]):
                    update_data.main()
            finally:
                os.chdir(cwd)
            with open(os.path.join(root, "web", "data.js"), encoding="utf-8") as file:
                text = file.read()
            rows = json.loads(text.split("const ROWS=", 1)[1].split(";", 1)[0])
            metadata = json.loads(text.split("const META=", 1)[1].split(";", 1)[0])
            self.assertIsNotNone(rows[0][14])
            self.assertIn("ship.max_to_zero: 4.10 (database)", metadata[0]["14"])
            self.assertNotIn("15", metadata[0])
            self.assertFalse(os.path.exists(os.path.join(root, "ships", "p1.json")))
            self.assertFalse(os.path.exists(os.path.join(root, "drives", "drive.json")))
            os.rmdir(os.path.join(root, "ships"))
            os.rmdir(os.path.join(root, "drives"))
            try:
                with patch.object(update_data, "ROOT", root), \
                        patch.object(sys, "argv", ["update_data.py", "--no-fetch"]):
                    update_data.main()
            finally:
                os.chdir(cwd)
            with open(os.path.join(root, "web", "data.js"), encoding="utf-8") as file:
                self.assertEqual(file.read(), text)

    def test_old_cache_migrates_active_snapshot_and_missing_snapshot_fails(self):
        with tempfile.TemporaryDirectory() as root:
            cache = {"schema_version": 1, "ships": {"one": {"name": "One"}, "removed": {}},
                     "drives": {"drive": {"name": "Drive"}}}
            origins = {"schema_version": 1, "ships": {}, "drives": {}}
            for name, value in ((CACHE_FILE, cache), (ORIGINS_FILE, origins)):
                with open(os.path.join(root, name), "w", encoding="utf-8") as file:
                    json.dump(value, file)
            with self.assertRaisesRegex(ValueError, "no active snapshot"):
                active_records(root)
            for kind, data in (("ships", [{"uuid": "one"}]), ("drives", {"uuid": "drive"})):
                os.mkdir(os.path.join(root, kind))
                with open(os.path.join(root, kind, "p1.json"), "w", encoding="utf-8") as file:
                    json.dump({"data": data}, file)
            migrated, records = active_records(root)
            self.assertEqual(migrated["active"]["ships"], ["one"])
            self.assertEqual([ship["uuid"] for ship in records["ships"]], ["one"])


if __name__ == "__main__":
    unittest.main()
