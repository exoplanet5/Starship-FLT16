"""Hazard areas for the Flight 16 page and maps: the notices in ../navwarning parsed into polygons, with their published daily
windows (HHMM UTC). Launch window 20 Dec 2026 21:00-22:15Z; backup days 21, 22 Dec and 4-7 Jan.

  NAVAREA IV 2021/26 A, B   launch, Gulf of America and Yucatan Channel; B = high-risk area,    2100-2255Z from 20 Dec
                            the Super Heavy return (LNM 60396 gives the same two polygons)
  LNM 60401                 ship catch: Laguna Madre, Padre Island and the Gulf off Starbase    1923-2229Z from 21 Dec
  HYDROPAC 3710/26          eastern Indian Ocean, no-insertion contingency                      2108-2330Z from 20 Dec
  HYDROPAC 3711/26          North Pacific, Midway Islands: early Hawaii, orbits 2-3             2345-0316Z from 20 Dec
  HYDROPAC 3737/26          South Pacific west of Chile: mid-mission, orbits 7-8                0627-0952Z from 21 Dec
  HYDROPAC 3738/26 A, B     North Pacific, Micronesia to north-east of Hawaii: late Hawaii,     2032-2358Z from 21 Dec
                            the pass after the Starbase pass (orbit 16) and the next one; A and B, split at the dateline, are joined
                            here into one area: the polygon of Coast Guard LNM 59523, which has 2032-0316Z
  NOTAM B5983/26 MX3        Mexico FIR: ship entry corridor, Pacific off Baja California to Chihuahua       1914-2229Z from 21 Dec
  NOTAM B5981/26 MX4        Mexico FIR: ship entry corridor, Chihuahua to the Rio Grande north-west of Laredo  1919-2229Z from 21 Dec
  NOTAM B5980/26 MX6        Mexico FIR: the Gulf just south of the catch area                                 1923-2229Z from 21 Dec
  (NOTAM B5982/26 MX2, a sliver at the corner of the Mazatlan Oceanic FIR at 30 N 120 W, is read but not drawn)

MX3 and MX4 are Flight 15's corridor C2 and C3 again. The contingency areas open at the same time after the opening of the launch
window as on Flight 15 (compare(), below); the Chile area is smaller."""
import re, numpy as np
from pathlib import Path
from shapely.geometry import Polygon, LineString, Point

ROOT = Path('/Users/mickey/launch/Starship-FLT16'); NAV = ROOT/'navwarning'
T0_OPEN16, T0_CLOSE16 = 21*3600, 22*3600 + 15*60            # launch window 21:00Z to 22:15Z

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
def read_notam(path):
    """Mexican ICAO NOTAM: item D gives the dates and a daily HHMM-HHMM window, item E 'AREA MXn:' rings of DDMMN DDDMMW points"""
    txt = Path(path).read_text(); num = txt.split()[0]; t0, t1 = re.search(r'D\)[^\n]*?(\d{4})-(\d{4})', txt).groups()
    parts = re.split(r'AREA[ -](\w+):', txt.split('E)', 1)[1].split('F)', 1)[0]); out = []
    for s, c in zip(parts[1::2], parts[2::2]):
        c = re.sub(r'(\d{2})(\d{2})([NS])\s+(\d{3})(\d{2})([EW])', r'\1-\2\3 \4-\5\6', c)
        out.append(_area(f'NOTAM {num}', s, c, t0=t0, t1=t1, issued='', file=Path(path).name))
    return out

def _joined(name, a, b):
    """one area from two halves split at the dateline: the halves in 0..360 east longitude, merged along the shared edge"""
    from shapely.ops import unary_union
    p = unary_union([Polygon([(x % 360, y) for x, y in z['pts']]) for z in (a, b)]); assert p.geom_type == 'Polygon', name
    pts = [(round(x, 6), round(y, 6)) for x, y in p.exterior.coords]
    return dict(a, name=name, sub=None, poly=p, pts=pts, wrap=True)
AREAS = {a['name']: a for f, fn in [('NAVAREA-IV-2021-26', read_nga), ('HYDROPAC-3710-26', read_nga), ('HYDROPAC-3711-26', read_nga), ('HYDROPAC-3737-26', read_nga), ('HYDROPAC-3738-26', read_nga),
                                    ('LNM-59523', read_lnm), ('LNM-60396', read_lnm), ('LNM-60401', read_lnm),
                                    ('NOTAM-B5980-26', read_notam), ('NOTAM-B5981-26', read_notam), ('NOTAM-B5982-26', read_notam), ('NOTAM-B5983-26', read_notam)] for a in fn(NAV/f)}
# key: (notice, days from the launch date to the window's opening, published dates)
BACKUP = 'alternate 21, 22 Dec, 4-7 Jan'
KEYS = {'launchA': ('NAVAREA IV 2021/26 A', 0, f'20 Dec, {BACKUP}'), 'launchB': ('NAVAREA IV 2021/26 B', 0, f'20 Dec, {BACKUP}'),
        'indian': ('HYDROPAC 3710/26', 0, 'daily 20-22 Dec, 4-7 Jan'), 'npac1': ('HYDROPAC 3711/26', 0, 'daily 20-22 Dec, 4-7 Jan'),
        'chile': ('HYDROPAC 3737/26', 1, 'daily 21-23 Dec, 5-8 Jan'),
        'late': ('HYDROPAC 3738/26', 1, 'daily 21-23 Dec, 5-8 Jan'),
        'catch': ('LNM 60401', 1, '21, 22, 23 Dec, 5-8 Jan'),
        'mexMX3': ('NOTAM B5983/26 MX3', 1, '21, 22, 23 Dec, 5-8 Jan'), 'mexMX4': ('NOTAM B5981/26 MX4', 1, '21, 22, 23 Dec, 5-8 Jan'),
        'mexMX6': ('NOTAM B5980/26 MX6', 1, '21, 22, 23 Dec, 5-8 Jan')}
