"""Write Claude_Academy/_paths/<path>.md for the two Professional prep paths (Partner Academy).

Sources: prof/<path>.path.txt (path page text with links, captured signed-out), prof/<course>.txt (each
course page), raw/*/NN-*.json (lessons saved locally, to link each path lesson to its local file).
"""
import json, re
from pathlib import Path

HERE = Path(__file__).parent
REPO = Path("./Claude_Academy")
OUT = REPO / "_paths"
P = HERE / "prof"
SKJ = "https://anthropic-partners.skilljar.com/path/"

# path lesson title -> local lesson (course folder, stem); ambiguous titles are resolved by the course
# they sit in (see NOTE lines in the output).
OVERRIDE = {
    "Hooks (Claude Code 101)": ("claude-code-101", None),
    "Hooks": ("claude-code-in-action", None),
    "Context management": ("claude-platform-101", None),
    "MCP": ("claude-platform-101", None),
}


def local_index():
    idx = {}
    for j in sorted(HERE.glob("raw/*/[0-9][0-9]-*.json")):
        if j.stem.endswith("_course"):
            continue
        t = json.loads(j.read_text())["meta"]["title"].strip()
        idx.setdefault(t.lower(), []).append((j.parent.name, j.stem, json.loads(j.read_text())["meta"]["url"]))
    return idx


IDX = local_index()


def find(title):
    key = re.sub(r"\s*\(Claude Code 101\)$", "", title).lower()
    hits = IDX.get(key, [])
    if title in OVERRIDE:
        c = OVERRIDE[title][0]
        hits = [h for h in hits if h[0] == c] or hits
    return hits[0] if hits else None


def link(title, frm):
    h = find(title)
    if not h:
        return f"{title} *(Partner Academy only; not public)*"
    c, stem, url = h
    rel = f"../{c}/{stem}.md"
    exists = (REPO / c / f"{stem}.md").exists()
    return f"[{title}]({rel})" + ("" if exists else " *(file pending)*") + f" · [public page]({url})"


def lines(name):
    return [x.rstrip() for x in (P / name).read_text().split("\n")]


def course_info(slug):
    t = (P / f"{slug}.txt").read_text()
    about = re.search(r"About this course\n(.*?)\n(?:Curriculum[^\n]*\n|Data and Privacy)", t, re.S)
    about = about.group(1).strip() if about else ""
    cur = re.search(r"Curriculum[^\n]*\n(.*?)\nData and Privacy", t, re.S)
    cur = [x.strip() for x in cur.group(1).split("\n") if x.strip()] if cur else []
    title = re.search(r"Sign In\n(.+)\n", t).group(1).strip()
    sub = re.search(r"Course \d+ of \d+ in [^\n]+\n\n?(.+)\n", t)
    return title, (sub.group(1).strip() if sub else ""), about, cur


def para(block):
    out, items = [], [x for x in block.split("\n") if x.strip()]
    for x in items:
        x = x.strip()
        if x.endswith(":") or len(x) > 160 or re.match(r"^(Learning objectives|What this exam domain covers|Prerequisites|Who)", x):
            out.append("" if not out else "")
            out.append(x if not re.match(r"^(Learning objectives:?|What this exam domain covers|Prerequisites|Who this is for)$", x) else f"**{x.rstrip(':')}**")
        else:
            out.append(f"- {x}")
    return "\n".join(out).strip()


