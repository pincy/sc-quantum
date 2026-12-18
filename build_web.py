import json, os
import flighttime
from data_cache import ORIGINS_FILE, active_records, row_warnings

HDR = ["Ship", "QD size", "Quantum drive", "Grade", "mSCU/Gm", "Range Gm", "Speed Mm/s",
       "Cooldown s", "Spool s", "Cargo SCU", "SCM m/s", "Ship aUEC", "Drive aUEC", "Total aUEC",
       "Flight total s", "QT 60 Gm s", "QT 3 Gm s", "QT 30 Gm s", "Spool+wait s", "Short-range s",
       "Tank SCU", "Mass t", "Stock"]
ORIGIN = {'Civilian': 'Civ', 'Industrial': 'Ind', 'Military': 'Mil', 'Stealth': 'Sta', 'Competition': 'Com'}


def prices(d):
    up = d.get('uex_prices') or {}
    return [p['price_buy'] for p in up.get('purchase', []) if p.get('price_buy')]


drives = {}
drives_by_id = {}
_, records = active_records('.')
for d in records['drives']:
    if d.get('uuid'):
        drives_by_id[d['uuid'].casefold()] = d
    b = prices(d)
    m = d['quantum_drive']['modes'][0]
    drives[d['name']] = dict(origin=ORIGIN.get(d.get('class')), cd=m['cooldown_time'], spool=m['spool_up_time'], price=min(b) if b else None)

# Per ship name: prefer the entry with a price; price = minimum over all entries with the same name
ships = {}
ships_by_id = {}
for d in records['ships']:
    if d.get('uuid'):
        ships_by_id[d['uuid'].casefold()] = d
    b = prices(d)
    s = ships.setdefault(d['game_name'], dict(price=None, cargo=0, scm=None, priced=False))
    if b:
        s['price'] = min(b) if s['price'] is None else min(s['price'], min(b))
    scm = (d.get('speed') or {}).get('scm')
    if b and not s['priced'] or not s.get('seen'):
        s.update(cargo=d['cargo_capacity'] or 0,
                 scm=scm if scm is not None else s['scm'], priced=bool(b), seen=True)
    elif s['scm'] is None and scm is not None:
        s['scm'] = scm

raw_ships, raw_drives = flighttime.load()
rows = []
warnings = []
if os.path.exists(ORIGINS_FILE):
    with open(ORIGINS_FILE, encoding='utf-8') as file:
        origins = json.load(file)
else:
    origins = {}
for r in json.load(open('combos.json')):
    s = ships[r['name']]
    dr = drives[r['qd']]
    raw_ship = ships_by_id.get((r.get('ship_id') or '').casefold()) or raw_ships[r['name']]
    raw_drive = drives_by_id.get((r.get('drive_id') or '').casefold()) or raw_drives[r['qd']]
    if r.get('ship_id'):
        ship_prices = prices(raw_ship)
        s = dict(price=min(ship_prices) if ship_prices else None,
                 cargo=raw_ship.get('cargo_capacity'),
                 scm=(raw_ship.get('speed') or {}).get('scm'))
    if r.get('drive_id'):
        drive_prices = prices(raw_drive)
        dr = dict(origin=ORIGIN.get(raw_drive.get('class')),
                  cd=raw_drive['quantum_drive']['modes'][0]['cooldown_time'],
                  spool=raw_drive['quantum_drive']['modes'][0]['spool_up_time'],
                  price=min(drive_prices) if drive_prices else None)
    total = s['price'] + dr['price'] if s['price'] and dr['price'] else None
    grade = f"{r['grade']} - {dr['origin']}" if r['grade'] and dr['origin'] else (r['grade'] or '')
    flight = [None] * 6
    if flighttime.has_flight_data(raw_ship) and flighttime.has_drive_flight_data(raw_drive):
        p, _ = flighttime.simulate(raw_ship, raw_drive)
        spool_wait = p['spool1'] + p['spool_s'] + p['spool2'] + p['cd_wait1'] + p['cd_wait2']
        near = p['scm'] + p['nav'] + p['arr1'] + p['gain1'] + p['arr_s'] + p['gain2'] + p['arr2']
        flight = [round(sum(p.values()), 1), round(p['qt1'], 1), round(p['qt_s'], 1), round(p['qt2'], 1),
                  round(spool_wait, 1), round(near, 1)]
    rows.append([r['name'], r['size'], r['qd'], grade, r['c'],
                 round(r['rng'], 1) if r['rng'] is not None else None,
                 round(r['spd'], 1) if r['spd'] is not None else None,
                 dr['cd'], dr['spool'], s['cargo'], s['scm'], s['price'], dr['price'], total] + flight +
                [r['tank'], round(r['mass'] / 1000, 1) if r['mass'] is not None else None,
                 '\u2713' if r['stk'] else ''])
    warnings.append(row_warnings(origins, r))

version_code = origins.get('target_version') if origins else json.load(open('version.json'))['code']
VERSION = (version_code or 'unknown').split('.')[0:3]
VERSION = '.'.join(VERSION)
open('web/data.js', 'w').write('const VERSION=' + json.dumps(VERSION) + ';\nconst HEAD=' + json.dumps(HDR) + ';\nconst ROWS=' + json.dumps(rows) + ';\nconst META=' + json.dumps(warnings) + ';\n')
print(sum(1 for r in rows if r[14] is None), 'rows without flight data;', len(rows), 'rows; without ship price:', sorted({r[0] for r in rows if r[11] is None}))
