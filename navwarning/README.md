# Flight 16 hazard notices

The notices for Starship Flight 16, launch window 20 Dec 2026 21:00–22:15Z, backup days 21 and 22 Dec and 4–7 Jan.
`work/flt16_zones.py` parses them into the polygons used by the page and the maps.

| file | area | window (UTC) | after a 21:00Z launch | model use |
|---|---|---|---|---|
| `NAVAREA-IV-2021-26` | A: Gulf of America, Yucatán Channel, Caribbean south of Cuba; B: off Starbase | 2100–2255Z 20 Dec, alternate 21, 22 Dec, 4–7 Jan | T+0:00–1:55 | ascent; Super Heavy return |
| `LNM-60396` | the same two polygons, lettered the other way round (its A is the high-risk area) | the same | the same | check only |
| `LNM-60401` | Laguna Madre, Padre Island and the Gulf off Starbase: ship catch at Tower 2, or a splashdown inside the area | 1923–2229Z 21, 22, 23 Dec, 5–8 Jan | T+22:23–25:29 | final approach and catch; tower position |
| `NOTAM-B5983-26` | Mexico FIR, area MX3: Pacific off Baja California to Chihuahua (Flight 15's C2) | 1914–2229Z, same days | T+22:14–25:29 | entry corridor, in it T+22:19:01–22:22:13 |
| `NOTAM-B5981-26` | Mexico FIR, area MX4: Chihuahua to the Rio Grande north-west of Laredo (Flight 15's C3) | 1919–2229Z, same days | T+22:19–25:29 | entry corridor, in it T+22:22:15–22:25:39 |
| `NOTAM-B5980-26` | Mexico FIR, area MX6: the Gulf just south of the catch area, south of 26°N | 1923–2229Z, same days | T+22:23–25:29 | drawn; the modeled path stays north of it |
| `NOTAM-B5982-26` | Mazatlán Oceanic FIR, area MX2: a 50 km² sliver at 30°N 120°W | 1911–2229Z, same days | T+22:11–25:29 | read, not drawn |
| `HYDROPAC-3710-26` | eastern Indian Ocean | 2108–2330Z daily 20–22 Dec, 4–7 Jan | T+0:08–2:30 | no-insertion contingency |
| `HYDROPAC-3711-26` | North Pacific, Midway Islands | 2345–0316Z daily 20–22 Dec, 4–7 Jan | T+2:45–6:16 | early Hawaii, orbit 2 (window also covers orbit 3) |
| `HYDROPAC-3737-26` | South Pacific, French Polynesia to west of Chile (Pitcairn Islands) | 0627–0952Z daily 21–23 Dec, 5–8 Jan | T+9:27–12:52 | mid-mission Chile, orbit 7 (also orbit 8) |
| `HYDROPAC-3738-26` | North Pacific, Micronesia to north-east of Hawaii: areas A and B, either side of the dateline | 2032–2358Z daily 21–23 Dec, 5–8 Jan | T+23:32–26:58 | late Hawaii, orbit 16, the pass after the Starbase pass (also orbit 17); A and B joined into one area |
| `LNM-59523` | the same area in one polygon | 2032–0316Z daily 20 Dec–8 Jan | T+23:32–30:16 | check only (until 19 Dec the model's late-Hawaii area) |

**Sources.** `NOTAM-B5981-26` and `HYDROPAC-3737-26` were added by the user on 19 Dec, with the six LNM, HYDROPAC and NAVAREA IV files before them.
The other three Mexican NOTAMs (B5980, B5982, B5983/26) were added the same day from space-notices.com, which lists the four together under
"Reentry & Catch" for Flight 16; the text is as published there.

**Mexico.** The four Mexican areas open one after another along the return, MX2 at 1911Z, MX3 at 1914Z, MX4 at 1919Z and MX6 at 1923Z, and all
close at 2229Z with the catch area. After a 21:00Z launch the modeled ship reaches MX3 5 min after it opens and MX4 3 min after it opens.
MX3 and MX4 are Flight 15's corridor C2 and C3 again (99.96 and 100 % overlap; MX3 adds a vertex at the FIR corner, 30°N 120°W), so the
nominal return solved along Flight 15's corridor stands. Until 19 Dec the model drew Flight 15's NOTAM B4288/26 as a stand-in (git history).

**Chile.** HYDROPAC 3737/26 is smaller than Flight 15's area: 89 % overlap, 23 deg² of Flight 15's area left out, most of it along the southern edge west of 110°W.
It matches the aviation notices R0254/26 (Santiago Oceanic) and A1608/26 (Tahiti). Until 19 Dec the model used NAVAREA XIV 358/26, a
web copy of a notice with Flight 15's polygon and the same window (git history). The modeled landing point, Flight 14's 29.9°S 86.9°W, is
inside the new area.

**Late Hawaii.** HYDROPAC 3738/26 is the NGA warning for the late-Hawaii area. Its text is from seahazards.com (NGA daily in-force list, 17 Dec); the
first two lines, the date-time group and the number, are rebuilt from that page's "issued 2026-12-13 01:00Z". It splits the area of LNM 59523
at the dateline, with points on 180° placed along the great circle, so the joined area differs from the LNM's by 0.15 deg². Its window,
2032–2358Z (T+23:32–26:58, Flight 15's timing), replaced the LNM's 2032–0316Z on 19 Dec at the user's choice.

**Against Flight 15.** The Indian Ocean, Midway, late-Hawaii and catch areas are Flight 15's polygons (99.9 to 100 % overlap; HYDROPAC 3738/26
and LNM 59523 differ in one vertex, 178-12E for 178-21E), and every contingency window opens at the same time after the opening of the launch window.
Launch area A lost its far tip south of Cuba and changed slightly near 22°N 91°W (96.4 % overlap). LNM 59523 runs on to 0316Z, where HYDROPAC 3738/26 and
Flight 15's warning close at T+26:58–26:59; earlier versions of the LNM had 2032–2358Z. `python work/flt16_zones.py` prints the comparison.