def developer():
    slug = "claude-certified-developer-professional"
    L = [x for x in lines(f"{slug}.path.txt")]
    s = "\n".join(L)
    title = "Claude Certified Developer – Professional Prep Courses"
    head = s.split("Activate]()\n", 1)[1].split("\nPrepare by\n", 1)[0]
    head = head.replace("Read more\nShow less\n", "")
    md = [f"# {title}", "", f"> Source: {SKJ}{slug} (Partner Academy; course pages read signed out)", ""]
    # header text: paragraphs and lists
    blk = head.split("\n")
    i = 0
    sect = None
    for x in blk:
        x = x.strip()
        if not x:
            continue
        if x in ("What it validates", "Learning objectives", "Prerequisites", "Who it's for"):
            md += ["", f"## {x}", ""]; sect = x; continue
        if x.endswith(":") or sect in (None, "Prerequisites", "Who it's for"):
            md += [x, ""]
        else:
            md.append(f"- {x}")
    # courses
    cards = re.findall(r"\[([^\n\]]+)\n([^\n]+)\n(\d+ Minutes)\n\nShow Overview\]\(" + re.escape(SKJ + slug) + r"/([a-z0-9-]+)\)", s)
    md += ["", "## Courses", "", "Each course is a Partner Academy course built from public Claude Academy lessons. Each lesson links to"
           " its saved copy in this repo and to the public page.", ""]
    for n, (ct, desc, mins, cs) in enumerate(cards, 1):
        _, _, about, cur = course_info(cs)
        md += [f"### {n}. {ct}", "", f"> Source: {SKJ}{slug}/{cs} · {mins}", "", desc, ""]
        if about:
            md += [para(about), ""]
        md += ["**Curriculum**", ""] + [f"{k}. {link(t, cs)}" for k, t in enumerate(cur, 1)] + [""]
    # resources by exam domain
    res = s.split("Choose an exam domain to see what to study for it.\n", 1)[1].split("\n[" + cards[0][0] + "\n", 1)[0]
    md += ["## Resources by exam domain", "", "From the path page's \"Exam domain\" view (resources listed for each domain).", ""]
    R = [x.strip() for x in res.split("\n") if x.strip() and x.strip() not in ("Show resources", "Hide resources")]
    k = 0
    domains = {c[0] for c in cards}
    while k < len(R):
        x = R[k]
        if x in domains and (k + 1 >= len(R) or R[k + 1] not in ("Docs", "Lesson", "Article", "Code", "Talk", "Tutorial")):
            md += ["", f"### {x}", ""]; k += 1; continue
        if x.endswith("?"):
            md += ["", f"**{x}**", ""]; k += 1; continue
        if x in ("Docs", "Lesson", "Article", "Code", "Talk", "Tutorial") and k + 2 < len(R):
            m = re.match(r"\[(.+)\]\((.+)\)$", R[k + 1])
            src = R[k + 2]
            if m:
                t, u = m.groups()
                if x == "Lesson" and u.startswith(SKJ):
                    md.append(f"- Lesson: {link(t, None)} — {src}")
                else:
                    md.append(f"- {x}: [{t}]({u}) — {src}")
            k += 3; continue
        md.append(x); k += 1
    return title, "\n".join(md)


def architect():
    slug = "claude-certified-architect-professional"
    s = (P / f"{slug}.path.txt").read_text()
    title = "Claude Certified Architect - Professional Prep Course"
    head = s.split("Activate]()\n", 1)[1].split("\nThis course contains the following lessons:\n", 1)[0]
    md = [f"# {title}", "", f"> Source: {SKJ}{slug} (Partner Academy; course pages read signed out)", ""]
    sect = None
    for x in head.split("\n"):
        x = x.strip()
        if not x:
            continue
        if x in ("Learning objectives", "Prerequisites", "Who this is for"):
            md += ["", f"## {x}", ""]; sect = x; continue
        if x.endswith(":") or sect in (None, "Prerequisites", "Who this is for"):
            md += [x, ""]
        else:
            md.append(f"- {x}")
    cards = re.findall(r"\[([^\n\]]+)\n([^\n]+)\n(\d+ Minutes)\]\(" + re.escape(SKJ + slug) + r"/([a-z0-9-]+)\)", s)
    md += ["", "## Courses", "", "Each course is one Partner Academy module, saved from the owner's signed-in session as one folder"
           " with a file per menu section. Graded module quizzes are not included.", ""]
    for n, (ct, desc, mins, cs) in enumerate(cards, 1):
        _, _, about, cur = course_info(cs)
        md += [f"### {n}. {ct}", "", f"> Source: {SKJ}{slug}/{cs} · {mins}", "", desc, ""]
        loc = next((d.name for d in sorted(REPO.glob("architect-professional-*")) if d.name.endswith(cs)), None)
        if loc:
            md += [f"Saved module: [{ct}](../{loc}/README.md)", ""]
        if about:
            md += [para(about), ""]
        if cur:
            md += ["**Curriculum**", ""] + [f"{k}. {link(t, cs)}" for k, t in enumerate(cur, 1)] + [""]
    return title, "\n".join(md)


def main():
    OUT.mkdir(exist_ok=True)
    rows = []
    for fn, name in ((developer, "claude-certified-developer-professional"), (architect, "claude-certified-architect-professional")):
        t, md = fn()
        (OUT / f"{name}.md").write_text(re.sub(r"\n{3,}", "\n\n", md).strip() + "\n")
        rows.append((t, name))
    rd = ["# Certification prep paths", "", "Path pages from the Partner Academy, with each lesson linked to its saved copy.", ""]
    rd += [f"{i}. [{t}]({n}.md)" for i, (t, n) in enumerate(rows, 1)]
    (OUT / "README.md").write_text("\n".join(rd) + "\n")
    print("wrote", [n for _, n in rows])


if __name__ == "__main__":
    main()
