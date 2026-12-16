"""Hazard areas for the Flight 16 page and maps: the notices in ../navwarning parsed into polygons, with their published daily
windows (HHMM UTC). Launch window 20 Dec 2026 21:00-22:15Z; backup days 21, 22 Dec and 4-7 Jan.

  NAVAREA IV 2021/26 A, B   launch, Gulf of America and Yucatan Channel; B = high-risk area,    2100-2255Z from 20 Dec
                            the Super Heavy return (LNM 60396 gives the same two polygons)
  LNM 60401                 ship catch: Laguna Madre, Padre Island and the Gulf off Starbase    1923-2229Z from 21 Dec
  HYDROPAC 3710/26          eastern Indian Ocean, no-insertion contingency                      2108-2330Z from 20 Dec
  HYDROPAC 3711/26          North Pacific, Midway Islands: early Hawaii, orbits 2-3             2345-0316Z from 20 Dec
  NAVAREA XIV 358/26        South Pacific west of Chile: mid-mission, orbits 7-8                0627-0952Z from 21 Dec
  LNM 59523                 North Pacific, Micronesia to north-east of Hawaii: late Hawaii,     2032-0316Z from 20 Dec
                            the pass after the Starbase pass (orbit 16) and the next one
  NOTAM B4288/26 C2, C3     STAND-IN: Flight 15's entry corridor over Mexico, its window moved with the launch time (2056-0014Z ->
                            1911-2229Z). No Flight 16 notice for Mexico was out on 16 Dec 2026 (Flight 15's came a day before launch)

Every window opens at the same time after the opening of the launch window as its Flight 15 counterpart (compare(), below)."""
import re, numpy as np
from pathlib import Path
from shapely.geometry import Polygon, LineString, Point

ROOT = Path('/Users/mickey/launch/Starship-FLT16'); NAV = ROOT/'navwarning'
T0_OPEN16, T0_CLOSE16 = 21*3600, 22*3600 + 15*60            # launch window 21:00Z to 22:15Z
SHIFT15 = 105                                               # min: Flight 15's window opened at 22:45Z, Flight 16's opens at 21:00Z

_PAIR = re.compile(r'(\d{2}-\d{2}(?:[.-]\d{2})?[NS])[\s,]+(\d{2,3}-\d{2}(?:[.-]\d{2})?[EW])')
def _dm(tok):
    """'24-58.00S' (deg-min) -> -24.9667, '25-56-00N' (deg-min-sec, Coast Guard) -> 25.9333, '09-09N' -> 9.15"""
    d, mi, sec, h = re.fullmatch(r'(\d{2,3})-(\d{2}(?:\.\d+)?)(?:-(\d{2}))?([NSEW])', tok).groups()
    v = int(d) + float(mi)/60 + int(sec or 0)/3600; return -v if h in 'SW' else v
def _area(name, sub, chunk, **kw):
    pts = [(_dm(lo), _dm(la)) for la, lo in _PAIR.findall(chunk)]; assert len(pts) > 3, name
    lons = np.array([p[0] for p in pts]); wrap = bool(lons.max() - lons.min() > 180)
    if wrap: pts = [(x % 360, y) for x, y in pts]                                       # keep the ring continuous in 0..360
    if pts[0] != pts[-1]: pts.append(pts[0])
    p = Polygon(pts); assert p.is_valid, name
    return dict(name=name + (f' {sub}' if sub else ''), sub=sub, poly=p, pts=pts, wrap=wrap, **kw)

def read_nga(path):
    """NGA and NAVAREA XIV text: date-time group, name, window, area(s)"""
    txt = Path(path).read_text(); lines = txt.splitlines(); issued, name = lines[0].strip(), lines[1].strip().rstrip('.')
    m = re.search(r'(\d{4})Z TO (\d{4})Z\s+DAILY', txt) or re.search(r'BETWEEN (\d{4}) UTC AND (\d{4}) UTC', txt); t0, t1 = m.groups()
    body = re.split(r'BOUND(?:ED)? BY', txt, maxsplit=1)[1]
    parts = re.split(r'\n\s+([A-Z])\.\s+', '\n' + body) if 'AREAS BOUND BY' in txt else [None, None, body]
    return [_area(name, s, c, t0=t0, t1=t1, issued=issued, file=Path(path).name) for s, c in zip(parts[1::2], parts[2::2])]
def read_lnm(path):
    """Coast Guard Local Notice to Mariners: free text; '20/2100Z Dec 26 to 20/2255Z Dec 26' windows or 'HST (2032-0316 UTC)'"""
    txt = Path(path).read_text(); name = 'LNM ' + Path(path).name.split('-')[1]
    m = re.search(r'\d{2}/(\d{4})Z \w+ \d{2} to \d{2}/(\d{4})Z', txt) or re.search(r'\((\d{4})-(\d{4}) UTC\)', txt); t0, t1 = m.groups()
    body = re.split(r'Primary and backup', txt)[0]; parts = re.split(r'\n([A-Z])\.\s+', body)
    if len(parts) == 1: parts = [None, None, body]
    if len(parts) == 3: parts[1] = None                                                 # a single lettered area needs no suffix
    return [_area(name, s, c, t0=t0, t1=t1, issued='', file=Path(path).name) for s, c in zip(parts[1::2], parts[2::2])]
