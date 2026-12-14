"""Check that every paragraph/list item of the owner's reviewed notes survives in the new lesson folder.

Usage: python3 -I owner_check.py <owner-file.md> <new-course-folder> [<new-course-folder> ...]

Every sentence (>= 5 words) of every unit (paragraph, list item, table row) of the owner file must appear
verbatim (after verify.norm normalisation) somewhere in the new files: in the lesson body when the course
still says it, or under "### My notes" when the course words it differently or no longer says it.
Short units (< 6 words: headings, labels) are only reported, not failed. Links to YouTube videos are
exempt when that video's transcript is in the folder (the owner replaces links by transcripts).
Mermaid blocks of the owner file must appear verbatim. Exit 1 if any unit fails.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verify import norm, sentences  # same normalisation as verify.py


def grams(t, n=6):
    w = re.findall(r"[a-z0-9']+", norm(t))
    return {tuple(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def words(t):
    return " ".join(re.findall(r"[@#$%/][a-z0-9]+|[a-z0-9]+\+(?![a-z0-9])|[a-z0-9]+", norm(t).replace("'", "")))   # symbols such as @Claude, #channel, /cmd count


def units(md):
    md = re.sub(r"```mermaid.*?```", "", md, flags=re.S)
    out = []
    for block in re.split(r"\n\s*\n", md):
        for line in re.split(r"\n(?=\s*(?:[-*+]|\d+[.)]|#|\|))", block):
            if line.strip():
                out.append(line.strip())
    return out


def main():
    owner = Path(sys.argv[1]).read_text()
    new = "\n\n".join(p.read_text() for d in sys.argv[2:] for p in sorted(Path(d).glob("*.md")))
    nn, ng = norm(new), grams(new)
    nw = words(new)
    fails, short, ok = [], [], 0
    for u in units(owner):
        if re.search(r"\]\(https?://(www\.)?youtu", u):
            ok += 1; continue  # video link replaced by its transcript (checked by verify.py)
        k = norm(u)
        if len(k.split()) < 6:
            (short.append(u) if k not in nn else None); ok += k in nn; continue
        miss = [x for x in sentences(u) if len(norm(x).split()) >= 5 and words(x) not in nw]
        if miss:
            fails.append((0, miss[0]))
        else:
            ok += 1
    for m in re.findall(r"```mermaid.*?```", owner, flags=re.S):
        if norm(m) not in norm(new):
            fails.append((0, "MERMAID BLOCK: " + m[:80]))
    for cov, u in fails:
        print(f"NOT VERBATIM: {u[:160]}")
    for u in short:
        print(f"note (short unit not found verbatim): {u[:100]}")
    print(f"\n{ok} owner units preserved, {len(fails)} missing, {len(short)} short notes")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
