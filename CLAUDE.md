# CLAUDE.md

Starship Flight 16 (NET 20 Dec 2026, window 21:00–22:15Z, backups 21, 22 Dec and 4–7 Jan, Pad 2): booster and ship catch. Same workflow as
`~/launch/Starship-FLT15` (read its CLAUDE.md for the method and the decisions behind it); this file lists only what differs.
Repo: github.com/exoplanet5/Starship-FLT16; Pages serves `main` → `/docs` at https://exoplanet5.github.io/Starship-FLT16/ (publish with the
launch-page skill's `publish_page.py`, only when asked). Everything runs with `~/.venvs/astro313/bin/python`.

## Pipeline (order matters)

1. `work/flt16_plane.py` → `plane.json`: Flight 15's flown plane from Space-Track. Run once.
2. `work/flt16_orbit.py`: timeline (`flight-timeline.txt`), ascent, booster. Reads `plane.json` and `phase.json` (period scale).
3. `work/flt16_descents.py --solve` → `phase.json`, `descents.json` (about 15 min). `--corridor` redoes only the nominal's corridor stage (about 4 min).
4. `work/flt16_tle.py`, `work/flt16_map.py`, `work/flt16_export.py`.
5. `work/build_page.sh` (new page from the template) or `work/build_page.sh --data` (missions only), then `check_page.py`.

## Decisions

- **User (16 Dec 2026):** follow the Flight 15 workflow on the notices in `navwarning/`; expected almost the same as Flight 15; build the page and a repo to publish it.
- **The areas and the window openings after T0 are Flight 15's** (`flt16_zones.py` prints the comparison), so the Earth-fixed track is taken as the same.
- **Plane = Flight 15 as flown**, not the Flight 14 warning fit: Starlinks (mean of 26) and Ship 42 agree to 0.04° in node. SGP4-mean minus model bias
  (+0.018° inc, +0.025° node) is measured on the Flight 15 model and its TLE. The Ship 42 set (101384, epoch 14 Nov 20:24Z) has an impossible phase, about 15 min late: never use it along-track.
- **Period scale +0.00175** is solved, not tuned. The insertion-to-deorbit time is 16 s shorter than on Flight 15 for the same pass.
- **Mexican corridor (19 Dec):** NOTAMs B5983/26 MX3 and B5981/26 MX4 (= Flight 15's C2, C3; the Flight 15 stand-in is gone), B5980/26 MX6 drawn,
  B5982/26 MX2 read but not drawn. The user supplied B5981; the other three come from space-notices.com. No re-solve was needed (same polygons).
- **Chile (19 Dec):** HYDROPAC 3737/26 (user), smaller than Flight 15's; it replaced NAVAREA XIV 358/26 (Flight 15 polygon, web copy). The landing point stays inside.
- **Page appearance (user, 19 Dec):** a contingency descent is drawn only in its own mission; hazard areas stay in every mission. The nominal mission has no
  dashed contingency tracks or contingency splash events; contingency missions keep the dashed nominal return. The maps still show all five profiles.
- **Not used:** HYDROPAC 3738/26, the NGA late-Hawaii warning (LNM 59523's polygon, 2032–2358Z). Offered to the user on 19 Dec; the model keeps the LNM.
- **LNM 59523** (late Hawaii) runs to 0316Z, the close of the early-Hawaii window: earlier versions had 2032–2358Z. Its 20 Dec opening precedes the launch, so the model uses day +1.
- Contingency burns are Flight 15's model values moved with the insertion burn (−14 s). Payload for the no-insertion case is 46 t (24 satellites).
- Tower 2 is at the position in LNM 60401 (25-59-49.1N 097-09-29.2W); the pad is drawn there too.
- The page uses the template's refraction table (`meta.sunlight`), new since Flight 15.

## When a notice changes

Save it in `navwarning/`, add it to `AREAS` and `KEYS` in `flt16_zones.py`, update `navwarning/README.md`, and check with `python work/flt16_zones.py` and
`python work/flt16_descents.py` (no `--solve`: it prints each descent's area entry against the windows). If the corridor polygons change, run
`flt16_descents.py --corridor`; then steps 4 and 5 with `--data`.

## After the launch

Fetch the earliest TLEs with the space-track skill and compare the node at the real T0 with `plane.json`. If the launch slips, change the dates in
`flt16_orbit.py` (`DATE`), the Sun table and notes in `flt16_export.py`, the map titles, and the README; the Earth-fixed tracks stay.
