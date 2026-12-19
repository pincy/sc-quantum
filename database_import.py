"""Import ship, quantum-drive and quantum-fuel-tank records from database.json."""

import copy
import glob
import json
import os
import re
from datetime import datetime


REQUIRED_ARRAYS = {"ships", "quantum_drives", "quantum_fuel_tanks"}
ARRAYS = REQUIRED_ARRAYS | {"flight_characteristics"}
GRADE_LABELS = {1: "A", 2: "B", 3: "C", 4: "D"}
SHIP_NAME_OVERRIDES = {"CRUS_Starlifter_C2": "Crusader C2 Hercules Starlifter"}
PAGE_SIZE = 30
CHUNK_SIZE = 1024 * 1024
QUANTUM_FUEL_CONSUMPTION_KEY = "quantum_fuel_consumption_mscu_per_gm"


class _JsonStream:
    def __init__(self, stream):
        self.stream = stream
        self.buffer = ""
        self.position = 0
        self.eof = False
        self.decoder = json.JSONDecoder()

    def _fill(self):
        if self.position:
            self.buffer = self.buffer[self.position :]
            self.position = 0
        chunk = self.stream.read(CHUNK_SIZE)
        if not chunk:
            self.eof = True
            return False
        self.buffer += chunk
        return True

    def skip_whitespace(self):
        while True:
            while self.position < len(self.buffer) and self.buffer[self.position].isspace():
                self.position += 1
            if self.position < len(self.buffer) or not self._fill():
                return

    def peek(self):
        self.skip_whitespace()
        return self.buffer[self.position] if self.position < len(self.buffer) else ""

    def expect(self, char):
        actual = self.peek()
        if actual != char:
            raise ValueError(f"expected {char!r}, found {actual!r}")
        self.position += 1

    def read_value(self):
        self.skip_whitespace()
        if self.position < len(self.buffer) and self.buffer[self.position] in "-0123456789":
            while True:
                end = self.position
                while end < len(self.buffer) and self.buffer[end] in "0123456789+-.eE":
                    end += 1
                if end < len(self.buffer) or self.eof:
                    break
                self._fill()
        while True:
            try:
                value, end = self.decoder.raw_decode(self.buffer, self.position)
            except json.JSONDecodeError:
                if not self._fill():
                    raise
            else:
                self.position = end
                return value

    def skip_value(self):
        char = self.peek()
        if char == "{":
            self.expect("{")
            first = True
            while self.peek() != "}":
                if not first:
                    self.expect(",")
                self.read_value()
                self.expect(":")
                self.skip_value()
                first = False
            self.expect("}")
        elif char == "[":
            self.expect("[")
            first = True
            while self.peek() != "]":
                if not first:
                    self.expect(",")
                self.skip_value()
                first = False
            self.expect("]")
        else:
            self.read_value()


def iter_database_records(path):
    """Yield records from selected root arrays without loading the whole export."""
    seen = set()
    with open(path, encoding="utf-8") as source:
        stream = _JsonStream(source)
        stream.expect("{")
        first = True
        while stream.peek() != "}":
            if not first:
                stream.expect(",")
            key = stream.read_value()
            stream.expect(":")
            if key not in ARRAYS:
                stream.skip_value()
            else:
                seen.add(key)
                stream.expect("[")
                array_first = True
                while stream.peek() != "]":
                    if not array_first:
                        stream.expect(",")
                    yield key, stream.read_value()
                    array_first = False
                stream.expect("]")
            first = False
        stream.expect("}")

    missing = REQUIRED_ARRAYS - seen
    if missing:
        raise ValueError(f"database is missing required arrays: {', '.join(sorted(missing))}")


def iter_json_data_records(path):
    """Yield records from a normalized API cache page without loading the page."""
    with open(path, encoding="utf-8") as source:
        stream = _JsonStream(source)
        stream.expect("{")
        first = True
        found = False
        while stream.peek() != "}":
            if not first:
                stream.expect(",")
            key = stream.read_value()
            stream.expect(":")
            if key == "data":
                found = True
                stream.expect("[")
                array_first = True
                while stream.peek() != "]":
                    if not array_first:
                        stream.expect(",")
                    yield stream.read_value()
                    array_first = False
                stream.expect("]")
            else:
                stream.skip_value()
            first = False
        stream.expect("}")
        if not found:
            raise ValueError(f"cache file is missing data array: {path}")


