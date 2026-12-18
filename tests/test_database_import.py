import json
import os
import tempfile
import unittest

from database_import import (
    _cached_ship,
    _cached_ships,
    import_database,
    iter_database_records,
    quantum_range_gm,
    read_database_version,
)


class DatabaseImportTest(unittest.TestCase):
    def test_imports_native_records_and_preserves_cached_prices(self):
        ship_id = "11111111-1111-1111-1111-111111111111"
        drive_id = "22222222-2222-2222-2222-222222222222"
        ship = {
            "record_name": "EntityClassDefinition.TEST_Ship",
            "record_id": ship_id,
            "record_tag": "Unknown",
            "data": {
                "Components": [
                    {"_Type_": "VehicleComponentParams", "vehicleName": "@vehicle_NameTEST_Ship"},
                    {
                        "_Type_": "SEntityComponentDefaultLoadoutParams",
                        "loadout": {
                            "_Type_": "SItemPortLoadoutManualParams",
                            "entries": [
                                {
                                    "_Type_": "SItemPortLoadoutEntryParams",
                                    "itemPortName": "hardpoint_quantum_drive",
                                    "entityClassName": "",
                                    "entityClassReference": "file://./qdrv_test_s01_testdrive_scitem.json",
                                },
                                {
                                    "_Type_": "SItemPortLoadoutEntryParams",
                                    "itemPortName": "hardpoint_quantum_fuel",
                                    "entityClassName": "",
                                    "entityClassReference": "file://./qtnk_test_ship.json",
                                },
                            ],
                        },
                    },
                ]
            },
        }
        drive = {
            "record_name": "EntityClassDefinition.QDRV_TEST_S01_TestDrive_SCItem",
            "record_id": drive_id,
            "data": {
                "Components": [
                    {
                        "_Type_": "SAttachableComponentParams",
                        "AttachDef": {"Type": "QuantumDrive", "Size": 1, "Grade": 2},
                    },
                    {
                        "_Type_": "ItemResourceComponentParams",
                        "states": [
                            {
                                "name": "Online",
                                "deltas": [{
                                    "_Type_": "ItemResourceDeltaConsumption",
                                    "consumption": {
                                        "_Type_": "ItemResourceDeltaAmount",
                                        "resource": "QuantumFuel",
                                        "resourceAmountPerSecond": {"microResourceUnits": 99},
                                    },
                                }],
                            },
                            {
                                "name": "Travelling",
                                "deltas": [{
                                    "_Type_": "ItemResourceDeltaConsumption",
                                    "consumption": {
                                        "_Type_": "ItemResourceDeltaAmount",
                                        "resource": "QuantumFuel",
                                        "resourceAmountPerSecond": {
                                            "_Type_": "SMicroResourceUnit",
                                            "microResourceUnits": 25,
                                        },
                                    },
                                }],
                            },
                        ],
                    },
                    {
                        "_Type_": "SCItemQuantumDriveParams",
                        "quantumFuelRequirement": 0.25,
                        "params": {
                            "driveSpeed": 100000000,
                            "cooldownTime": 10,
                            "stageOneAccelRate": 1000,
                            "stageTwoAccelRate": 2000,
                            "engageSpeed": 1500,
                            "spoolUpTime": 5,
                        },
                        "splineJumpParams": {},
                    },
                ]
            },
        }
        tank = {
            "record_name": "EntityClassDefinition.QTNK_TEST_Ship",
            "data": {
                "Components": [
                    {
                        "_Type_": "SAttachableComponentParams",
                        "AttachDef": {"Type": "QuantumFuelTank"},
                    },
                    {
                        "_Type_": "ResourceContainer",
                        "capacity": {"standardCargoUnits": 2.5},
                    },
                ]
            },
        }

        with tempfile.TemporaryDirectory() as temp:
            cache = os.path.join(temp, "cache")
            output = os.path.join(temp, "output")
            os.makedirs(os.path.join(cache, "ships"))
            os.makedirs(os.path.join(cache, "drives"))
            os.makedirs(output)
            with open(os.path.join(cache, "ships", "p1.json"), "w", encoding="utf-8") as file:
                json.dump({"data": [{
                    "class_name": "TEST_Ship",
                    "game_name": "Test Ship",
                    "is_spaceship": True,
                    "speed": {"scm": 200, "scm_to_zero": 12},
                    "uex_prices": {"purchase": [{"price_buy": 12345}], "rental": []},
                }]}, file)
            with open(os.path.join(cache, "drives", f"{drive_id}.json"), "w", encoding="utf-8") as file:
                json.dump({"data": {
                    "uuid": drive_id,
                    "name": "TestDrive",
                    "grade": "C",
                    "class": "Industrial",
                    "uex_prices": {"purchase": [{"price_buy": 678}], "rental": []},
                }}, file)
            database = os.path.join(temp, "database.json")
            with open(database, "w", encoding="utf-8") as file:
                json.dump({
                    "schema_version": 1,
                    "source": {"tool": "test"},
                    "ships": [ship],
                    "quantum_drives": [drive],
                    "quantum_fuel_tanks": [tank],
                    "flight_characteristics": [{
                        "class_name": "TEST_Ship",
                        "ifcs": {"scm_speed": 250, "max_speed": 900},
                        "calculated_times_s": {
                            "zero_to_scm": 5,
                            "zero_to_max": 15,
                            "scm_to_zero": None,
                            "max_to_zero": 20,
                        },
                    }],
                }, file)

            summary = import_database(database, output, cache)

            with open(os.path.join(output, "ships", "p1.json"), encoding="utf-8") as file:
                imported_ship = json.load(file)["data"][0]
            with open(os.path.join(output, "drives", f"{drive_id}.json"), encoding="utf-8") as file:
                imported_drive = json.load(file)["data"]

        self.assertEqual(summary, {"ships": 1, "drives": 1, "tanks": 1})
        self.assertEqual(imported_ship["game_name"], "Test Ship")
        self.assertEqual(imported_ship["quantum"]["quantum_fuel_capacity"], 2.5)
        self.assertEqual(imported_ship["quantum"]["quantum_range"], 100_000_000_000)
        self.assertEqual(imported_ship["uex_prices"]["purchase"][0]["price_buy"], 12345)
        self.assertEqual(imported_ship["speed"]["scm"], 250)
        self.assertEqual(imported_ship["speed"]["max"], 900)
        self.assertEqual(imported_ship["speed"]["zero_to_scm"], 5)
        self.assertEqual(imported_ship["speed"]["scm_to_zero"], 12)
        self.assertEqual(imported_ship["speed"]["max_to_zero"], 20)
        self.assertEqual(imported_ship["ports"][0]["equipped_item"]["name"], "TestDrive")
        self.assertEqual(imported_drive["quantum_drive"]["quantum_fuel_requirement"], 0.25)
        self.assertEqual(imported_drive["quantum_drive"]["quantum_fuel_consumption_mscu_per_gm"], 25)
        self.assertEqual(imported_drive["quantum_drive"]["modes"][0]["drive_speed"], 100000000)
        self.assertEqual(imported_drive["uex_prices"]["purchase"][0]["price_buy"], 678)

    def test_range_uses_mscu_per_gm_and_legacy_requirement_fallback(self):
        self.assertEqual(
            quantum_range_gm(4.6, {"quantum_fuel_consumption_mscu_per_gm": 20}),
            230,
        )
        self.assertEqual(
            quantum_range_gm(0.9, {"quantum_fuel_consumption_mscu_per_gm": 5}),
            180,
        )
        self.assertAlmostEqual(
            quantum_range_gm(8.1, {"quantum_fuel_requirement": 0.011881}),
            681.760794542546,
        )

    def test_api_resource_network_rate_maps_to_mscu_per_gm(self):
        quantum_drive = {"quantum_fuel_requirement": 0.011881}
        resource_network = {
            "states": [{
                "name": "Travelling",
                "deltas": [{
                    "type": "Consumption",
                    "resource": "QuantumFuel",
                    "rate": 0.000022,
                }],
            }],
        }
        self.assertAlmostEqual(
            quantum_range_gm(8.1, quantum_drive, resource_network),
            8.1 * 1000 / 22,
        )

    def test_accepts_legacy_export_without_flight_characteristics(self):
        with tempfile.TemporaryDirectory() as temp:
            database = os.path.join(temp, "database.json")
            with open(database, "w", encoding="utf-8") as file:
                json.dump({
                    "ships": [],
                    "quantum_drives": [],
                    "quantum_fuel_tanks": [],
                }, file)

            self.assertEqual(list(iter_database_records(database)), [])

    def test_reads_version_from_database_export(self):
        with tempfile.TemporaryDirectory() as temp:
            database = os.path.join(temp, "database.json")
            with open(database, "w", encoding="utf-8") as file:
                json.dump({
                    "source": {"tool": "test"},
                    "game_version": {
                        "available": True,
                        "tag": "public",
                        "release_version": "4.10.3",
                        "requested_p4_change_num": "13220821",
                        "build_date": "Wed Nov 18 2026",
                    },
                    "ships": [],
                    "quantum_drives": [],
                    "quantum_fuel_tanks": [],
                }, file)

            self.assertEqual(read_database_version(database), {
                "code": "4.10.3-LIVE.13220821",
                "channel": "live",
                "is_default": True,
                "released_at": "2026-11-18T00:00:00+00:00",
            })

    def test_cached_ship_prices_are_deduplicated_by_game_name(self):
        with tempfile.TemporaryDirectory() as temp:
            os.makedirs(os.path.join(temp, "ships"))
            price = {"price_buy": 12345, "terminal_id": 1}
            with open(os.path.join(temp, "ships", "p1.json"), "w", encoding="utf-8") as file:
                json.dump({"data": [
                    {
                        "uuid": "ship-1",
                        "class_name": "TEST_Ship",
                        "game_name": "Test Ship",
                        "uex_prices": {"purchase": [price, price], "rental": []},
                    },
                    {
                        "uuid": "ship-2",
                        "class_name": "TEST_Ship_Variant",
                        "game_name": "Test Ship",
                        "uex_prices": {"purchase": [price], "rental": []},
                    },
                ]}, file)

            exact, aliases, prices = _cached_ships(temp)
            cached = _cached_ship("TEST_Ship", exact, aliases, prices)
            self.assertEqual(prices["Test Ship"]["purchase"], [price])
            self.assertEqual(cached["uex_prices"]["purchase"], [price])


if __name__ == "__main__":
    unittest.main()
