"""Flight time simulation: undock -> QT 60 Gm -> target -> gain distance -> QT 3 Gm -> target -> gain distance -> QT 30 Gm -> target.

Inputs come from the compact game-data cache.
The assumptions are documented in README.md.
"""
import json, math, sys
from data_cache import active_records

UNDOCK_SCM_M = 5_000      # SCM after undocking
NAV_TO_QT_M = 10_000      # NAV to the quantum point
QT1_M = 60e9
QT_SHORT_M = 3e9
QT2_M = 30e9
ARRIVAL_M = 30_000        # distance to the target after the QT drop
GAIN_M = 10_000           # distance gained before the next jump (NAV, from standstill)

COMBOS = [  # (ship class_name, drive)
    ("DRAK_Corsair", "SunFire"),
    ("CRUS_Starlifter_C2", "Erebos"),
    ("ORIG_315p", "FoxFire"),
    ("DRAK_Cutlass_Black", "SunFire"),
    ("CRUS_Spirit_C1", "SunFire"),
    ("RSI_Constellation_Andromeda_GS", "SunFire"),
    ("RSI_Constellation_Aquila_GS", "SunFire"),
    ("RSI_Constellation_Phoenix", "SunFire"),
    ("RSI_Constellation_Taurus", "SunFire"),
    ("RSI_Constellation_Mk5_Centaurus", "SunFire"),
]


def accel_run(v0, v1, a):
    """Time and distance for v0 -> v1 at constant acceleration a."""
    t = (v1 - v0) / a
    return t, (v1 * v1 - v0 * v0) / (2 * a)


def move(dist, v0, vmax, a_up, a_down=None, stop=True):
    """Cover dist: accelerate, cruise if possible, optionally brake to 0."""
    t1, d1 = accel_run(v0, vmax, a_up)
    t3, d3 = accel_run(0, vmax, a_down) if stop else (0, 0)
    t3 = t3 if stop else 0
    if d1 + d3 <= dist:
        return t1 + (dist - d1 - d3) / vmax + t3
    # vmax not reached
    if not stop:
        v = math.sqrt(v0 * v0 + 2 * a_up * dist)
        return (v - v0) / a_up
    v = math.sqrt((2 * dist + v0 * v0 / a_up) / (1 / a_up + 1 / a_down))
    return (v - v0) / a_up + v / a_down


def qt_time(dist, d):
    """QT flight: ramped two-stage acceleration, with mirrored deceleration."""
    v_e, v_max = d["engage_speed"], d["drive_speed"]
    a1, a2 = d["stage_one_accel_rate"], d["stage_two_accel_rate"]
    t1, d1 = accel_run(0, v_e, a1)
    t2 = 2 * (v_max - v_e) / (a1 + a2)
    d2 = v_e * t2 + 0.5 * a1 * t2**2 + (a2 - a1) * t2**2 / 6
    accel_distance = d1 + d2
    if 2 * accel_distance <= dist:
        return 2 * (t1 + t2) + (dist - 2 * accel_distance) / v_max, v_max

    half = dist / 2
    if half <= d1:
        v = math.sqrt(2 * a1 * half)
        return 2 * v / a1, v

    target_distance = half - d1
    low, high = 0.0, t2
    for _ in range(60):
        stage_time = (low + high) / 2
        stage_distance = (
            v_e * stage_time
            + 0.5 * a1 * stage_time**2
            + (a2 - a1) * stage_time**3 / (6 * t2)
        )
        if stage_distance < target_distance:
            low = stage_time
        else:
            high = stage_time
    stage_time = (low + high) / 2
    peak_speed = v_e + a1 * stage_time + (a2 - a1) * stage_time**2 / (2 * t2)
    return 2 * (t1 + stage_time), peak_speed


def has_flight_data(s):
    sp = s.get('speed') or {}
    return all(sp.get(k) for k in ('scm', 'max', 'zero_to_scm', 'zero_to_max', 'max_to_zero'))


