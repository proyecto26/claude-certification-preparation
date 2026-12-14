#!/bin/bash
# Usage: run_seldon_arch.sh <slug> <folder>
A="$(cd "$(dirname "$0")" && pwd)"; REPO=.
slug="$1"; folder="$2"
out=$(cd "$REPO" && (python3 -I "$A/partner/check_arch.py" "$slug" "$folder" 2>&1 | tail -40; echo "--- self-test (mutate_arch.py) ---"; python3 -I "$A/partner/mutate_arch.py" "$slug" "$folder" 2>&1 | tail -6))
python3 - "$A" "$slug" "$folder" <<PY > "$A/seldon/$folder.request.md"
import sys
A, slug, folder = sys.argv[1:4]
t = open(f"{A}/seldon_architect_template.md").read()
print(t.replace("{slug}", slug).replace("{folder}", folder).replace("{A}", A).replace("{check_output}", """$out"""))
PY
for try in 1 2 3; do
  (cd "$REPO" && bash $HOME/.claude/skills/seldon/scripts/codex.sh --focus evaluation "$A/seldon/$folder.request.md" "$A/STYLE.md" > "$A/seldon/$folder.json" 2> "$A/seldon/$folder.err")
  python3 -c "import json;json.load(open('$A/seldon/$folder.json'))" 2>/dev/null && break
done
python3 -c "
import json
try:
  d=json.load(open('$A/seldon/$folder.json')); print('$folder', d['verdict'], d['confidence'], len(d['blocking_findings']), len(d['non_blocking_findings']))
except Exception as e: print('$folder NO VERDICT', e)"