def read_database_version(path):
    """Convert optional local game-build metadata to the version.json schema."""
    game_version = None
    with open(path, encoding="utf-8") as source:
        stream = _JsonStream(source)
        stream.expect("{")
        first = True
        while stream.peek() != "}":
            if not first:
                stream.expect(",")
            key = stream.read_value()
            stream.expect(":")
            if key == "game_version":
                game_version = stream.read_value()
                break
            else:
                stream.skip_value()
            first = False

    if not isinstance(game_version, dict) or not game_version.get("available"):
        return None
    release = game_version.get("release_version")
    changelist = game_version.get("requested_p4_change_num")
    if not release or not changelist:
        return None

    tag = (game_version.get("tag") or "").casefold()
    channel = "live" if tag in ("", "public") else tag
    code = f"{release}-{channel.upper()}.{changelist}"
    result = {"code": code, "channel": channel, "is_default": True}

    build_date = game_version.get("build_date")
    if build_date:
        try:
            date = datetime.strptime(build_date, "%a %b %d %Y").date()
        except ValueError:
            try:
                date = datetime.fromisoformat(build_date).date()
            except ValueError:
                date = None
        if date:
            result["released_at"] = f"{date.isoformat()}T00:00:00+00:00"
    return result


def _record_class(record):
    return record.get("record_name", "").removeprefix("EntityClassDefinition.")


def _reference_class(entry):
    reference = entry.get("entityClassReference") or entry.get("entityClassName") or ""
    if reference.startswith("file://"):
        reference = reference.rsplit("/", 1)[-1]
        if reference.endswith(".json"):
            reference = reference[:-5]
    return reference.casefold()


def _loadout_entries(value):
    if isinstance(value, dict):
        if value.get("_Type_") == "SItemPortLoadoutEntryParams":
            yield value
        for child in value.values():
            yield from _loadout_entries(child)
    elif isinstance(value, list):
        for child in value:
            yield from _loadout_entries(child)


def _ship_record(record, allow_partial=False):
    data = record.get("data") or {}
    components = data.get("Components") or []
    vehicle = next(
        (c for c in components if c.get("_Type_") == "VehicleComponentParams"),
        None,
    )
    if vehicle is None:
        return None
    loadout = next(
        (c.get("loadout") for c in components
         if c.get("_Type_") == "SEntityComponentDefaultLoadoutParams"),
        None,
    )
    if not loadout and not allow_partial:
        return None

    stock_drive = None
    tank_refs = []
    for entry in _loadout_entries(loadout):
        port = (entry.get("itemPortName") or "").casefold()
        reference = _reference_class(entry)
        if port == "hardpoint_quantum_drive":
            stock_drive = reference
        elif "quantum_fuel" in port or port == "hardpoint_quantum_tank":
            tank_refs.append(reference)
    if (not stock_drive or not tank_refs) and not allow_partial:
        return None

    return {
        "class_name": _record_class(record),
        "uuid": record.get("record_id"),
        "game_name_token": vehicle.get("vehicleName"),
        "english_name": record.get("english_name"),
        "stock_drive": stock_drive,
        "tank_refs": tank_refs,
    }


def _drive_name(class_name):
    parts = class_name.split("_")
    size_index = next((i for i, part in enumerate(parts) if re.fullmatch(r"S[1-4]", part)), None)
    if size_index is not None:
        parts = parts[size_index + 1 :]
    else:
        parts = parts[1:]
    if parts and parts[0] == "VNCL":
        parts = parts[1:]
    name = " ".join(parts).removesuffix(" SCItem").strip()
    if name.casefold() == "mauler":
        return "Mauler Quantum Drive"
    return name or class_name


def _export_name(value):
    if not isinstance(value, str):
        return None
    value = value.strip()
    if not value or value.casefold() == "unknown" or value.casefold().startswith(
            ("@", "vehicle name", "vehicle_name")):
        return None
    return value


def _drive_class(record):
    value = _export_name(record.get("item_class"))
    if value:
        return value
    for entry in record.get("description_data") or []:
        if isinstance(entry, dict) and entry.get("name") == "Class":
            return _export_name(entry.get("value"))
    return None


