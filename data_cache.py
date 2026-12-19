"""Compact, versioned ship and drive cache used by both import paths."""

import glob
import json
import os

from database_import import has_explicit_quantum_fuel_consumption, quantum_fuel_consumption_mscu_per_gm

CACHE_FILE = "data_cache.json"
ORIGINS_FILE = "data_origins.json"
SPEED_FIELDS = ("scm", "max", "boost_forward", "boost_backward", "zero_to_scm",
                "zero_to_max", "scm_to_zero", "max_to_zero")
MODE_FIELDS = ("drive_speed", "cooldown_time", "stage_one_accel_rate",
               "stage_two_accel_rate", "engage_speed", "spool_up_time")


def _stock(ports):
    for port in ports or []:
        item = port.get("equipped_item") or {}
        if item.get("type") == "QuantumDrive":
            return item
        item = _stock(port.get("ports"))
        if item:
            return item
    return {}


def _price(record):
    prices = [p.get("price_buy") for p in ((record.get("uex_prices") or {}).get("purchase") or [])
              if p.get("price_buy") is not None and p.get("price_buy") > 0]
    return min(prices) if prices else None


def _price_version(record):
    prices = [p for p in ((record.get("uex_prices") or {}).get("purchase") or [])
              if p.get("price_buy") is not None and p.get("price_buy") > 0]
    return min(prices, key=lambda p: p["price_buy"]).get("game_version") if prices else None


def _ship(record):
    speed = record.get("speed") or {}
    stock = _stock(record.get("ports"))
    result = {
        "class_name": record.get("class_name"), "name": record.get("game_name"),
        "is_spaceship": record.get("is_spaceship"),
        "tank": (record.get("quantum") or {}).get("quantum_fuel_capacity"),
        "stock_uuid": stock.get("uuid"), "stock_name": stock.get("name"),
        "stock_size": stock.get("size"), "mass": record.get("mass_total"),
        "cargo": record.get("cargo_capacity"), "price": _price(record),
    }
    result.update({key: speed.get(key) for key in SPEED_FIELDS})
    return result


def _drive(record):
    quantum = record.get("quantum_drive") or {}
    modes = quantum.get("modes") or []
    mode = modes[0] if modes else quantum.get("standard_jump") or {}
    consumption = quantum_fuel_consumption_mscu_per_gm(quantum, record.get("resource_network"))
    explicit = has_explicit_quantum_fuel_consumption(quantum, record.get("resource_network"))
    result = {
        "class_name": record.get("class_name"), "name": record.get("name"),
        "size": record.get("size"), "grade": record.get("grade"),
        "class": record.get("class"), "classification_label": record.get("classification_label"),
        "price": _price(record),
        "consumption": consumption if explicit else None,
        "legacy_consumption": None if explicit else consumption,
    }
    result.update({key: mode.get(key) for key in MODE_FIELDS})
    return result


def _records(root, kind):
    paths = sorted(glob.glob(os.path.join(root, kind, "*.json")))
    for path in paths:
        with open(path, encoding="utf-8") as file:
            data = json.load(file).get("data")
        for item in data if isinstance(data, list) else [data]:
            if item and item.get("uuid"):
                yield item


