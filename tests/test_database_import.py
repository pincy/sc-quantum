import json
import io
import os
import tempfile
import unittest
from unittest.mock import patch

from database_import import (
    _cached_ship,
    _cached_ships,
    _cached_drives,
    _drive_record,
    _fresh_ship,
    _JsonStream,
    _ship_record,
    import_database,
    iter_database_records,
    quantum_range_gm,
    read_database_version,
)
import update_data
from data_cache import _merge, merge_import


class DatabaseImportTest(unittest.TestCase):
    def test_stream_reads_numbers_across_chunk_boundaries(self):
        source = '{"other":[-12.345e+6,0.12,1234567],"game_version":' \
                 '{"available":true,"release_version":"5.0.0","requested_p4_change_num":"42"}}'
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "database.json")
            with open(path, "w", encoding="utf-8") as file:
                file.write(source)
            for size in range(1, 21):
                with self.subTest(chunk_size=size), patch("database_import.CHUNK_SIZE", size):
                    self.assertEqual(read_database_version(path)["code"], "5.0.0-LIVE.42")
                    stream = _JsonStream(io.StringIO("-12.345e+6,"))
                    self.assertEqual(stream.read_value(), -12.345e+6)
                    self.assertEqual(stream.peek(), ",")

    def test_fresh_export_names_and_drive_class_update_provenance(self):
        ship = {"record_id": "ship", "record_name": "EntityClassDefinition.TEST_Ship",
                "english_name": "New Ship", "data": {"Components": [
                    {"_Type_": "VehicleComponentParams", "vehicleName": "@vehicle_NameTEST_Ship"},
                    {"_Type_": "SEntityComponentDefaultLoadoutParams", "loadout": {"entries": [
                        {"_Type_": "SItemPortLoadoutEntryParams", "itemPortName": "hardpoint_quantum_drive",
                         "entityClassName": "QDRV_TEST"},
                        {"_Type_": "SItemPortLoadoutEntryParams", "itemPortName": "hardpoint_quantum_tank",
                         "entityClassName": "QTNK_TEST"},
                    ]}},
                ]}}
        drive = {"record_id": "drive", "record_name": "EntityClassDefinition.QDRV_TEST",
                 "english_name": "New Drive", "item_class": "Military", "data": {"Components": [
                     {"_Type_": "SAttachableComponentParams",
                      "AttachDef": {"Type": "QuantumDrive", "Size": 1, "Grade": 1}},
                 ]}}
        tank = {"record_name": "EntityClassDefinition.QTNK_TEST", "data": {"Components": [
            {"_Type_": "SAttachableComponentParams", "AttachDef": {"Type": "QuantumFuelTank"}},
            {"_Type_": "ResourceContainer", "capacity": {"standardCargoUnits": 1}},
        ]}}
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as output:
            cache = {"schema_version": 1, "ships": {"ship": {"name": "Old Ship"}},
                     "drives": {"drive": {"name": "Old Drive", "class": "Civilian"}}}
            old_origin = {"version": "4.10", "source": "api"}
            origins = {"schema_version": 1, "ships": {"ship": {"name": old_origin}},
                       "drives": {"drive": {"name": old_origin, "class": old_origin}}}
            for name, value in (("data_cache.json", cache), ("data_origins.json", origins)):
                with open(os.path.join(root, name), "w", encoding="utf-8") as file:
                    json.dump(value, file)
            path = os.path.join(root, "database.json")
            with open(path, "w", encoding="utf-8") as file:
                json.dump({"ships": [ship], "quantum_drives": [drive], "quantum_fuel_tanks": [tank]}, file)
            import_database(path, output, root, fresh_only=True)
            merge_import(root, output, "5.0", "database")
            with open(os.path.join(output, "data_cache.json"), encoding="utf-8") as file:
                result = json.load(file)
            with open(os.path.join(output, "data_origins.json"), encoding="utf-8") as file:
                source = json.load(file)
            self.assertEqual(result["ships"]["ship"]["name"], "New Ship")
            self.assertEqual(result["ships"]["ship"]["stock_name"], "New Drive")
            self.assertEqual(result["drives"]["drive"]["class"], "Military")
            for kind, key, field in (("ships", "ship", "name"), ("ships", "ship", "stock_name"),
                                     ("drives", "drive", "name"), ("drives", "drive", "class")):
                self.assertEqual(source[kind][key][field], {"version": "5.0", "source": "database"})

    def test_fallback_names_and_unknown_classes_keep_cached_values(self):
        record = {"record_id": "ship", "record_name": "EntityClassDefinition.TEST_Ship",
                  "english_name": "TEST Ship", "data": {"Components": [
                      {"_Type_": "VehicleComponentParams", "vehicleName": "@vehicle_NameTEST_Ship"},
                  ]}}
        ship = _fresh_ship(_ship_record(record, allow_partial=True), None, None, {})
        self.assertTrue(ship["_generated_name"])
        values, origins = _merge({"name": "Better Ship"}, {"name": {"version": "4.10", "source": "api"}},
                                 {"name": ship["game_name"]}, "5.0", "database", ship["_generated_name"])
        self.assertEqual(values["name"], "Better Ship")
        self.assertEqual(origins["name"]["version"], "4.10")
        values, _ = _merge({"class": "Military"}, {}, {"class": "Unknown"}, "5.0", "database")
        self.assertEqual(values["class"], "Military")
        drive = {"record_name": "EntityClassDefinition.QDRV_TEST",
                 "description_data": [{"name": "Class", "value": "Industrial"}],
                 "data": {"Components": [{"_Type_": "SAttachableComponentParams",
                                          "AttachDef": {"Type": "QuantumDrive", "Size": 1}}]}}
        self.assertEqual(_drive_record(drive, None, allow_partial=True)["class"], "Industrial")

    def test_legacy_import_helpers_use_active_compact_cache_without_directories(self):
        with tempfile.TemporaryDirectory() as root:
            cache = {"schema_version": 1,
                     "ships": {"ship": {"class_name": "TEST_Ship", "name": "Test Ship", "price": 123},
                               "removed": {"class_name": "TEST_Removed", "name": "Removed"}},
                     "drives": {"drive": {"name": "Test Drive", "price": 45}},
                     "active": {"ships": ["ship"], "drives": ["drive"]}}
            for name, value in (("data_cache.json", cache),
                                ("data_origins.json", {"schema_version": 1})):
                with open(os.path.join(root, name), "w", encoding="utf-8") as file:
                    json.dump(value, file)
            exact, aliases, prices = _cached_ships(root)
            cached = _cached_ship("TEST_Ship", exact, aliases, prices)
            self.assertEqual(cached["uex_prices"]["purchase"][0]["price_buy"], 123)
            self.assertNotIn("test_removed", exact)
            self.assertEqual(_cached_drives(root)["drive"]["uex_prices"]["purchase"][0]["price_buy"], 45)

    def test_partial_ship_and_drive_records_can_be_merged_with_cache(self):
        ship = {"record_name": "EntityClassDefinition.TEST_Ship", "data": {"Components": [
            {"_Type_": "VehicleComponentParams"},
        ]}}
        self.assertIsNone(_ship_record(ship))
        self.assertIsNotNone(_ship_record(ship, allow_partial=True))
        drive = {"record_name": "EntityClassDefinition.QDRV_TEST", "data": {"Components": [
            {"_Type_": "SAttachableComponentParams",
             "AttachDef": {"Type": "QuantumDrive", "Size": 1}},
        ]}}
        self.assertEqual(_drive_record(drive, None, allow_partial=True)["quantum_drive"]["modes"],
                         [{"type": "normal_jump"}])

    def test_imports_quantum_tank_hardpoint(self):
        ship = {
            "record_name": "EntityClassDefinition.GAMA_Railen",
            "data": {"Components": [
                {"_Type_": "VehicleComponentParams"},
                {"_Type_": "SEntityComponentDefaultLoadoutParams", "loadout": {
                    "entries": [
                        {"_Type_": "SItemPortLoadoutEntryParams",
                         "itemPortName": "hardpoint_quantum_drive",
                         "entityClassName": "QDRV_TEST"},
                        {"_Type_": "SItemPortLoadoutEntryParams",
                         "itemPortName": "hardpoint_quantum_tank",
                         "entityClassName": "QTNK_TEST"},
                    ],
                }},
            ]},
        }
        self.assertEqual(_ship_record(ship)["tank_refs"], ["qtnk_test"])

    def test_includes_railen_without_price_but_not_other_unpriced_ships(self):
        def ship(class_name, name, price):
            return {
                "class_name": class_name,
                "game_name": name,
                "is_spaceship": True,
                "mass_total": 1,
                "quantum": {"quantum_fuel_capacity": 8.8},
                "ports": [{"equipped_item": {
                    "type": "QuantumDrive", "size": 2, "name": "Bolon",
                }}],
                "uex_prices": {"purchase": [{"price_buy": price}] if price else []},
            }

        with tempfile.TemporaryDirectory() as root:
            from data_cache import _ship, _drive
            ships = [ship("GAMA_Railen", "Gatac Railen", None),
                     ship("TEST_Priced", "Priced", 100),
                     ship("TEST_Unpriced", "Unpriced", None)]
            drive = {"name": "Bolon", "size": 2, "grade": "C", "classification_label": "Quantum Drive",
                     "quantum_drive": {"quantum_fuel_consumption_mscu_per_gm": 20,
                                       "modes": [{"drive_speed": 100000000}]}}
            excluded = [dict(drive, name="Javelin", class_name="QDRV_AEGS_S04_Javelin_SCItem"),
                        dict(drive, name="Mauler", class_name="QDRV_S04_VNCL_Mauler")]
            cache = {"schema_version": 1, "ships": {str(i): _ship(s) for i, s in enumerate(ships)},
                     "drives": {"drive": _drive(drive), **{str(i): _drive(d) for i, d in enumerate(excluded)}},
                     "active": {"ships": ["0", "1", "2"], "drives": ["drive", "0", "1"]}}
            for name, data in (("data_cache.json", cache),
                               ("data_origins.json", {"schema_version": 1})):
                with open(os.path.join(root, name), "w", encoding="utf-8") as file:
                    json.dump(data, file)
            with patch.object(update_data, "ROOT", root):
                update_data.build_combos()
            with open(os.path.join(root, "combos.json"), encoding="utf-8") as file:
                rows = json.load(file)
        self.assertEqual({row["name"] for row in rows}, {"Gatac Railen", "Priced"})
        self.assertEqual(len(rows), 2)
        railen = next(row for row in rows if row["name"] == "Gatac Railen")
        self.assertEqual(railen["rng"], 440)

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