def _jump_mode(params, mode_type):
    if not params:
        return None
    keys = {
        "drive_speed": "driveSpeed",
        "cooldown_time": "cooldownTime",
        "stage_one_accel_rate": "stageOneAccelRate",
        "stage_two_accel_rate": "stageTwoAccelRate",
        "engage_speed": "engageSpeed",
        "spool_up_time": "spoolUpTime",
    }
    mode = {"type": mode_type}
    for target, source in keys.items():
        if source in params:
            mode[target] = params[source]
    return mode


def _quantum_fuel_consumption(components):
    resource_component = next(
        (c for c in components if c.get("_Type_") == "ItemResourceComponentParams"),
        None,
    )
    if resource_component is None:
        return None

    travelling = next(
        (s for s in resource_component.get("states") or [] if s.get("name") == "Travelling"),
        None,
    )
    if travelling is None:
        return None

    matches = [
        delta.get("consumption") or {}
        for delta in travelling.get("deltas") or []
        if delta.get("_Type_") == "ItemResourceDeltaConsumption"
        and (delta.get("consumption") or {}).get("resource") == "QuantumFuel"
    ]
    if not matches:
        return None
    if len(matches) > 1:
        raise ValueError("multiple QuantumFuel consumption entries in Travelling state")

    amount = (matches[0].get("resourceAmountPerSecond") or {}).get("microResourceUnits")
    if amount is None:
        raise ValueError("QuantumFuel consumption is missing microResourceUnits")
    return amount


def _drive_record(record, cached, allow_partial=False):
    class_name = _record_class(record)
    if "_template" in class_name.casefold():
        return None
    data = record.get("data") or {}
    components = data.get("Components") or []
    attach_def = next(
        (c.get("AttachDef") for c in components
         if c.get("_Type_") == "SAttachableComponentParams"),
        {},
    )
    if attach_def.get("Type") != "QuantumDrive":
        return None
    params = next(
        (c for c in components if c.get("_Type_") == "SCItemQuantumDriveParams"),
        {},
    )
    requirement = params.get("quantumFuelRequirement")
    fuel_consumption = _quantum_fuel_consumption(components)
    standard = _jump_mode(params.get("params"), "normal_jump")
    if not allow_partial and (not requirement or not standard or "drive_speed" not in standard):
        raise ValueError(f"incomplete quantum-drive data: {class_name}")
    standard = standard or {"type": "normal_jump"}

    result = copy.deepcopy(cached or {})
    uuid = record.get("record_id")
    result.update(
        uuid=uuid,
        class_name=class_name,
        name=_export_name(record.get("english_name")) or (cached or {}).get("name") or _drive_name(class_name),
        size=attach_def.get("Size"),
        grade=(cached or {}).get("grade") or GRADE_LABELS.get(attach_def.get("Grade"), "Unknown"),
    )
    result["class"] = _drive_class(record) or result.get("class") or "Unknown"
    result.setdefault("classification_label", "Quantum Drive")

    quantum = copy.deepcopy(result.get("quantum_drive") or {})
    for key in (
        "fuel_rate",
        "fuel_efficiency",
        "fuel_consumption_scu_per_gm",
        QUANTUM_FUEL_CONSUMPTION_KEY,
    ):
        quantum.pop(key, None)
    quantum["quantum_fuel_requirement"] = requirement
    if fuel_consumption is not None:
        quantum[QUANTUM_FUEL_CONSUMPTION_KEY] = fuel_consumption
    quantum["standard_jump"] = standard
    quantum["modes"] = [standard]
    spline = _jump_mode(params.get("splineJumpParams"), "spline_jump")
    if spline:
        quantum["spline_jump"] = spline
        quantum["modes"].append(spline)
    result["quantum_drive"] = quantum
    return result


def quantum_fuel_consumption_mscu_per_gm(quantum_drive, resource_network=None):
    """Return raw database/API consumption, or a legacy SCU/Gm equivalent."""
    consumption = quantum_drive.get(QUANTUM_FUEL_CONSUMPTION_KEY)
    if consumption is not None:
        return consumption
    resource_network = resource_network or {}
    travelling = next(
        (s for s in resource_network.get("states") or [] if s.get("name") == "Travelling"),
        None,
    )
    if travelling is not None:
        matches = [
            delta.get("rate")
            for delta in travelling.get("deltas") or []
            if delta.get("type") == "Consumption" and delta.get("resource") == "QuantumFuel"
        ]
        if len(matches) > 1:
            raise ValueError("multiple QuantumFuel consumption entries in API Travelling state")
        if matches:
            if matches[0] is None:
                raise ValueError("API QuantumFuel consumption is missing its rate")
            return matches[0] * 1_000_000
    requirement = quantum_drive.get("quantum_fuel_requirement")
    return requirement * 1000 if requirement is not None else None


