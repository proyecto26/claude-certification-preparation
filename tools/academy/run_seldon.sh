#!/bin/bash
# Usage: run_seldon.sh <course> [owner-file]
# Builds a per-course review request (with fresh verify.py output) and runs the seldon Codex judge on it.
# Writes seldon/<course>.json (verdict) and seldon/<course>.err.
set -uo pipefail
A="$(cd "$(dirname "$0")" && pwd)"
REPO=.
course="$1"; owner="${2:-}"
mkdir -p "$A/seldon"
v=$(cd "$A" && python3 -I verify.py "$REPO/Claude_Academy" "$course" --show-drops 2>&1)
if [ -n "$owner" ]; then
  o=$(cd "$A" && python3 -I owner_check.py "$REPO/$owner" "$REPO/Claude_Academy/$course" 2>&1 | tail -15)
  claim="The owner's reviewed notes \`$owner\` are preserved (owner wording kept; owner-only content kept in the lesson or under \`### My notes\`; outdated statements flagged, not silently dropped). owner_check.py output: $(echo "$o" | tail -1)"
  v="$v

--- owner_check.py ---
$o"
else
  claim="(no owner notes for this course)"
fi
python3 - "$A" "$course" "$claim" <<EOF > "$A/seldon/$course.request.md"
import sys
A, course, claim = sys.argv[1:4]
t = open(f"{A}/seldon_course_template.md").read()
print(t.replace("{course}", course).replace("{A}", A).replace("{owner_claim}", claim).replace("{verify_output}", """$v"""))
EOF
cd "$REPO" && bash $HOME/.claude/skills/seldon/scripts/codex.sh --focus evaluation \
  "$A/seldon/$course.request.md" "$A/STYLE.md" > "$A/seldon/$course.json" 2> "$A/seldon/$course.err"
echo "$course exit $?"