def read_notam15(path):
    """Flight 15's ICAO NOTAM for Mexico (areas 'AREA-xx:' of DDMMN DDDMMW points), its daily window moved by SHIFT15"""
    txt = Path(path).read_text(); num = txt.split()[0]; w = re.search(r'D\)\s*DLY (\d{4})-(\d{4})', txt).groups()
    t0, t1 = (f'{q//60:02d}{q%60:02d}' for q in (((int(x[:2])*60 + int(x[2:]) - SHIFT15) % 1440) for x in w))
    parts = re.split(r'AREA-(\w+):', txt.split('E)', 1)[1].split('F)', 1)[0]); out = []
    for s, c in zip(parts[1::2], parts[2::2]):
        c = re.sub(r'(\d{2})(\d{2})([NS])\s+(\d{3})(\d{2})([EW])', r'\1-\2\3 \4-\5\6', c)
        out.append(_area(f'NOTAM {num}', s, c, t0=t0, t1=t1, issued='', file='flight15-standin/' + Path(path).name))
    return out

AREAS = {a['name']: a for f, fn in [('NAVAREA-IV-2021-26', read_nga), ('HYDROPAC-3710-26', read_nga), ('HYDROPAC-3711-26', read_nga), ('NAVAREA-XIV-358-26', read_nga),
                                    ('LNM-59523', read_lnm), ('LNM-60396', read_lnm), ('LNM-60401', read_lnm), ('flight15-standin/B4288-26', read_notam15)] for a in fn(NAV/f)}
# key: (notice, days from the launch date to the window's opening, published dates)
BACKUP = 'alternate 21, 22 Dec, 4-7 Jan'
KEYS = {'launchA': ('NAVAREA IV 2021/26 A', 0, f'20 Dec, {BACKUP}'), 'launchB': ('NAVAREA IV 2021/26 B', 0, f'20 Dec, {BACKUP}'),
        'indian': ('HYDROPAC 3710/26', 0, 'daily 20-22 Dec, 4-7 Jan'), 'npac1': ('HYDROPAC 3711/26', 0, 'daily 20-22 Dec, 4-7 Jan'),
        'chile': ('NAVAREA XIV 358/26', 1, 'daily 21 Dec-8 Jan'),
        'late': ('LNM 59523', 1, 'daily 20 Dec-8 Jan'),                   # the 20 Dec opening (20:32Z) precedes the launch window: a 20 Dec launch uses 21 Dec
        'catch': ('LNM 60401', 1, '21, 22, 23 Dec, 5-8 Jan'),
        'mexC2': ('NOTAM B4288/26 C2', 1, 'Flight 15 corridor, re-timed'), 'mexC3': ('NOTAM B4288/26 C3', 1, 'Flight 15 corridor, re-timed')}
ZD = {k: dict(AREAS[n], day=d, dates=s) for k, (n, d, s) in KEYS.items()}          # ift14_fit-compatible zone dicts (poly, pts, wrap)
STANDIN = {'mexC2', 'mexC3'}

def contains(z, lon, lat):
    p = Point(lon, lat); return bool(z['poly'].contains(p) or (z['wrap'] and z['poly'].contains(Point(lon % 360, lat))))
def crossings(z, met, lon, lat):
    """[(met_in, met_out), ...] intervals of a sampled track inside the area"""
    inside = np.array([contains(z, x, y) for x, y in zip(lon, lat)]); idx = np.where(inside)[0]
    return [] if len(idx) == 0 else [(float(met[g[0]]), float(met[g[-1]])) for g in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1)]
def centerline(z, step=0.5):
    """(lon, lat) mid-points of north-south cuts through the area, west to east"""
    x0, _, x1, _ = z['poly'].bounds; pts = []
    for lon in np.arange(x0 + step, x1, step):
        cut = z['poly'].intersection(LineString([(lon, -89), (lon, 89)]))
        if not cut.is_empty: pts.append((((lon + 180) % 360) - 180, 0.5*(cut.bounds[1] + cut.bounds[3])))
    return np.array(pts)
def window_met(z):
    """the window as MET offsets (s) for a launch on 20 Dec: (open, close) for T0 21:00Z, (open, close) for T0 22:15Z"""
    a = int(z['t0'][:2])*3600 + int(z['t0'][2:])*60; b = int(z['t1'][:2])*3600 + int(z['t1'][2:])*60
    if b < a: b += 86400
    a += z['day']*86400; b += z['day']*86400
    return (a - T0_OPEN16, b - T0_OPEN16), (a - T0_CLOSE16, b - T0_CLOSE16)