def has_drive_flight_data(d):
    modes = (d.get('quantum_drive') or {}).get('modes') or []
    if not modes:
        return False
    mode = modes[0]
    return (all(mode.get(k) for k in ('drive_speed', 'stage_one_accel_rate', 'stage_two_accel_rate'))
            and all(mode.get(k) is not None for k in ('engage_speed', 'spool_up_time', 'cooldown_time')))


def load(ship_key='game_name'):
    _, records = active_records('.')
    ships = {}
    for s in records['ships']:
        key = s.get(ship_key)
        if key and (has_flight_data(s) or key not in ships):
            ships.setdefault(key, s)
            if not has_flight_data(ships[key]):
                ships[key] = s
    drives = {}
    for dr in records['drives']:
        drives[dr['name']] = dr
    return ships, drives


def simulate(ship, drive):
    sp = ship['speed']
    scm, vmax = sp['scm'], sp['max']
    a_scm = scm / sp['zero_to_scm']
    a_nav = vmax / sp['zero_to_max']
    a_brk = vmax / sp['max_to_zero']
    m = drive['quantum_drive']['modes'][0]
    spool, cd = m['spool_up_time'], m['cooldown_time']

    t_scm = move(UNDOCK_SCM_M, 0, scm, a_scm, stop=False)
    # NAV starts at SCM speed
    t_nav = move(NAV_TO_QT_M, scm, vmax, a_nav, stop=False)
    t_qt1, v1 = qt_time(QT1_M, m)
    t_arr1 = move(ARRIVAL_M, 0, vmax, a_nav, a_brk)
    t_gain1 = move(GAIN_M, 0, vmax, a_nav, stop=False)
    cd_wait1 = max(0.0, cd - (t_arr1 + t_gain1))
    t_qts, vs = qt_time(QT_SHORT_M, m)
    t_arrs = move(ARRIVAL_M, 0, vmax, a_nav, a_brk)
    t_gain2 = move(GAIN_M, 0, vmax, a_nav, stop=False)
    cd_wait2 = max(0.0, cd - (t_arrs + t_gain2))
    t_qt2, v2 = qt_time(QT2_M, m)
    t_arr2 = move(ARRIVAL_M, 0, vmax, a_nav, a_brk)
    parts = dict(scm=t_scm, nav=t_nav, spool1=spool, qt1=t_qt1, arr1=t_arr1, gain1=t_gain1, cd_wait1=cd_wait1,
                 spool_s=spool, qt_s=t_qts, arr_s=t_arrs, gain2=t_gain2, cd_wait2=cd_wait2,
                 spool2=spool, qt2=t_qt2, arr2=t_arr2)
    return parts, dict(spool=spool, cd=cd, qt_speed=m['drive_speed'] / 1e6, v1=v1 / 1e6, vs=vs / 1e6, v2=v2 / 1e6,
                       scm=scm, max=vmax, a_nav=a_nav, a_brk=a_brk)


if __name__ == '__main__':
    ships, drives = load('class_name')
    rows = []
    for sn, dn in COMBOS:
        if sn not in ships:
            print('FEHLT', sn, file=sys.stderr)
            continue
        if not has_flight_data(ships[sn]):
            print('KEINE FLUGDATEN', sn, file=sys.stderr)
            continue
        if dn not in drives or not has_drive_flight_data(drives[dn]):
            print('KEINE ANTRIEBSDATEN', dn, file=sys.stderr)
            continue
        p, info = simulate(ships[sn], drives[dn])
        rows.append((ships[sn]['game_name'], dn, drives[dn]['size'], p, info, sum(p.values())))
    rows.sort(key=lambda r: r[5])
    json.dump([dict(ship=r[0], drive=r[1], size=r[2], parts=r[3], info=r[4], total=r[5]) for r in rows],
              open('flighttime.json', 'w'), indent=1)
    for r in rows:
        print(f"{r[0]:42s} {r[1]:8s} S{r[2]} total {r[5]:6.1f}s", {k: round(v, 1) for k, v in r[3].items()},
              'peak1', round(r[4]['v1']), '/', round(r[4]['qt_speed']))
