#!/bin/bash
# Build docs/ from the launch-page template and the five mission files in export/ (run flt16_export.py first).
#   work/build_page.sh          new page from the template (removes docs/)
#   work/build_page.sh --data   data only: replace the five missions, keep docs/js as published
set -euo pipefail
cd "$(dirname "$0")/.."
PY=~/.venvs/astro313/bin/python; NEW=~/.claude/skills/launch-page/scripts/new_page.py
COMMON=(--profile starship-275 --profile-label "Starship · 275 km · 30.5°" --family low-inclination)
add() { "$PY" "$NEW" . --add --mission "export/$1.json" --id "$1" --label "$2" "${COMMON[@]}" | head -1; }
if [[ "${1:-}" == --data ]]; then
  add flt16-rtls "Flight 16 · ship catch at Starbase"
else
  rm -rf docs
  "$PY" "$NEW" . --mission export/flt16-rtls.json --id flt16-rtls --label "Flight 16 · ship catch at Starbase" "${COMMON[@]}" \
    --title "Starship Flight 16 · booster and ship catch at Starbase" \
    --description "Interactive pre-launch model of Starship Flight 16 from Starbase Pad 2: ascent, Super Heavy return, 14 orbits, reentry and ship catch, with the hazard areas and four contingency returns." | head -1
fi
add flt16-indian       "Contingency · no insertion, Indian Ocean"
add flt16-hawaii-early "Contingency · early return, N Pacific (orbit 2)"
add flt16-chile        "Contingency · mid-mission, W of Chile (orbit 7)"
add flt16-hawaii-late  "Contingency · late return, N Pacific (orbit 16)"