SUN, DANGER, WARN, OK, VIOLET, CYAN, GREY = '#ffd54f', '#ff5252', '#ffb84f', '#7ad97a', '#c792ea', '#4fc3f7', '#9fb3c8'
ZONES = []
def add(key, role, label, color, desc):
    z = ZD[key]; pts = [(float(x), float(y)) for x, y in z['pts']]
    if z['wrap']: pts = [(((x + 180) % 360) - 180, y) for x, y in pts]          # back to -180..180; the page re-wraps edge by edge
    lon = np.array([p[0] for p in pts]); lat = np.array([p[1] for p in pts])
    ul = np.where(lon < 0, lon + 360, lon) if z['wrap'] else lon
    cen = [float(((ul[:-1].mean() + 180) % 360) - 180), float(lat[:-1].mean())]
    ZONES.append(dict(key=key, id=z['name'] + (' (Flight 15)' if key in STANDIN else ''), role=role, label=label, color=color, t0=z['t0'], t1=z['t1'], dates=z['dates'], issued=z['issued'],
                      ring=[[round(x, 4), round(y, 4)] for x, y in pts], centroid=[round(cen[0], 3), round(cen[1], 3)], desc=desc, published=key not in STANDIN))
add('launchA', 'launch', 'Launch · Gulf', SUN, 'Launch hazard area A, Gulf of America, Yucatán Channel and the Caribbean south of Cuba (NAVAREA IV 2021/26, 15 Dec 2026; LNM 60396)')
add('launchB', 'launch', 'Launch · area B', SUN, 'Launch hazard area B off Starbase, the high-risk area of LNM 60396 and the Super Heavy return (NAVAREA IV 2021/26, 15 Dec 2026)')
add('indian', 'contingency', 'Indian Ocean · no insertion', DANGER, 'Suborbital contingency: no insertion burn, splashdown from the SECO coast (HYDROPAC 3710/26, 15 Dec 2026)')
add('npac1', 'contingency', 'N Pacific · early Hawaii', WARN, 'Early-mission contingency: deorbit on orbit 2 (the window also covers orbit 3), splashdown north of Hawaii (HYDROPAC 3711/26, 15 Dec 2026)')
add('chile', 'contingency', 'S Pacific · W of Chile', OK, 'Mid-mission contingency: deorbit on orbit 7 (the window also covers orbit 8), landing several hundred km west of Chile (NAVAREA XIV 358/26, 15 Dec 2026)')
add('late', 'contingency', 'N Pacific · late Hawaii', VIOLET, 'Late-mission contingency on orbit 16, the pass after the Starbase pass: entry from Micronesia to a splashdown north-east of Hawaii (Coast Guard LNM 59523; its daily window runs on to the close of the early-Hawaii window)')
add('mexC2', 'entry', 'Flight 15 corridor · Mexico C2', GREY, 'Stand-in, not a Flight 16 notice: the ship entry corridor published for Flight 15 (NOTAM B4288/26, area C2), from the Pacific off Baja California across Sonora, its window moved with the launch time')
add('mexC3', 'entry', 'Flight 15 corridor · Mexico C3', GREY, 'Stand-in, not a Flight 16 notice: the ship entry corridor published for Flight 15 (NOTAM B4288/26, area C3), across Chihuahua and Coahuila to the Rio Grande north-west of Laredo, its window moved with the launch time')
add('catch', 'landing', 'Ship catch · Starbase', CYAN, 'Ship return: Laguna Madre, Padre Island and the Gulf off Starbase for the final approach and catch at Tower 2; also the alternate splashdown area (Coast Guard LNM 60401)')

def compare():
    """Flight 16 against Flight 15: shared area of the polygons and the windows after the opening of each launch window"""
    import sys; sys.path.insert(0, '/Users/mickey/launch/Starship-FLT15/work'); import flt15_zones as Z15
    for k in KEYS:
        if k in STANDIN: continue
        a, b = ZD[k]['poly'], Z15.ZD[k]['poly']; (o, c), _ = window_met(ZD[k]); (o5, c5), _ = Z15.window_met(Z15.ZD[k]); h = lambda s: f'{int(s)//3600}:{int(s)%3600//60:02d}'
        print(f'{k:8s} {ZD[k]["name"]:21s} overlap {a.intersection(b).area/a.union(b).area*100:6.2f} %  only in F16 {a.difference(b).area:6.2f} deg2, only in F15 {b.difference(a).area:6.2f} deg2  window T+{h(o)}-{h(c)} (Flight 15 T+{h(o5)}-{h(c5)})')
    for s in 'AB':
        o = 'B' if s == 'A' else 'A'          # the two notices letter the areas the other way round
        p, q = AREAS[f'NAVAREA IV 2021/26 {s}']['poly'], AREAS[f'LNM 60396 {o}']['poly']; print(f'NAVAREA IV 2021/26 {s} = LNM 60396 {o}: {p.equals(q)} ({p.symmetric_difference(q).area:.4f} deg2)')

if __name__ == '__main__':
    def fmt(s): s = int(round(s)); return f'T+{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}'
    for z in ZONES:
        (a, b), _ = window_met(ZD[z['key']])
        print(f"{z['key']:8s} {z['id']:30s} {z['t0']}-{z['t1']}Z {z['dates']:40s} 21:00Z launch {fmt(a)}..{fmt(b)}  {len(z['ring'])} pts  centroid {z['centroid']}")
    compare()
