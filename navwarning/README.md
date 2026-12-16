# Flight 16 hazard notices

The notices for Starship Flight 16, launch window 20 Dec 2026 21:00–22:15Z, backup days 21 and 22 Dec and 4–7 Jan.
`work/flt16_zones.py` parses them into the polygons used by the page and the maps.

| file | area | window (UTC) | after a 21:00Z launch | model use |
|---|---|---|---|---|
| `NAVAREA-IV-2021-26` | A: Gulf of America, Yucatán Channel, Caribbean south of Cuba; B: off Starbase | 2100–2255Z 20 Dec, alternate 21, 22 Dec, 4–7 Jan | T+0:00–1:55 | ascent; Super Heavy return |
| `LNM-60396` | the same two polygons, lettered the other way round (its A is the high-risk area) | the same | the same | check only |
| `LNM-60401` | Laguna Madre, Padre Island and the Gulf off Starbase: ship catch at Tower 2, or a splashdown inside the area | 1923–2229Z 21, 22, 23 Dec, 5–8 Jan | T+22:23–25:29 | final approach and catch; tower position |
| `HYDROPAC-3710-26` | eastern Indian Ocean | 2108–2330Z daily 20–22 Dec, 4–7 Jan | T+0:08–2:30 | no-insertion contingency |
| `HYDROPAC-3711-26` | North Pacific, Midway Islands | 2345–0316Z daily 20–22 Dec, 4–7 Jan | T+2:45–6:16 | early Hawaii, orbit 2 (window also covers orbit 3) |
| `NAVAREA-XIV-358-26` | South Pacific, French Polynesia to west of Chile | 0627–0952Z daily 21 Dec–8 Jan | T+9:27–12:52 | mid-mission Chile, orbit 7 (also orbit 8) |
| `LNM-59523` | North Pacific, Micronesia to north-east of Hawaii | 2032–0316Z daily 20 Dec–8 Jan | T+23:32–30:16 | late Hawaii, orbit 16, the pass after the Starbase pass |
| `flight15-standin/B4288-26` | Mexico FIR, areas C2 and C3: **Flight 15's** ship entry corridor | 2056–0014Z for Flight 15; used here as 1911–2229Z | T+22:11–25:29 | nominal entry, stand-in |

**Sources.** The six files named LNM, HYDROPAC and NAVAREA IV were supplied with the project. `NAVAREA-XIV-358-26` was added
from a web copy (sealagom.com, message 358/26, read 16 Dec 2026), because the set had no area for the mid-mission Chile return that the
official timeline still lists; the line layout is ours, the coordinates and times are as published. It agrees with the aviation notices
R0254/26 (Santiago Oceanic) and A1608/26 (Tahiti), both 0627–0952Z from 21 Dec.

**Mexico.** No Flight 16 notice for the Mexican airspace had been found on 16 Dec 2026. Flight 15's came out the day before its launch,
and SpaceX caught the ship on that flight, so its corridor stands in, with the window moved by the 1 h 45 min between the two launch
windows; moved that way it closes at 2229Z, with the catch area. Replace it when the Flight 16 notice appears (see `CLAUDE.md`).

**Against Flight 15.** The Indian Ocean, Midway, Chile, late-Hawaii and catch areas are Flight 15's polygons (99.9 to 100 % overlap; LNM 59523
differs in one vertex, 178-12E for 178-21E), and every window opens at the same time after the opening of the launch window, to the minute.
Launch area A lost its far tip south of Cuba and changed slightly near 22°N 91°W (96.4 % overlap). Differences in the windows: LNM 59523 runs on to 0316Z
instead of closing at T+26:59. Earlier versions of that notice (space-notices.com) had 2032–2358Z, Flight 15's timing, before the
end was moved to the close of the early-Hawaii window, so one notice now covers both Hawaii options. `python work/flt16_zones.py` prints the comparison.
