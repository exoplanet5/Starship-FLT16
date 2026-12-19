# Starship Flight 16 — mission profile model and interactive 3D page

Pre-launch model of **Starship Flight 16**, which is to return both stages to the tower: Super Heavy at T+06:29
and the ship at T+22:32:09, after about 14 orbits. Catching both would be a first; on Flight 15 only the ship was caught. Launch window 20 Dec 2026 21:00–22:15 UTC (15:00–16:15 CST), Pad 2; further attempts on 21 and
22 Dec and from 4 Jan. Built from the official timeline (spacex.com, 16 Dec 2026), the Flight 16 hazard notices (updated 19 Dec with the Mexican entry
corridor and the Chile area) and the orbital plane that Flight 15 flew, with the [Flight 15 model](https://github.com/exoplanet5/Starship-FLT15)'s method.
**A model from public information, not telemetry and not an official ephemeris.**

![Mission map](flt16_mission_map.png)

**Interactive page:** https://exoplanet5.github.io/Starship-FLT16/ (or serve `docs/` locally with `python3 tools/serve.py`,
then http://127.0.0.1:8770/). Five missions to choose from: the nominal return and the four ocean contingencies. A contingency descent is drawn only when that
contingency is chosen; the hazard areas stay on in every mission, and a contingency also shows the nominal return as a dashed line.

## What is here

| path | content |
|---|---|
| `docs/` | 3D page: ascent, Super Heavy return, 14 orbits, reentry and catch; each contingency descent in its own mission; all hazard areas with windows in every mission; launch-time slider; MET playback; sky charts for any city or clicked point; synthetic TLE |
| `flt16_mission_map.png`, `flt16_mission_map_pacific.png` | global map, centred on Greenwich and on 150°W |
| `flt16_catch_approach.png` | the return over northern Mexico and south Texas, with an inset of the final approach |
| `flt16_tle.txt` | SGP4 TLE fitted to the model orbit for a 21:00Z launch (placeholder 99996, not observed) |
| `flight-timeline.txt` | official Flight 16 timeline |
| `navwarning/` | the hazard notices, with a note on sources and windows |
| `export/` | mission JSON files written by `work/flt16_export.py` |
| `work/` | Python: plane, orbit and ascent, descents, zones, TLE, maps, export, page build |

## Compared with Flight 15

| | Flight 15 | Flight 16 |
|---|---|---|
| hazard areas | | the same polygons for the Indian Ocean, Midway, late Hawaii, the catch and the Mexican corridor (99.9–100 % overlap); the Chile area is smaller; launch area A lost its far tip south of Cuba |
| windows after the launch window opens | | the same opening times |
| insertion burn | T+26:10 | T+25:56 |
| payload | 26 Starlink V3 | 24 Starlink V3 |
| deorbit burn | T+21:35:57 | T+21:35:27 |
| booster catch | planned T+06:35; diverted offshore | T+06:29 |
| ship catch | planned T+22:32:34; caught at about T+22:32:30 | T+22:32:09 |
| orbit plane in the model | fit to Flight 14's warnings: i = 30.58° | measured on Flight 15: i = 30.49° |

## Model

**Orbit plane.** Flight 16's areas and timing repeat Flight 15's, so the model uses the ground track that Flight 15 flew. Its plane comes from the
first catalogued orbits of the 26 Starlink V3 and of Ship 42 (Space-Track.org), taken back to the liftoff at 22:47:36Z on 13 Nov: the two
sources agree to 0.007° in inclination and 0.04° in node. After removing the small difference between SGP4 mean elements and this
model's elements: i = 30.49°, ascending node 139.67°E at liftoff. The plane used for the Flight 15 model, fitted to Flight 14's warnings,
was 0.33° off in node and 0.09° in inclination. Only the plane of the Ship 42 set is used. Its position along the orbit is
about 15 min behind where the ship must have been, and would put the ship over the Pacific at the moment it was caught.

**Period.** The altitude is 275 km, circular, with J2 secular rates. One free parameter, a scale on the orbital rate, is solved
with the deorbit Δv and a single bank for the official catch time: +0.00175, a nodal period of 89.59 min. It absorbs the assumed SECO
downrange (15°), the mean altitude and drag, so it is a timing fit and not a measured period; the Ship 42 set has 89.68 min.

**Ascent and Super Heavy.** As for Flight 15: a shaped ascent through typical telemetry anchors (Max Q 11.5 km, MECO 66 km, SECO 150 km), and a 2-D point mass for the
booster with a 37 s boostback at 44 m/s² (1.61 km/s), apogee 100 km, 78 km maximum downrange, and a 25 s landing burn from
4.5 km. Flight 15's boostback ended early for lack of propellant and the booster diverted; the model shows the planned catch.

**Descents.** Flight 14's calibrated ship (3-DOF point mass, rotating WGS-84 Earth, J2, US Standard Atmosphere 1976, L/D 0.70,
ballistic coefficient 331 kg/m²), with a 10 s one-Raptor deorbit burn from the orbit state at the burn time.

| profile | deorbit burn | Δv, bank | 120 km | peak heating | max g | end |
|---|---|---|---|---|---|---|
| nominal, catch at Tower 2 | T+21:35:27 at 30.6°S 76.1°E | 69.4 m/s, 8.8° S, then 26.5° S from T+22:18:14 | T+22:01:52 | T+22:17:09, 72 km | 1.77 | catch T+22:32:09 |
| Indian Ocean, no insertion | none (coast from SECO, payload aboard) | 0, bank 76° reversed at T+51:17 | T+45:30 | T+50:26, 59 km | 4.1 | splash T+56:57 at 21.4°S 84.9°E |
| early Hawaii, orbit 2 | T+02:12:28 at 30.5°S 21.6°E | 70.6 m/s, 18.4° S | T+02:38:34 | T+02:53:21, 72 km | 1.70 | splash T+03:08:25 at 25.50°N 155.43°W |
| mid-mission Chile, orbit 7 | T+08:52:46 at 30.4°N 85.8°E | 70.9 m/s, lift nearly up | T+09:18:46 | T+09:33:39, 72 km | 1.64 | landing T+09:49:40 at 29.9°S 86.9°W |
| late Hawaii, orbit 16 | T+22:57:17 at 25.3°S 20.4°E | 69 m/s (fixed), 19.0° S | T+23:23:40 | T+23:38:19, 72 km | 1.70 | splash T+23:53:23 at 25.50°N 155.43°W |

