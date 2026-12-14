"""Download page images into the repo and place them in the lesson files at their page position.

For every `![alt](https://academy.claude.com/assets/media/<hash>.<ext>)` in raw/<course>/NN-<slug>.md:
  - download <url>?w=800 to Claude_Academy/<course>/images/<hash[:12]>.<ext> (once)
  - in Claude_Academy/<course>/NN-<slug>.md: if the image (by hash) is already referenced, point it at the
    local file; otherwise insert `![alt](images/<file>)` after the paragraph that precedes it on the page
    (matched by that paragraph's last 8 words), or after the lesson's header block if it opens the page.
Prints what it did; exits 1 if an image could not be placed.
"""
import re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from verify import norm

REPO = Path("./Claude_Academy")
IMG = re.compile(r"!\[([^\]]*)\]\((https://academy\.claude\.com/assets/media/([0-9a-f]+)\.(\w+))\)")


def tail_key(par, n=8):
    w = norm(par).split()
    return " ".join(w[-n:]) if w else ""


def main():
    bad = 0
    for raw in sorted((HERE / "raw").glob("*/*.md")):
        src = raw.read_text()
        if not IMG.search(src):
            continue
        course, stem = raw.parent.name, raw.stem
        if len(sys.argv) > 1 and course not in sys.argv[1:]:
            continue
        lf = REPO / course / f"{stem}.md"
        if not lf.exists():
            continue  # course landing pages etc.
        dst = lf.read_text()
        (REPO / course / "images").mkdir(exist_ok=True)
        blocks = re.split(r"\n\s*\n", src)
        for bi, b in enumerate(blocks):
            m = IMG.search(b)
            if not m:
                continue
            alt, url, h, ext = m.groups()
            fname = f"{h[:12]}.{ext}"
            local = REPO / course / "images" / fname
            if not local.exists():
                subprocess.run(["curl", "-sfL", "-o", str(local), url + "?w=800"], check=True)
            ref = f"![{alt}](images/{fname})"
            if h in dst or f"images/{fname}" in dst:                       # writer already included it (remote URL) -> localize
                dst = re.sub(rf"!\[[^\]]*\]\([^)]*{h}[^)]*\)", lambda _: ref, dst)
                print(f"localized {course}/{stem}: {fname}")
                continue
            # find the closest preceding text block that exists in the lesson file
            placed = False
            for pj in range(bi - 1, -1, -1):
                prev = blocks[pj]
                if IMG.search(prev) or not norm(prev):
                    continue
                key = tail_key(prev)
                lines = dst.split("\n")
                acc = ""
                for li, line in enumerate(lines):
                    acc = norm(line)
                    if key and key in norm(" ".join(lines[max(0, li - 6):li + 1])):
                        # insert after the end of this paragraph/list
                        k = li
                        while k + 1 < len(lines) and lines[k + 1].strip() and not lines[k + 1].startswith("#"):
                            k += 1
                        lines.insert(k + 1, "\n" + ref)
                        dst = "\n".join(lines)
                        placed = True
                        break
                if placed:
                    break
                if pj < bi - 3:
                    break
            if not placed:
                # page opens with the image -> after the header block (title + source line)
                if bi <= 3:
                    dst = re.sub(r"(\A# .*\n(?:>.*\n|\s*\n)*)", lambda mm: mm.group(1) + ref + "\n\n", dst, count=1)
                    placed = True
            print(("placed   " if placed else "UNPLACED ") + f"{course}/{stem}: {fname}  «{alt[:60]}»")
            bad += not placed
        lf.write_text(dst)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