def has_explicit_quantum_fuel_consumption(quantum_drive, resource_network=None):
    if quantum_drive.get(QUANTUM_FUEL_CONSUMPTION_KEY) is not None:
        return True
    resource_network = resource_network or {}
    travelling = next(
        (s for s in resource_network.get("states") or [] if s.get("name") == "Travelling"),
        None,
    )
    return travelling is not None and any(
        delta.get("type") == "Consumption" and delta.get("resource") == "QuantumFuel"
        for delta in travelling.get("deltas") or []
    )


def quantum_range_gm(tank_capacity, quantum_drive, resource_network=None):
    consumption = quantum_fuel_consumption_mscu_per_gm(quantum_drive, resource_network)
    if consumption is None or consumption <= 0:
        raise ValueError("missing positive QuantumFuel consumption for quantum drive")
    return tank_capacity * 1000 / consumption


def _tank_record(record):
    class_name = _record_class(record)
    data = record.get("data") or {}
    components = data.get("Components") or []
    attach_def = next(
        (c.get("AttachDef") for c in components
         if c.get("_Type_") == "SAttachableComponentParams"),
        {},
    )
    if attach_def.get("Type") != "QuantumFuelTank":
        return None
    capacity = sum(
        (c.get("capacity") or {}).get("standardCargoUnits", 0) or 0
        for c in components
        if c.get("_Type_") == "ResourceContainer"
    )
    if capacity <= 0:
        raise ValueError(f"missing quantum fuel capacity: {class_name}")
    return class_name.casefold(), capacity


def _has_purchase_price(ship):
    return any(
        price.get("price_buy")
        for price in ((ship.get("uex_prices") or {}).get("purchase") or [])
    )