AREAS['HYDROPAC 3738/26'] = _joined('HYDROPAC 3738/26', AREAS['HYDROPAC 3738/26 A'], AREAS['HYDROPAC 3738/26 B'])
ZD = {k: dict(AREAS[n], day=d, dates=s) for k, (n, d, s) in KEYS.items()}          # ift14_fit-compatible zone dicts (poly, pts, wrap)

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
    ZONES.append(dict(key=key, id=z['name'], role=role, label=label, color=color, t0=z['t0'], t1=z['t1'], dates=z['dates'], issued=z['issued'],
                      ring=[[round(x, 4), round(y, 4)] for x, y in pts], centroid=[round(cen[0], 3), round(cen[1], 3)], desc=desc, published=True))
add('launchA', 'launch', 'Launch · Gulf', SUN, 'Launch hazard area A, Gulf of America, Yucatán Channel and the Caribbean south of Cuba (NAVAREA IV 2021/26, 15 Dec 2026; LNM 60396)')
add('launchB', 'launch', 'Launch · area B', SUN, 'Launch hazard area B off Starbase, the high-risk area of LNM 60396 and the Super Heavy return (NAVAREA IV 2021/26, 15 Dec 2026)')
add('indian', 'contingency', 'Indian Ocean · no insertion', DANGER, 'Suborbital contingency: no insertion burn, splashdown from the SECO coast (HYDROPAC 3710/26, 15 Dec 2026)')
add('npac1', 'contingency', 'N Pacific · early Hawaii', WARN, 'Early-mission contingency: deorbit on orbit 2 (the window also covers orbit 3), splashdown north of Hawaii (HYDROPAC 3711/26, 15 Dec 2026)')
add('chile', 'contingency', 'S Pacific · W of Chile', OK, 'Mid-mission contingency: deorbit on orbit 7 (the window also covers orbit 8), landing several hundred km west of Chile (HYDROPAC 3737/26, 13 Dec 2026)')
add('late', 'contingency', 'N Pacific · late Hawaii', VIOLET, 'Late-mission contingency on orbit 16, the pass after the Starbase pass: entry from Micronesia to a splashdown north-east of Hawaii (HYDROPAC 3738/26, areas A and B either side of the dateline, 13 Dec 2026; the same area as Coast Guard LNM 59523)')
add('mexMX3', 'entry', 'Ship entry · Mexico MX3', CYAN, 'Ship return: entry corridor in the Mexico FIR, surface to unlimited, from the Pacific off Baja California across the peninsula, the Gulf of California and Sonora (NOTAM B5983/26, area MX3)')
add('mexMX4', 'entry', 'Ship entry · Mexico MX4', CYAN, 'Ship return: entry corridor in the Mexico FIR, surface to unlimited, across Chihuahua and Coahuila to the Rio Grande north-west of Laredo (NOTAM B5981/26, area MX4)')
add('mexMX6', 'landing', 'Ship catch · Mexico MX6', CYAN, 'Ship return: the Gulf just south of the catch area, in the Mexico FIR, surface to unlimited (NOTAM B5980/26, area MX6)')
add('catch', 'landing', 'Ship catch · Starbase', CYAN, 'Ship return: Laguna Madre, Padre Island and the Gulf off Starbase for the final approach and catch at Tower 2; also the alternate splashdown area (Coast Guard LNM 60401)')

def compare():
    """Flight 16 against Flight 15: shared area of the polygons and the windows after the opening of each launch window"""
    import sys; sys.path.insert(0, '/Users/mickey/launch/Starship-FLT15/work'); import flt15_zones as Z15
    for k in KEYS:
        k15 = {'mexMX3': 'mexC2', 'mexMX4': 'mexC3'}.get(k, k)
        if k15 not in Z15.ZD: continue
        a, b = ZD[k]['poly'], Z15.ZD[k15]['poly']; (o, c), _ = window_met(ZD[k]); (o5, c5), _ = Z15.window_met(Z15.ZD[k15]); h = lambda s: f'{int(s)//3600}:{int(s)%3600//60:02d}'
        print(f'{k:8s} {ZD[k]["name"]:21s} overlap {a.intersection(b).area/a.union(b).area*100:6.2f} %  only in F16 {a.difference(b).area:6.2f} deg2, only in F15 {b.difference(a).area:6.2f} deg2  window T+{h(o)}-{h(c)} (Flight 15 T+{h(o5)}-{h(c5)})')
    p, q = AREAS['HYDROPAC 3738/26']['poly'], AREAS['LNM 59523']['poly']; print(f'HYDROPAC 3738/26 A+B = LNM 59523: {p.symmetric_difference(q).area:.6f} deg2 apart')
    for s in 'AB':
        o = 'B' if s == 'A' else 'A'          # the two notices letter the areas the other way round
        p, q = AREAS[f'NAVAREA IV 2021/26 {s}']['poly'], AREAS[f'LNM 60396 {o}']['poly']; print(f'NAVAREA IV 2021/26 {s} = LNM 60396 {o}: {p.equals(q)} ({p.symmetric_difference(q).area:.4f} deg2)')

if __name__ == '__main__':
    def fmt(s): s = int(round(s)); return f'T+{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}'
    for z in ZONES:
        (a, b), _ = window_met(ZD[z['key']])
        print(f"{z['key']:8s} {z['id']:30s} {z['t0']}-{z['t1']}Z {z['dates']:40s} 21:00Z launch {fmt(a)}..{fmt(b)}  {len(z['ring'])} pts  centroid {z['centroid']}")
    compare()
