"""Orbit plane for Flight 16: the plane Flight 15 flew, from the catalogued orbits of its 26 Starlink V3 and of Ship 42
(Space-Track.org, objects 101358-101384), as an inclination and an Earth-fixed node at liftoff -> plane.json.

Flight 16's hazard areas are Flight 15's polygons with the same timing after launch (flt16_zones.compare), so the Earth-fixed ground
track is taken as the same. The ascending node is moved back to the Flight 15 liftoff (13 Nov 2026 22:47:36Z) with the J2 rate and
turned into an Earth longitude with the sidereal time. The catalogued elements are SGP4 means; the small offset between those and this
model's circular J2 orbit is measured on the Flight 15 model and its own fitted TLE and removed.
Only the plane of the Ship 42 set is used: its position along the orbit is about 15 min behind where the ship must have been (it would
put the ship over the Pacific at the moment of the catch), so it says nothing about the phase.
Run once (reads the Space-Track cache):  ~/.venvs/astro313/bin/python flt16_plane.py"""
import sys, json, numpy as np
from pathlib import Path
sys.path.insert(0, '/Users/mickey/.claude/skills/space-track'); sys.path.insert(0, '/Users/mickey/launch/Starship-FLT15/work')
import st
from sgp4.api import Satrec
from skyfield.api import load
import flt15_orbit as O15
ts = load.timescale(builtin=True); OUT = Path('/Users/mickey/launch/Starship-FLT16/work/plane.json')
T0_15 = np.datetime64('2026-11-13T22:47:36'); SHIP, STARLINKS = '101384', [str(i) for i in range(101358, 101384)]
def gmst(t):
    d = t.astype('datetime64[s]').astype(object); return ts.utc(d.year, d.month, d.day, d.hour, d.minute, d.second).gmst*15
def node(l1, l2, t0, rate=None):
    """(inclination, Earth-fixed node longitude at t0) in deg; rate (rad/min) is averaged with the set's own precession rate"""
    s = Satrec.twoline2rv(l1, l2); yr = 2000 + s.epochyr; te = np.datetime64(f'{yr}-01-01') + np.timedelta64(int(round((s.epochdays - 1)*86400e3)), 'ms')
    nd = s.nodedot if rate is None else 0.5*(s.nodedot + rate); dm = (te - t0)/np.timedelta64(1, 'ms')/60000
    return np.degrees(s.inclo), (np.degrees(s.nodeo - nd*dm) - gmst(t0)) % 360
if __name__ == '__main__':
    m15 = json.load(open('/Users/mickey/launch/Starship-FLT15/work/tle.json'))          # SGP4 means against the model's own elements
    i_m, n_m = node(m15['l1'], m15['l2'], np.datetime64('2026-11-13T22:45:00')); bias_i, bias_n = i_m - O15.orbit.inc, (n_m - np.degrees(O15.orbit.L0) + 180) % 360 - 180
    ship = st.gp_range(SHIP, '2026-11-13', '2026-11-20')[0]; first = st.earliest_gp_batch(STARLINKS + [SHIP], n=1, launch='2026-11-13')
    i_s, n_s = node(ship['TLE_LINE1'], ship['TLE_LINE2'], T0_15)
    q = np.array([node(first[k][0]['TLE_LINE1'], first[k][0]['TLE_LINE2'], T0_15, O15.orbit.Odot) for k in STARLINKS]); i_l, n_l = q.mean(0)
    inc = 0.5*(i_s + i_l) - bias_i; nod = 0.5*(n_s + n_l) - bias_n
    print(f'SGP4 mean - model: inc {bias_i:+.4f}, node {bias_n:+.4f} deg\nShip 42   inc {i_s:.4f} node {n_s:.3f}\nStarlinks inc {i_l:.4f} node {n_l:.3f} (n {len(q)}, scatter {q[:, 0].std():.4f}, {q[:, 1].std():.3f})')
    print(f'adopted   inc {inc:.4f} node {nod:.3f} deg E at liftoff; the Flight 14 fit used for Flight 15: {O15.orbit.inc:.4f}, {np.degrees(O15.orbit.L0) % 360:.3f}')
    json.dump(dict(inc=round(float(inc), 4), node_lon=round(float(nod), 4), source='Space-Track.org gp_history: objects 101358-101384 (2026-256), first element sets',
                   t0_flight15='2026-11-13T22:47:36Z', ship42=dict(inc=i_s, node=n_s, l1=ship['TLE_LINE1'], l2=ship['TLE_LINE2']),
                   starlinks=dict(n=len(q), inc=i_l, node=n_l, node_scatter=float(q[:, 1].std()))), open(OUT, 'w'), indent=1)