def _cached_ships(root):
    exact = {}
    aliases = {}
    prices_by_name = {}
    seen_prices_by_name = {}
    if os.path.exists(os.path.join(root, "data_cache.json")):
        from data_cache import active_records
        _, records = active_records(root)
        sources = [records["ships"]]
    else:
        sources = (iter_json_data_records(path) for path in sorted(
            glob.glob(os.path.join(root, "ships", "p*.json"))))
    for source in sources:
        for ship in source:
            name = ship.get("game_name")
            cached_prices = ship.get("uex_prices") or {}
            if name:
                prices = prices_by_name.setdefault(name, {"purchase": [], "rental": []})
                seen = seen_prices_by_name.setdefault(name, {"purchase": set(), "rental": set()})
                for category in ("purchase", "rental"):
                    for price in cached_prices.get(category) or []:
                        key = json.dumps(price, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                        if key not in seen[category]:
                            seen[category].add(key)
                            prices[category].append(price)

            has_purchase = any(
                price.get("price_buy") for price in cached_prices.get("purchase") or []
            )
            cached = {key: value for key, value in ship.items() if key != "uex_prices"}
            cached["uex_prices"] = {"purchase": [{"price_buy": 1}] if has_purchase else []}
            class_name = (ship.get("class_name") or "").casefold()
            if class_name:
                exact.setdefault(class_name, []).append(cached)
            for tag in cached.get("port_tags") or []:
                aliases.setdefault(tag.casefold(), []).append(cached)
    return exact, aliases, prices_by_name


def _cached_drives(root):
    by_uuid = {}
    if os.path.exists(os.path.join(root, "data_cache.json")):
        from data_cache import active_records
        _, records = active_records(root)
        drives = records["drives"]
    else:
        drives = []
        for path in sorted(glob.glob(os.path.join(root, "drives", "*.json"))):
            with open(path, encoding="utf-8") as source:
                drives.append(json.load(source).get("data", {}))
    for drive in drives:
        if drive.get("uuid"):
            by_uuid[drive["uuid"].casefold()] = drive
    return by_uuid


def _best_cached(candidates):
    if not candidates:
        return None
    return max(candidates, key=lambda row: (_has_purchase_price(row), row.get("uuid", "")))


def _cached_ship(class_name, exact, aliases, prices_by_name):
    candidates = exact.get(class_name.casefold()) or aliases.get(class_name.casefold()) or []
    base = _best_cached(candidates)
    if not base:
        return {}
    result = copy.deepcopy(base)
    result["uex_prices"] = copy.deepcopy(
        prices_by_name.get(base.get("game_name"), {"purchase": [], "rental": []})
    )
    return result


def _fallback_ship_name(token, class_name):
    if class_name in SHIP_NAME_OVERRIDES:
        return SHIP_NAME_OVERRIDES[class_name]
    if token:
        name = token.removeprefix("@vehicle_Name").replace("_", " ").strip()
        if name:
            return name
    return class_name.replace("_", " ")


def _normalise_speed(cached_speed, characteristics):
    speed = copy.deepcopy(cached_speed or {})
    if not characteristics:
        return speed

    fields = {
        "scm": (characteristics.get("ifcs") or {}).get("scm_speed"),
        "max": (characteristics.get("ifcs") or {}).get("max_speed"),
        "boost_forward": (characteristics.get("ifcs") or {}).get("boost_speed_forward"),
        "boost_backward": (characteristics.get("ifcs") or {}).get("boost_speed_backward"),
    }
    times = characteristics.get("calculated_times_s") or {}
    fields.update({
        "zero_to_scm": times.get("zero_to_scm"),
        "zero_to_max": times.get("zero_to_max"),
        "scm_to_zero": times.get("scm_to_zero"),
        "max_to_zero": times.get("max_to_zero"),
    })
    speed.update({key: value for key, value in fields.items() if value is not None})
    return speed


def _normalise_ship(ship, drive, tank_capacity, exact, aliases, prices_by_name,
                    flight_characteristics):
    cached = _cached_ship(ship["class_name"], exact, aliases, prices_by_name)
    game_name = (
        _ship_export_name(ship)
        or SHIP_NAME_OVERRIDES.get(ship["class_name"])
        or cached.get("game_name")
        or _fallback_ship_name(ship.get("game_name_token"), ship["class_name"])
    )
    quantum = copy.deepcopy(cached.get("quantum") or {})
    characteristics = flight_characteristics.get(ship["class_name"].casefold())
    speed = _normalise_speed(cached.get("speed"), characteristics)
    mode = drive["quantum_drive"]["modes"][0]
    quantum.update(
        quantum_fuel_capacity=tank_capacity,
        quantum_range=quantum_range_gm(
            tank_capacity, drive["quantum_drive"], drive.get("resource_network")
        ) * 1e9,
        quantum_speed=mode["drive_speed"],
        quantum_spool_time=mode["spool_up_time"],
    )
    return {
        **cached,
        "uuid": ship["uuid"],
        "class_name": ship["class_name"],
        "game_name": game_name,
        "is_spaceship": True,
        "ports": [{
            "equipped_item": {
                "type": "QuantumDrive",
                "uuid": drive["uuid"],
                "name": drive["name"],
                "size": drive["size"],
            }
        }],
        "quantum": quantum,
        "mass_total": (characteristics or {}).get("mass_kg") or cached.get("mass_total", 0),
        "cargo_capacity": cached.get("cargo_capacity", 0),
        "speed": speed,
        "uex_prices": copy.deepcopy(cached.get("uex_prices") or {}),
    }


def _ship_export_name(ship):
    name = _export_name(ship.get("english_name"))
    generated = _fallback_ship_name(ship.get("game_name_token"), ship["class_name"])
    if name and name.casefold() == generated.casefold() and ship["class_name"] not in SHIP_NAME_OVERRIDES:
        return None
    return name


def _fresh_ship(ship, drive, tank_capacity, flight_characteristics):
    characteristics = flight_characteristics.get(ship["class_name"].casefold()) or {}
    name = _ship_export_name(ship)
    return {
        "uuid": ship["uuid"], "class_name": ship["class_name"],
        "game_name": name or _fallback_ship_name(ship.get("game_name_token"), ship["class_name"]),
        "_generated_name": not name and ship["class_name"] not in SHIP_NAME_OVERRIDES,
        "is_spaceship": True,
        "ports": [{"equipped_item": {
            "type": "QuantumDrive", "uuid": drive["uuid"],
            "name": drive["name"], "size": drive["size"],
        }}] if drive else [],
        "quantum": {"quantum_fuel_capacity": tank_capacity},
        "mass_total": characteristics.get("mass_kg"),
        "cargo_capacity": None,
        "speed": _normalise_speed(None, characteristics),
        "uex_prices": {},
    }


def import_database(database_path, output_dir, cache_root, fresh_only=False):
    """Write normalized API-compatible data files into output_dir."""
    if fresh_only:
        exact_ships, ship_aliases, cached_prices, cached_drives = {}, {}, {}, {}
    else:
        exact_ships, ship_aliases, cached_prices = _cached_ships(cache_root)
        cached_drives = _cached_drives(cache_root)
    source_ships = []
    drives = {}
    tanks = {}
    flight_characteristics = {}

    for array, record in iter_database_records(database_path):
        if array == "ships":
            ship = _ship_record(record, allow_partial=fresh_only)
            if ship:
                source_ships.append(ship)
        elif array == "quantum_drives":
            drive = _drive_record(
                record, cached_drives.get((record.get("record_id") or "").casefold()),
                allow_partial=fresh_only,
            )
            if drive:
                if fresh_only:
                    drive["_generated_name"] = not bool(_export_name(record.get("english_name")))
                drives[_record_class(record).casefold()] = drive
        elif array == "quantum_fuel_tanks":
            tank = _tank_record(record)
            if tank:
                tanks[tank[0]] = tank[1]
        elif array == "flight_characteristics":
            class_name = (record.get("class_name") or "").casefold()
            if class_name:
                flight_characteristics[class_name] = record

    missing_drive = 0
    missing_tank = 0
    ships = []
    for ship in source_ships:
        drive = drives.get(ship["stock_drive"]) if ship["stock_drive"] else None
        unresolved = [ref for ref in ship["tank_refs"] if ref not in tanks]
        if fresh_only:
            missing_drive += not bool(drive)
            missing_tank += bool(unresolved) or not ship["tank_refs"]
            tank_capacity = (
                sum(tanks[ref] for ref in ship["tank_refs"])
                if ship["tank_refs"] and not unresolved else None
            )
            ships.append(_fresh_ship(ship, drive, tank_capacity, flight_characteristics))
            continue
        if not drive:
            missing_drive += 1
            continue
        if unresolved:
            missing_tank += 1
            continue
        tank_capacity = sum(tanks[ref] for ref in ship["tank_refs"])
        if tank_capacity <= 0:
            continue
        normalized = _normalise_ship(
            ship, drive, tank_capacity, exact_ships, ship_aliases, cached_prices,
            flight_characteristics,
        )
        ships.append(normalized)

    if not drives or not tanks or not ships:
        raise ValueError(
            f"database import incomplete: {len(ships)} ships, {len(drives)} drives, {len(tanks)} tanks"
        )

    ships.sort(key=lambda ship: (ship["game_name"].casefold(), ship["class_name"].casefold()))
    os.makedirs(os.path.join(output_dir, "ships"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "drives"), exist_ok=True)
    for page, offset in enumerate(range(0, len(ships), PAGE_SIZE), 1):
        with open(os.path.join(output_dir, "ships", f"p{page}.json"), "w", encoding="utf-8") as out:
            json.dump({"data": ships[offset : offset + PAGE_SIZE]}, out, ensure_ascii=False)
    for drive in drives.values():
        with open(os.path.join(output_dir, "drives", f"{drive['uuid']}.json"), "w", encoding="utf-8") as out:
            json.dump({"data": drive}, out, ensure_ascii=False)

    unmatched_prices = sum(not _has_purchase_price(ship) for ship in ships)
    summary = f"database.json: {len(ships)} ships, {len(drives)} drives, {len(tanks)} quantum fuel tanks"
    if not fresh_only:
        summary += f"; {unmatched_prices} ships without cached purchase prices"
    print(summary)
    if missing_drive or missing_tank:
        action = "imported with missing fields" if fresh_only else "skipped"
        print(
            f"warning: {action}: {missing_drive} ships with unresolved stock drives and "
            f"{missing_tank} ships with unresolved quantum fuel tanks"
        )
    return {"ships": len(ships), "drives": len(drives), "tanks": len(tanks)}
