#!/bin/bash
cd "$(dirname "$0")"
one() { c="$1"; o=""
  case "$c" in ai-fluency-framework-foundations) o=_Certified_General_Core/AI_FLUENCY.md;; claude-101) o=_Certified_General_Core/CLAUDE_101.md;; ai-fluency-for-nonprofits) o=extra_materials/DATA_ANALYSIS.md;; esac
  for try in 1 2 3; do bash run_seldon.sh "$c" $o >/dev/null 2>&1; python3 -c "import json,sys;json.load(open('seldon/$c.json'))" 2>/dev/null && break; done
  python3 -c "
import json
try:
  d=json.load(open('seldon/$c.json')); print('$c', d['verdict'], d['confidence'], len(d['blocking_findings']), len(d['non_blocking_findings']))
except Exception as e: print('$c', 'NO VERDICT', e)"
}
export -f one
ls ./Claude_Academy | grep -v "^_" | xargs -P 4 -I{} bash -c 'one {}'
