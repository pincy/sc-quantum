"""Refreshes local data after a Star Citizen patch.

Steps:
  1. Fetch all ships and quantum drives from the Star Citizen Wiki API.
     Data is downloaded into a temporary directory first; the old data is only replaced if everything succeeded.
     Alternatively, import ships, quantum drives and quantum fuel tanks from a local database.json export.
  2. Rebuild combos.json (ship x drive of matching size).
  3. Regenerate ranking.md, flighttime.json and web/data.js.
  4. Write the game version from version.json into README.md (title, contents, data sources, result heading).

Usage:  python3 update_data.py [--database [PATH] | --no-fetch]
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time, urllib.request
from data_cache import CACHE_FILE, ORIGINS_FILE, active_records, load_cache, merge_import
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
EXCLUDED_DRIVE_CLASSES = {'qdrv_s04_vncl_mauler', 'qdrv_aegs_s04_javelin_scitem'}
INCLUDE_WITHOUT_PRICE = {'gama_railen'}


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
    if include_version:
        shutil.move(f'{tmp}/version.json', f'{ROOT}/version.json')
    for name in (CACHE_FILE, ORIGINS_FILE):
        os.replace(f'{tmp}/{name}', f'{ROOT}/{name}')


def drive_ports(ports, out):
    for p in ports or []:
        item = p.get('equipped_item') or {}
        if item.get('type') == 'QuantumDrive':
            out.append(item)
        drive_ports(p.get('ports'), out)


def build_combos():
    _, records = active_records(ROOT)
    drives = []
    for d in records['drives']:
        if (not d.get('name') or 'PLACEHOLDER' in d['name'] or d['name'] in EXCLUDED_DRIVES
                or (d.get('class_name') or '').casefold() in EXCLUDED_DRIVE_CLASSES):
            continue
        drives.append(d)

    vehicles = records['ships']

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
        if (not d.get('game_name') or not stock or not d.get('is_spaceship') or not q.get('quantum_fuel_capacity')
                or require_purchase_price and not has_purchase_price(d)
                and (d.get('class_name') or '').casefold() not in INCLUDE_WITHOUT_PRICE):
            continue
        ships.setdefault(d['game_name'], dict(name=d['game_name'], size=stock[0]['size'], stock=stock[0]['name'],
                                              tank=q['quantum_fuel_capacity'], mass=d['mass_total'],
                                              ship_id=d.get('uuid')))

    rows = []
    legacy_fallback_drives = set()
    for s in ships.values():
        for d in drives:
            if d['size'] != s['size']:
                continue
            quantum_drive = d['quantum_drive']
            resource_network = d.get('resource_network')
            c = quantum_fuel_consumption_mscu_per_gm(quantum_drive, resource_network)
            if c is not None and c <= 0:
                c = None
            if c is not None and not has_explicit_quantum_fuel_consumption(quantum_drive, resource_network):
                legacy_fallback_drives.add(d['name'])
            drive_speed = quantum_drive['modes'][0].get('drive_speed')
            rows.append(dict(**s, qd=d['name'], grade=d['grade'], cls=d['classification_label'], c=c,
                             rng=quantum_range_gm(s['tank'], quantum_drive, resource_network) if c else None,
                             spd=drive_speed / 1e6 if drive_speed is not None else None,
                             stk=d['name'] == s['stock'], drive_id=d.get('uuid')))
    with open(f'{ROOT}/combos.json', 'w', encoding='utf-8') as file:
        json.dump(rows, file)
    print(f'combos.json: {len(ships)} ships, {len(drives)} drives, {len(rows)} combinations')
    if legacy_fallback_drives:
        print(
            f'warning: {len(legacy_fallback_drives)} drives lack ItemResourceDeltaConsumption '
            'QuantumFuel data; converted quantum_fuel_requirement to mSCU/Gm as a fallback'
        )


def update_readme():
    """Writes the game version from version.json into the README (idempotent)."""
    import re
    with open(f'{ROOT}/version.json', encoding='utf-8') as file:
        v = json.load(file)
    code = v['code']
    short = code.split('.')[0:3]
    short = '.'.join(short)                      # 4.10.2-LIVE
    base = short.split('-')[0]                   # 4.10.2
    date = (v.get('released_at') or '')[:10]
    path = f'{ROOT}/README.md'
    with open(path, encoding='utf-8') as file:
        text = file.read()
    subs = [
        (r'(Star Citizen )\S+(\))', rf'\g<1>{short}\g<2>', 1),
        (r'(\(currently )[^,)]+, [\d-]+(\))', rf'\g<1>{code}, {date}\g<2>', 1),
        (r'(#### Result \(seconds, )[^)]+(\))', rf'\g<1>{base}\g<2>', 1),
    ]
    for pattern, repl, count in subs:
        text, n = re.subn(pattern, repl, text, count=count)
        if not n:
            print('warning: README pattern not found:', pattern)
    with open(path, 'w', encoding='utf-8') as file:
        file.write(text)
    print('README version:', code)


def build_outputs(root, update_version=True):
    global ROOT
    old_root, old_cwd = ROOT, os.getcwd()
    try:
        ROOT = root
        os.chdir(root)
        if update_version:
            update_readme()
        build_combos()
        for script in ('build_ranking.py', 'flighttime.py', 'build_web.py'):
            print('running', script, flush=True)
            subprocess.run(
                [sys.executable, os.path.join(old_root, script)], check=True,
                stdout=subprocess.DEVNULL if script == 'flighttime.py' else None,
            )
    finally:
        ROOT = old_root
        os.chdir(old_cwd)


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

    if args.no_fetch:
        cache, _ = active_records(ROOT)
        previous, origins = load_cache(ROOT)
        if 'active' not in previous:
            with open(f'{ROOT}/{CACHE_FILE}', 'w', encoding='utf-8') as file:
                json.dump(cache, file, ensure_ascii=False)
            if not os.path.exists(f'{ROOT}/{ORIGINS_FILE}'):
                with open(f'{ROOT}/{ORIGINS_FILE}', 'w', encoding='utf-8') as file:
                    json.dump(origins, file, ensure_ascii=False)
        build_outputs(ROOT)
        return

    tmp = tempfile.mkdtemp(prefix='sc-update-', dir=ROOT)
    try:
        if args.database:
            path = os.path.abspath(args.database)
            if not os.path.isfile(path):
                raise FileNotFoundError(f'database file not found: {path}')
            version = read_database_version(path)
            import_database(path, tmp, ROOT, fresh_only=True)
            merge_import(ROOT, tmp, version['code'] if version else None, 'database')
            if version:
                with open(f'{tmp}/version.json', 'w', encoding='utf-8') as out:
                    json.dump(version, out, indent=1)
        else:
            version = fetch_all(tmp)
            merge_import(ROOT, tmp, version.get('code'), 'api')
        if version:
            print('data version:', version['code'])
        else:
            print('version.json unchanged (no usable game_version metadata in database.json)')
            shutil.copyfile(f'{ROOT}/version.json', f'{tmp}/version.json')
        shutil.copyfile(f'{ROOT}/README.md', f'{tmp}/README.md')
        os.makedirs(f'{tmp}/web')
        build_outputs(tmp, update_version=version is not None)
        swap(tmp, include_version=version is not None)
        for name in ('README.md', 'combos.json', 'ranking.md', 'flighttime.json', 'web/data.js'):
            os.replace(f'{tmp}/{name}', f'{ROOT}/{name}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
