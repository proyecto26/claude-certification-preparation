"""Compare raw/ (what the lessons were written from) with raw_fresh/ (re-captured with extract_v2.js).
Prints, per lesson, sentences that are only in the fresh capture (page gained text / extractor missed it)
and sentences only in the old capture (page dropped text). Usage: python3 -I fresh_diff.py [course ...]"""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import verify as V

def units(r):
    out = []
    md = V.strip_css(r["md"])
    for part in [md] + [x for v in r["videos"] for x in (v.get("summary") or "", v.get("transcript") or "")]:
        out += [V.norm(s) for s in V.sentences(part)]
    return [u for u in out if u]

tot = 0
for nf in sorted((HERE / "raw_fresh").glob("*/[0-9][0-9]-*.json")):
    c, stem = nf.parent.name, nf.stem
    if sys.argv[1:] and c not in sys.argv[1:]: continue
    of = HERE / "raw" / c / nf.name
    if not of.exists():
        print(f"NEW PAGE {c}/{stem}"); continue
    o, n = json.loads(of.read_text()), json.loads(nf.read_text())
    if stem.endswith("_course") or "quiz" in stem: continue
    ou, nu = units(o), units(n)
    oflat, nflat = " ".join(ou), " ".join(nu)
    add = [u for u in dict.fromkeys(nu) if u not in oflat]
    rem = [u for u in dict.fromkeys(ou) if u not in nflat]
    meta = [k for k in ("title", "duration") if (o["meta"].get(k) or "") != (n["meta"].get(k) or "")]
    vid = [v["id"] for v in o["videos"]] != [v["id"] for v in n["videos"]]
    if add or rem or meta or vid:
        tot += 1
        print(f"== {c}/{stem}  +{len(add)} -{len(rem)}" + (f" meta:{meta}" if meta else "") + (" VIDEOS DIFFER" if vid else ""))
        for u in add[:40]: print("   + " + u[:230])
        for u in rem[:40]: print("   - " + u[:230])
for of in sorted((HERE / "raw").glob("*/[0-9][0-9]-*.json")):
    if of.parent.name == "professional-path-tutorials": continue
    if not (HERE / "raw_fresh" / of.parent.name / of.name).exists() and (HERE / "raw_fresh" / of.parent.name).exists():
        print(f"PAGE GONE {of.parent.name}/{of.stem}")
print("lessons that differ:", tot)
