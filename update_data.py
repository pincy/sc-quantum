"""Refreshes local data after a Star Citizen patch.

Steps:
  1. Fetch all ships (ships/pN.json) and all quantum drives (drives/<uuid>.json) from the Star Citizen Wiki API.
     Data is downloaded into a temporary directory first; the old data is only replaced if everything succeeded.
     Alternatively, import ships, quantum drives and quantum fuel tanks from a local database.json export.
  2. Rebuild combos.json (ship x drive of matching size).
  3. Regenerate ranking.md, flighttime.json and web/data.js.
  4. Write the game version from version.json into README.md (title, contents, data sources, result heading).

Usage:  python3 update_data.py [--database [PATH] | --no-fetch]
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time, urllib.request
from database_import import (
    has_explicit_quantum_fuel_consumption,
    import_database,
    quantum_fuel_consumption_mscu_per_gm,
    quantum_range_gm,
    read_database_version,
)

API = 'https://api.star-citizen.wiki/api'
HEADERS = {'User-Agent': 'Mozilla/5.0 (sc-quantum updater)'}
ROOT = os.path.dirname(os.path.abspath(__file__))
EXCLUDED_DRIVES = {'Mauler Quantum Drive'}


def get(url, retries=4):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception as e:
            if attempt == retries - 1:
                raise RuntimeError(f'{url}: {e}')
            time.sleep(2 * (attempt + 1))


def get_json(url):
    return json.loads(get(url))


def fetch_all(tmp):
    version = get_json(f'{API}/v2/game-versions')['data'][0]
    default = next((v for v in get_json(f'{API}/v2/game-versions')['data'] if v.get('is_default')), version)
    os.makedirs(f'{tmp}/ships')
    os.makedirs(f'{tmp}/drives')

    first = get(f'{API}/v2/vehicles?page%5Bnumber%5D=1')
    open(f'{tmp}/ships/p1.json', 'wb').write(first)
    last = json.loads(first)['meta']['last_page']
    for p in range(2, last + 1):
        print(f'ships page {p}/{last}')
        open(f'{tmp}/ships/p{p}.json', 'wb').write(get(f'{API}/v2/vehicles?page%5Bnumber%5D={p}'))

    items = get_json(f'{API}/v2/items?filter%5Btype%5D=QuantumDrive&page%5Bsize%5D=100')
    if items['meta']['last_page'] > 1:
        raise RuntimeError('more than 100 quantum drives: pagination needs to be added')
    for i, it in enumerate(items['data'], 1):
        print(f'drive {i}/{len(items["data"])}: {it["name"]}')
        open(f'{tmp}/drives/{it["uuid"]}.json', 'wb').write(get(it['link']))

    # Some drives are equipped on ships but missing from the item list: fetch them via the ship ports.
    known = set(os.listdir(f'{tmp}/drives'))
    equipped = {}
    for f in os.listdir(f'{tmp}/ships'):
        for d in json.load(open(f'{tmp}/ships/{f}'))['data']:
            found = []
            drive_ports(d.get('ports'), found)
            equipped.update({e['uuid']: e['link'] for e in found})
    for uuid, link in equipped.items():
        if f'{uuid}.json' not in known:
            print('extra drive from ship ports:', uuid)
            open(f'{tmp}/drives/{uuid}.json', 'wb').write(get(link))
    json.dump(default, open(f'{tmp}/version.json', 'w'), indent=1)
    return default


def swap(tmp, include_version=True):
    for name in ('ships', 'drives'):
        shutil.rmtree(f'{ROOT}/{name}', ignore_errors=True)
        shutil.move(f'{tmp}/{name}', f'{ROOT}/{name}')
    if include_version:
        shutil.move(f'{tmp}/version.json', f'{ROOT}/version.json')


def drive_ports(ports, out):
    for p in ports or []:
        item = p.get('equipped_item') or {}
        if item.get('type') == 'QuantumDrive':
            out.append(item)
        drive_ports(p.get('ports'), out)


def build_combos():
    drives = []
    for f in os.listdir(f'{ROOT}/drives'):
        d = json.load(open(f'{ROOT}/drives/{f}'))['data']
        if 'PLACEHOLDER' in d['name'] or d['name'] in EXCLUDED_DRIVES:
            continue
        drives.append(d)

    vehicles = []
    for f in sorted(os.listdir(f'{ROOT}/ships'), key=lambda n: int(n[1:-5])):
        vehicles.extend(json.load(open(f'{ROOT}/ships/{f}'))['data'])

    def has_purchase_price(vehicle):
        return any(p.get('price_buy') for p in (vehicle.get('uex_prices') or {}).get('purchase', []))

    require_purchase_price = any(has_purchase_price(vehicle) for vehicle in vehicles)
    if not require_purchase_price:
        print('warning: no UEX ship purchase prices available; including all quantum-capable ships')

    ships = {}
    for d in vehicles:
        stock = []
        drive_ports(d.get('ports'), stock)
        q = d.get('quantum') or {}
        if (not stock or not d.get('is_spaceship') or not q.get('quantum_fuel_capacity')
                or require_purchase_price and not has_purchase_price(d)):
            continue
        ships.setdefault(d['game_name'], dict(name=d['game_name'], size=stock[0]['size'], stock=stock[0]['name'],
                                              tank=q['quantum_fuel_capacity'], mass=d['mass_total']))

    rows = []
    legacy_fallback_drives = set()
    for s in ships.values():
        for d in drives:
            if d['size'] != s['size']:
                continue
            quantum_drive = d['quantum_drive']
            resource_network = d.get('resource_network')
            c = quantum_fuel_consumption_mscu_per_gm(quantum_drive, resource_network)
            if not c:
                raise RuntimeError(f'missing QuantumFuel consumption for drive: {d["name"]}')
            if not has_explicit_quantum_fuel_consumption(quantum_drive, resource_network):
                legacy_fallback_drives.add(d['name'])
            rows.append(dict(**s, qd=d['name'], grade=d['grade'], cls=d['classification_label'], c=c,
                             rng=quantum_range_gm(s['tank'], quantum_drive, resource_network),
                             spd=quantum_drive['modes'][0]['drive_speed'] / 1e6,
                             stk=d['name'] == s['stock']))
    json.dump(rows, open(f'{ROOT}/combos.json', 'w'))
    print(f'combos.json: {len(ships)} ships, {len(drives)} drives, {len(rows)} combinations')
    if legacy_fallback_drives:
        print(
            f'warning: {len(legacy_fallback_drives)} drives lack ItemResourceDeltaConsumption '
            'QuantumFuel data; converted quantum_fuel_requirement to mSCU/Gm as a fallback'
        )


def update_readme():
    """Writes the game version from version.json into the README (idempotent)."""
    import re
    v = json.load(open(f'{ROOT}/version.json'))
    code = v['code']
    short = code.split('.')[0:3]
    short = '.'.join(short)                      # 4.10.2-LIVE
    base = short.split('-')[0]                   # 4.10.2
    date = (v.get('released_at') or '')[:10]
    path = f'{ROOT}/README.md'
    text = open(path, encoding='utf-8').read()
    subs = [
        (r'(Star Citizen )\S+(\))', rf'\g<1>{short}\g<2>', 1),
        (r'(\(currently )[^,)]+, [\d-]+(\))', rf'\g<1>{code}, {date}\g<2>', 1),
        (r'(#### Result \(seconds, )[^)]+(\))', rf'\g<1>{base}\g<2>', 1),
    ]
    for pattern, repl, count in subs:
        text, n = re.subn(pattern, repl, text, count=count)
        if not n:
            print('warning: README pattern not found:', pattern)
    open(path, 'w', encoding='utf-8').write(text)
    print('README version:', code)


def main():
    os.chdir(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-fetch', action='store_true', help='only rebuild derived files')
    parser.add_argument(
        '--database', nargs='?', const=os.path.join(ROOT, 'database.json'), metavar='PATH',
        help='import native game data from PATH (defaults to database.json)',
    )
    args = parser.parse_args()
    if args.no_fetch and args.database:
        parser.error('--no-fetch and --database cannot be used together')

    if args.database:
        tmp = tempfile.mkdtemp(prefix='sc-update-', dir=ROOT)
        try:
            path = os.path.abspath(args.database)
            if not os.path.isfile(path):
                raise FileNotFoundError(f'database file not found: {path}')
            version = read_database_version(path)
            import_database(path, tmp, ROOT)
            if version:
                with open(f'{tmp}/version.json', 'w', encoding='utf-8') as out:
                    json.dump(version, out, indent=1)
            swap(tmp, include_version=version is not None)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if version:
            print('data version:', version['code'])
        else:
            print('version.json unchanged (no usable game_version metadata in database.json)')
    elif not args.no_fetch:
        tmp = tempfile.mkdtemp(prefix='sc-update-', dir=ROOT)
        try:
            version = fetch_all(tmp)
            swap(tmp)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        print('data version:', version['code'])
    if not args.database or version:
        update_readme()
    build_combos()
    for script in ('build_ranking.py', 'flighttime.py', 'build_web.py'):
        print('running', script)
        subprocess.run([sys.executable, script], check=True, stdout=subprocess.DEVNULL if script == 'flighttime.py' else None)


if __name__ == '__main__':
    main()