def _read(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def load_cache(root):
    path = os.path.join(root, CACHE_FILE)
    if os.path.exists(path):
        cache = _read(path, {})
        origins = _read(os.path.join(root, ORIGINS_FILE), {})
        if cache.get("schema_version") != 1 or origins.get("schema_version") != 1:
            raise ValueError("unsupported or missing cache provenance schema")
        return cache, origins
    cache = {"schema_version": 1, "ships": {}, "drives": {}}
    origins = {"schema_version": 1, "ships": {}, "drives": {}}
    for kind, convert in (("ships", _ship), ("drives", _drive)):
        for record in _records(root, kind):
            key = record["uuid"].casefold()
            fields = {k: v for k, v in convert(record).items() if v is not None}
            cache[kind][key] = fields
            origins[kind][key] = {k: {"version": None, "source": "legacy"} for k in fields}
    return cache, origins


def active_records(root):
    """Return API-shaped records for the current snapshot from the compact cache."""
    cache, _ = load_cache(root)
    active = cache.get("active")
    if active is None:
        active = {kind: sorted({record["uuid"].casefold() for record in _records(root, kind)})
                  for kind in ("ships", "drives")}
        if not all(active.values()):
            raise ValueError("cache has no active snapshot; reimport data or restore legacy files")
        cache["active"] = active
    records = {}
    for kind, convert in (("ships", _ship_record), ("drives", _drive_record)):
        if kind not in active or any(key not in cache.get(kind, {}) for key in active[kind]):
            raise ValueError(f"invalid active {kind} snapshot in cache")
        records[kind] = [convert(key, cache[kind][key]) for key in active[kind]]
    records["ships"].sort(key=lambda s: ((s.get("game_name") or "").casefold(),
                                          (s.get("class_name") or "").casefold(), s["uuid"]))
    records["drives"].sort(key=lambda d: d["uuid"])
    return cache, records


def _merge(old, old_origins, fresh, version, source, generated_name=False):
    values, origins = dict(old), dict(old_origins)
    for field in values:
        origins.setdefault(field, {"version": None, "source": "unknown"})
    if fresh.get("stock_uuid") and values.get("stock_uuid") and (
            fresh["stock_uuid"].casefold() != values["stock_uuid"].casefold()):
        for field in ("stock_name", "stock_size"):
            values.pop(field, None)
            origins.pop(field, None)
    for field, value in fresh.items():
        if value is None or value == "":
            continue
        if values.get(field) and (value == "Unknown" or
                                  generated_name and field in ("name", "stock_name")):
            continue
        values[field] = value
        origins[field] = {"version": version, "source": source}
    return values, origins


def merge_import(root, output, version, source):
    """Merge a fresh snapshot and write the compact cache and field origins."""
    cache, origins = load_cache(root)
    new_cache = {"schema_version": 1, "ships": dict(cache.get("ships", {})),
                 "drives": dict(cache.get("drives", {}))}
    new_origins = {"schema_version": 1, "target_version": version,
                   "ships": dict(origins.get("ships", {})), "drives": dict(origins.get("drives", {}))}
    active = {"ships": set(), "drives": set()}
    for kind, convert in (("drives", _drive), ("ships", _ship)):
        for record in _records(output, kind):
            key = record["uuid"].casefold()
            if key in active[kind]:
                raise ValueError(f"duplicate {kind} UUID: {key}")
            active[kind].add(key)
            old = cache.get(kind, {}).get(key, {})
            old_origins = origins.get(kind, {}).get(key, {})
            values, provenance = _merge(
                old, old_origins, convert(record), version, source,
                record.get("_generated_name", False),
            )
            price_version = _price_version(record) if source == "api" else None
            if price_version and provenance.get("price"):
                provenance["price"]["version"] = price_version
            new_cache[kind][key], new_origins[kind][key] = values, provenance
    absent = len(set(cache.get("ships", {})) - active["ships"])
    if absent:
        print(f"cache: {absent} ships absent from the current snapshot; retained but not displayed")

    drives = new_cache["drives"]
    for key in active["ships"]:
        values = new_cache["ships"][key]
        drive = drives.get((values.get("stock_uuid") or "").casefold())
        if drive and drive.get("name"):
            values["stock_name"] = drive["name"]
            new_origins["ships"][key]["stock_name"] = new_origins["drives"][
                values["stock_uuid"].casefold()
            ].get("name", {"version": None, "source": "unknown"})

    for key in active["drives"]:
        values = new_cache["drives"][key]
        if values.get("consumption") is None and values.get("legacy_consumption") is not None:
            new_origins["drives"][key]["consumption"] = new_origins["drives"][key].get(
                "legacy_consumption", {"version": None, "source": "unknown"})
    new_cache["active"] = {kind: sorted(keys) for kind, keys in active.items()}
    _write(os.path.join(output, CACHE_FILE), new_cache)
    _write(os.path.join(output, ORIGINS_FILE), new_origins)


def _write(path, value):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(value, file, ensure_ascii=False)


def _prices(value):
    return {"purchase": [{"price_buy": value}] if value is not None else [], "rental": []}


def _ship_record(key, v):
    return {
        "uuid": key, "class_name": v.get("class_name"), "game_name": v.get("name"),
        "is_spaceship": v.get("is_spaceship"),
        "quantum": {"quantum_fuel_capacity": v.get("tank")},
        "ports": [{"equipped_item": {"type": "QuantumDrive", "uuid": v.get("stock_uuid"),
                                     "name": v.get("stock_name"), "size": v.get("stock_size")}}]
                 if v.get("stock_uuid") or v.get("stock_name") else [],
        "mass_total": v.get("mass"), "cargo_capacity": v.get("cargo"),
        "speed": {field: v.get(field) for field in SPEED_FIELDS},
        "uex_prices": _prices(v.get("price")),
    }


def _drive_record(key, v):
    mode = {field: v.get(field) for field in MODE_FIELDS}
    return {
        "uuid": key, "class_name": v.get("class_name"), "name": v.get("name"),
        "size": v.get("size"), "grade": v.get("grade"), "class": v.get("class"),
        "classification_label": v.get("classification_label"),
        "quantum_drive": {"quantum_fuel_consumption_mscu_per_gm": v.get("consumption")
                          if v.get("consumption") is not None else v.get("legacy_consumption"),
                          "modes": [mode]},
        "uex_prices": _prices(v.get("price")),
    }


def row_warnings(origins, row):
    """Return stale or unknown source fields for each affected web column."""
    target = origins.get("target_version")
    ship = origins.get("ships", {}).get((row.get("ship_id") or "").casefold(), {})
    drive = origins.get("drives", {}).get((row.get("drive_id") or "").casefold(), {})
    ship_motion = ("scm", "max", "zero_to_scm", "zero_to_max", "max_to_zero")
    qt = ("drive_speed", "engage_speed", "stage_one_accel_rate", "stage_two_accel_rate")
    dependencies = {
        0: (("ship", ("name",)),), 1: (("ship", ("stock_size",)),),
        2: (("drive", ("name",)),), 3: (("drive", ("grade", "class")),),
        4: (("drive", ("consumption",)),),
        5: (("ship", ("tank",)), ("drive", ("consumption",))),
        6: (("drive", ("drive_speed",)),), 7: (("drive", ("cooldown_time",)),),
        8: (("drive", ("spool_up_time",)),), 9: (("ship", ("cargo",)),),
        10: (("ship", ("scm",)),), 11: (("ship", ("price",)),),
        12: (("drive", ("price",)),),
        13: (("ship", ("price",)), ("drive", ("price",))),
        14: (("ship", ship_motion), ("drive", qt + ("spool_up_time", "cooldown_time"))),
        15: (("drive", qt),), 16: (("drive", qt),), 17: (("drive", qt),),
        18: (("ship", ship_motion), ("drive", ("spool_up_time", "cooldown_time"))),
        19: (("ship", ship_motion),), 20: (("ship", ("tank",)),),
        21: (("ship", ("mass",)),), 22: (("ship", ("stock_uuid",)),),
    }
    warnings = {}
    for column, groups in dependencies.items():
        entries = []
        for kind, fields in groups:
            metadata = ship if kind == "ship" else drive
            for field in fields:
                origin = metadata.get(field)
                if origin and (not target or not origin.get("version") or origin["version"] != target):
                    entries.append(f"{kind}.{field}: {origin.get('version') or 'unknown version'}"
                                   f" ({origin.get('source') or 'unknown source'})")
        if entries:
            warnings[str(column)] = entries
    return warnings
