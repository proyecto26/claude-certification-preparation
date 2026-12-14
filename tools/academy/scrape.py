"""Extract Claude Academy lessons (text + official video transcripts) to raw Markdown.

Usage: python3 scrape.py <course-slug> [<course-slug> ...]
Reads lesson order from urls.txt (the public sitemap), drives the `academy`
agent-browser session, and writes raw/<course>/<NN>-<lesson>.{json,md}.
"""
import json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).parent
JS = (HERE / "extract.js").read_text()
URLS = [u.strip() for u in (HERE / "urls.txt").read_text().splitlines()]
ICON = re.compile(r"[-]")


def ab(*args, stdin=None, timeout=90):
    r = subprocess.run(["agent-browser", "--session", "academy", *args], input=stdin,
                       capture_output=True, text=True, timeout=timeout)
    return r.stdout


LANGS = ("json|jsonc|bash|sh|shell|zsh|console|python|py|typescript|ts|javascript|js|tsx|jsx|yaml|yml|"
         "toml|text|plaintext|markdown|md|html|css|sql|diff|xml|go|rust|java|ruby|powershell|dockerfile|ini|env")
FENCE_LANG = re.compile(rf"(?m)^({LANGS})\n\n```\n")


def unwrap(text):
    """Join hard-wrapped lines inside each paragraph; keep blank-line paragraph breaks."""
    return "\n\n".join(re.sub(r"\s*\n\s*", " ", p).strip() for p in re.split(r"\n\s*\n", text or "") if p.strip())


def render(r):
    m = r["meta"]
    for v in r["videos"]:
        v["summary"], v["transcript"] = unwrap(v["summary"]), unwrap(v["transcript"])
    out = [f"# {m['title']}", "", f"- Source: {m['url']}", f"- {m['lessonInfo']}" + (f" · {m['duration']}" if m['duration'] else "")]
    if m["objectives"]:
        out += ["", "**By the end, you'll be able to:**", ""] + [f"- {o}" for o in m["objectives"]]
    body = r["md"]
    for i, v in enumerate(r["videos"]):
        block = [f"> Video: **{v['title']}** — https://www.youtube.com/watch?v={v['id']}", "",
                 "**Summary**", "", v["summary"], "", "**Transcript**", "", v["transcript"] or "_(no transcript on page)_"]
        body = body.replace(f"{{{{VIDEO:{i}}}}}", "\n".join(block))
    body = FENCE_LANG.sub(lambda mt: f"```{mt.group(1)}\n", body)
    return ICON.sub("", "\n".join(out) + "\n\n" + body).rstrip() + "\n"


def rerender():
    """Rebuild every raw .md from its saved .json (no browser needed)."""
    for f in sorted((HERE / "raw").glob("*/*.json")):
        f.with_suffix(".md").write_text(render(json.loads(f.read_text())))


def lesson_urls(course):
    pre = f"/courses/{course}/"
    return [u for u in URLS if u.startswith(pre)]


def main():
    for course in sys.argv[1:]:
        outdir = HERE / "raw" / course
        outdir.mkdir(parents=True, exist_ok=True)
        targets = [f"/courses/{course}"] + lesson_urls(course)
        for n, path in enumerate(targets):
            slug = path.rsplit("/", 1)[-1] if n else "_course"
            dest = outdir / f"{n:02d}-{slug}"
            if dest.with_suffix(".md").exists():
                continue
            url = "https://academy.claude.com" + path
            for attempt in range(3):
                ab("open", url)
                ab("wait", "--fn", "document.querySelector('main h1') && !document.querySelector('main article [data-cds=Skeleton]')", timeout=40)
                time.sleep(1.5)
                raw = ab("eval", "--stdin", stdin=JS, timeout=120).strip()
                try:
                    r = json.loads(json.loads(raw))
                    break
                except Exception:
                    print(f"  retry {attempt + 1} {path}: {raw[:120]}", flush=True)
                    time.sleep(3)
            else:
                print(f"FAILED {path}", flush=True)
                continue
            dest.with_suffix(".json").write_text(json.dumps(r, indent=1, ensure_ascii=False))
            dest.with_suffix(".md").write_text(render(r))
            missing = [v["title"] for v in r["videos"] if not v["transcript"] or not v["id"]]
            print(f"{course} {n:02d} {slug}: {len(r['md'])} chars, {len(r['videos'])} videos"
                  + (f", MISSING transcript/id: {missing}" if missing else ""), flush=True)


if __name__ == "__main__":
    main()
