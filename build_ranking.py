"""Builds ranking.md: quantum range per ship x quantum drive of matching size.

Range (Gm) = quantum tank (SCU) * 1,000 / QuantumFuel consumption (mSCU/Gm). Reads combos.json.
"""
import json
import os

from data_cache import ORIGINS_FILE

with open('combos.json', encoding='utf-8') as file:
    rows = json.load(file)
if os.path.exists(ORIGINS_FILE):
    with open(ORIGINS_FILE, encoding='utf-8') as file:
        version_code = json.load(file).get('target_version')
else:
    with open('version.json', encoding='utf-8') as file:
        version_code = json.load(file)['code']
version = (version_code or 'unknown').split('.')[0:3]
version = '.'.join(version)
md = [
    f"# Star Citizen {version} – Quantum range per ship × quantum drive\n",
    "Formula: **range (Gm) = QT tank (SCU) × 1,000 / QuantumFuel consumption (mSCU/Gm)**, using the "
    "`ItemResourceDeltaConsumption` QuantumFuel value in the Travelling state. Only drives of matching size are "
    "combined. Ships require a cached UEX purchase price, except for the Gatac Railen. "
    "Size and tank come from the stock loadout. ★ = stock drive.\n",
    "Sources: local ship and drive records from the Star Citizen Wiki API or `database.json`; "
    "the API resource network and database imports provide the QuantumFuel consumption rate. Placeholder "
    "drives and the Mauler drive are excluded.\n",
    "When neither source provides the raw QuantumFuel value, `quantum_fuel_requirement` is converted to "
    "mSCU/Gm as a compatibility fallback.\n",
]
for size in sorted({r['size'] for r in rows}):
    group = sorted((r for r in rows if r['size'] == size),
                   key=lambda r: (r['rng'] is None, -(r['rng'] or 0)))
    ships = len({r['name'] for r in group})
    md.append(f"\n## Quantum drive size {size} ({ships} ships, {len(group)} combinations)\n\n"
              "| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |\n"
              "|--|--|--|--|--|--|--|--|--|")
    for i, r in enumerate(group, 1):
        star = ' ★' if r['stk'] else ''
        consumption = r['c'] if r['c'] is not None else ''
        distance = f"{r['rng']:.1f}" if r['rng'] is not None else ''
        speed = f"{r['spd']:.0f}" if r['spd'] is not None else ''
        md.append(f"| {i} | {r['name']} | {r['qd']}{star} | {r['grade'] or ''} | {r['cls'] or ''} | {r['tank']} | "
                  f"{consumption} | {distance} | {speed} |")
with open('ranking.md', 'w', encoding='utf-8') as file:
    file.write("\n".join(md) + "\n")
print(len(rows), 'combinations written to ranking.md')
