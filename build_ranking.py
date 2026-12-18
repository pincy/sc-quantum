"""Builds ranking.md: quantum range per ship x quantum drive of matching size.

Range (Gm) = quantum tank (SCU) * 1,000 / QuantumFuel consumption (mSCU/Gm). Reads combos.json.
"""
import json

rows = json.load(open('combos.json'))
version = json.load(open('version.json'))['code'].split('.')[0:3]
version = '.'.join(version)
md = [
    f"# Star Citizen {version} – Quantum range per ship × quantum drive\n",
    "Formula: **range (Gm) = QT tank (SCU) × 1,000 / QuantumFuel consumption (mSCU/Gm)**, using the "
    "`ItemResourceDeltaConsumption` QuantumFuel value in the Travelling state. Only drives of matching size are "
    "combined. Only purchasable "
    "ships (UEX purchase price). Size and tank come from the stock loadout. ★ = stock drive.\n",
    "Sources: local ship and drive records from the Star Citizen Wiki API or `database.json`; "
    "the API resource network and database imports provide the QuantumFuel consumption rate. Placeholder "
    "drives and the Mauler drive are excluded.\n",
    "When neither source provides the raw QuantumFuel value, `quantum_fuel_requirement` is converted to "
    "mSCU/Gm as a compatibility fallback.\n",
]
for size in sorted({r['size'] for r in rows}):
    group = sorted((r for r in rows if r['size'] == size), key=lambda r: -r['rng'])
    ships = len({r['name'] for r in group})
    md.append(f"\n## Quantum drive size {size} ({ships} ships, {len(group)} combinations)\n\n"
              "| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |\n"
              "|--|--|--|--|--|--|--|--|--|")
    for i, r in enumerate(group, 1):
        star = ' ★' if r['stk'] else ''
        md.append(f"| {i} | {r['name']} | {r['qd']}{star} | {r['grade']} | {r['cls']} | {r['tank']} | "
                  f"{r['c']} | {r['rng']:.1f} | {r['spd']:.0f} |")
open('ranking.md', 'w').write("\n".join(md) + "\n")
print(len(rows), 'combinations written to ranking.md')