The landing points of the contingencies are Flight 14's, inside the Flight 16 areas.

**Checks that were not fitted.** The nominal is 81 km up at the official entry time and subsonic at the official T+22:29:47; it goes transonic at
T+22:29:35, 28 s after the official time. For a 21:00Z launch, the modeled descents reach their areas close to the opening of each window: early Hawaii
66 s after it, Chile 30 s before it, late Hawaii 5 s before it.

**Entry corridor over Mexico.** Mexican NOTAMs of 19 Dec close the corridor from the surface to unlimited: B5983/26 (area MX3, from the
Pacific off Baja California to Chihuahua, from 1914Z), B5981/26 (MX4, on to the Rio Grande north-west of Laredo, from 1919Z) and B5980/26 (MX6,
the Gulf just south of the catch area, from 1923Z), all to 2229Z. MX3 and MX4 are Flight 15's corridor C2 and C3 again, which the model had
used as a stand-in, so the return did not need solving again. The modeled ship is inside the corridor from T+22:19:01 (120°W, 72 km) to
T+22:25:39 (the Rio Grande, 53 km), within 15 km of its centreline, and reaches each area a few minutes after it opens (21:00Z launch).

**Final approach.** East of 103.5°W the ground path is drawn rather than simulated: out of the corridor at the Rio Grande, across south Texas to the Laguna
Madre north of South Padre Island, out over the Gulf, and a turn south-west to the tower. It is inside the catch area of LNM 60401 from T+22:27:33
(43 km). The simulation flies the same distance, so heights, speeds and times are its own.

## Hazard areas and windows

| notice | area | window (UTC) | after a 21:00Z launch |
|---|---|---|---|
| NAVAREA IV 2021/26 A, B (= LNM 60396) | Gulf of America, Yucatán Channel, Caribbean; off Starbase | 2100–2255Z 20 Dec, alt. 21, 22 Dec, 4–7 Jan | T+0:00–1:55 |
| HYDROPAC 3710/26 | eastern Indian Ocean | 2108–2330Z | T+0:08–2:30 |
| HYDROPAC 3711/26 | North Pacific, Midway Islands | 2345–0316Z | T+2:45–6:16 |
| HYDROPAC 3737/26 | South Pacific, French Polynesia to west of Chile | 0627–0952Z from 21 Dec | T+9:27–12:52 |
| LNM 60401 | Laguna Madre, Padre Island, Gulf off Starbase | 1923–2229Z from 21 Dec | T+22:23–25:29 |
| HYDROPAC 3738/26 A, B | North Pacific, Micronesia to north-east of Hawaii | 2032–2358Z from 21 Dec | T+23:32–26:58 |
| NOTAM B5983/26 MX3, B5981/26 MX4 | Mexico FIR, ship entry corridor | 1914Z, 1919Z to 2229Z from 21 Dec | T+22:14, 22:19 to 25:29 |
| NOTAM B5980/26 MX6 | Mexico FIR, the Gulf south of the catch area | 1923–2229Z from 21 Dec | T+22:23–25:29 |

Sources and the notices that are read but not drawn: `navwarning/README.md`.

## Limitations

- The plane is Flight 15's. If Flight 16 aims for another plane, every zone crossing and the return pass move.
- The position along the orbit rests on the official catch time and an assumed SECO point. Early in the flight it could be off by a minute or so.
- The ascent and booster profiles are shaped, not flown. Near the west tip of Cuba (T+7:02–7:50, at about 140 km) the modeled track runs up
  to 29 km north of launch area A.
- The descents use one calibrated vehicle and constant-bank steering; SpaceX's guidance varies the bank. The real path can be anywhere
  inside the published corridor. Overflight distances are indicative.
- Each contingency window covers later passes that are not modeled.
- Sunlight uses the refracted ray to the Sun's centre (DE440s, WGS-84); plume visibility, weather and extinction are not modeled.
- The page was checked on one Mac's GPU and on software GL, at phone screen size only for phones.

## Rebuild

```sh
P=~/.venvs/astro313/bin/python
$P work/flt16_plane.py              # Flight 15's flown plane -> work/plane.json (needs Space-Track access)
$P work/flt16_orbit.py              # orbit, ascent and booster report
$P work/flt16_descents.py --solve   # five descents (about 15 min); --corridor redoes only the nominal's corridor stage (about 4 min)
$P work/flt16_tle.py
$P work/flt16_map.py                # the three maps
$P work/flt16_export.py             # export/*.json
work/build_page.sh                  # docs/ from the launch-page template (--data: mission data only)
```

The scripts import the Flight 14 and Flight 15 models from local paths, so they run on the author's machine as they are.

## Credits

Illustration: Mickey. Base map: NASA Blue Marble Next Generation and Black Marble (public domain). Page: launch-page
template (three.js, MIT; star data d3-celestial, BSD-3; see the licence files in `docs/`). Orbital data for Flight 15: Space-Track.org.
Timeline and mission description: spacex.com. Ship calibration: github.com/exoplanet5/Starship-IFT14. Code: MIT, see `LICENSE`.
