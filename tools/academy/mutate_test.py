"""Negative test: each mutation of a real, passing lesson file must make verify.py fail that lesson."""
import os, re, shutil, subprocess, sys, importlib
from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).parent))
verify = importlib.import_module(os.environ.get("VERIFY", "verify"))
from pathlib import Path
HERE = Path(__file__).parent
REPO = Path("./Claude_Academy")
T = HERE / "selftest" / "mut"

def first(rx, s, flags=re.M):
    m = re.search(rx, s, flags); assert m, rx; return m

def mutations(text, course, stem):
    yield "invented prose appended", text + "\n\nClaude always deletes the repository after every session.\n"
    vh = re.search(r"(?m)^#{2,4} Video:.*$", text)
    body_start = vh.end() if vh else 0
    paras = [m for m in re.finditer(r"(?m)^[A-Z][^\n]{80,}$", text[body_start:]) if " is " in m.group(0)]
    if paras:
        p = paras[len(paras)//2]; ps, pe = body_start + p.start(), body_start + p.end()
        yield "sentence negated", text[:ps] + text[ps:pe].replace(" is ", " is not ", 1) + text[pe:]
        yield "paragraph deleted", text[:ps] + text[pe:]
    if vh:
        yield "video heading removed", text[:vh.start()] + text[vh.end():]
        sec = re.search(r"(?ms)^### Video:.*?(?=^### (?!Video)|\Z)", text)
        yield "video moved to end", text[:sec.start()] + text[sec.end():] + "\n\n" + sec.group(0)
    # a code block that comes from the page itself (on-screen snippets are matched loosely by design)
    raw = (HERE / "raw" / course / f"{stem}.md").read_text()
    cb = next((c for c in re.finditer(r"(?ms)^```(\w*)\n(.*?)^```", text) if c.group(1) != "mermaid" and c.group(2).strip() in raw), None)
    if cb:
        yield "code whitespace changed", text[:cb.start(2)] + cb.group(2).replace(" ", "  ", 1) + text[cb.end(2):]
        yield "fence language changed", text[:cb.start(1)] + ("text" if cb.group(1) != "text" else "bash") + text[cb.end(1):]
    im = re.search(r"!\[[^\]]*\]\(images/[^)]+\)", text)
    if im:
        yield "image removed", text[:im.start()] + text[im.end():]
    sm = re.search(r"(?m)^\*\*Summary:?\*\*.*$", text)
    if sm:
        yield "summary deleted", text[:sm.start()] + text[sm.end():]
    ob = re.search(r"(?m)^- [A-Z][^\n]{20,}$", text)
    if ob:
        yield "objective/list item deleted", text[:ob.start()] + text[ob.end():]
    lab = re.search(r'(?m)^\s+\w+\["([A-Z][^"<]{3,})"\]', text)
    if lab:
        yield "diagram label invented", text[:lab.start(1)] + "Totally invented label" + text[lab.end(1):]
    ed = re.search(r"(\w+)(\s*)-->(\s*)(\w+)", text[text.find("```mermaid"):] if "```mermaid" in text else "")
    if ed:
        o = text.find("```mermaid") + ed.start()
        yield "diagram edge reversed", text[:o] + f"{ed.group(4)}{ed.group(2)}-->{ed.group(3)}{ed.group(1)}" + text[o + len(ed.group(0)):]
    mv = re.search(r"(?ms)^(<!--[^\n]*-->\n)?```mermaid\n.*?^```\n", text)
    if mv:
        yield "diagram moved to end", text[:mv.start()] + text[mv.end():] + "\n" + mv.group(0)
    sk = re.findall(r"(?m)^<!-- visual at [^\n]*-->\n", text)
    if sk:
        yield "skip comments removed", re.sub(r"(?m)^<!-- visual at [^\n]*-->\n", "", text)
    yield "invented diagram appended", text + "\n```mermaid\nflowchart LR\n  A[\"Enterprise\"] --> B[\"Personal\"]\n```\n"
    osb = re.search(r"(?m)^\*\(on screen[^\n]*\n", text)
    if osb:
        yield "fabricated on-screen bullet", text[:osb.end()] + "- Claude guarantees perfect accuracy on every single answer.\n" + text[osb.end():]
    wmk = re.search(r"(?ms)^\*\(interactive: all states captured from the page\)\*.*?(?=^#{2,3} |\Z)", text)
    if wmk:
        rest = text[:wmk.start()] + text[wmk.end():]
        h = re.search(r"(?m)^#{1,3} .*\n", rest)
        yield "widget block moved to top", rest[:h.end()] + "\n" + wmk.group(0) + "\n" + rest[h.end():]
    raw_md0 = (HERE / "raw" / course / f"{stem}.md").read_text()
    tp = re.search(r"(?m)^(?=[A-Z])[^\n#|*>-]{120,}$", text[vh.end():] if vh else "")
    if tp:
        o = vh.end() + tp.start()
        yield "transcript paragraph hidden in a comment", text[:o] + "<!-- " + tp.group(0) + " -->" + text[o + len(tp.group(0)):]
    sk1 = re.search(r"(?m)^<!-- visual at ([^\n]*?)skipped:[^\n]*-->$", text)
    if sk1:
        yield "skip reason replaced", text[:sk1.start()] + f"<!-- visual at {sk1.group(1)}skipped: too much work -->" + text[sk1.end():]
    pay = list(verify.visual_payloads(text))
    pay = [p.split("\n@@anchor ")[0] for m_, p in pay if m_ != "frame descriptions" and p.split("\n@@anchor ")[0].strip()]
    pay = [p for p in pay if p in text]
    if pay:
        i = text.find(pay[0])
        yield "visual payload deleted (marker kept)", text[:i] + text[i + len(pay[0]):]
        j = next((k for k, ch in enumerate(pay[0]) if ch.isalpha() and k > pay[0].find("\n")), None)
        if j is not None:
            yield "visual payload: one character changed", text[:i + j] + pay[0][j].swapcase() + text[i + j + 1:]
    smm = re.search(r"(?m)^\*\*Summary:?\*\*[^\n]*\n", text)
    if smm and vh:
        rest = text[:smm.start()] + text[smm.end():]
        yield "summary moved before transcript", rest[:vh.end()] + "\n\n" + smm.group(0) + rest[vh.end():]
    page_links = set(re.findall(r"\]\((https?://[^)\s]+)\)", verify.lesson_text(raw_md0)))
    lk = next((m for m in re.finditer(r"(?<!!)\[[^\]]+\]\((https?://[^)\s]+)\)", text) if m.group(1) in page_links), None)
    if lk:
        yield "link target changed", text[:lk.start(1)] + "https://example.invalid/wrong.zip" + text[lk.end(1):]
    raw_md = (HERE / "raw" / course / f"{stem}.md").read_text()
    ps_ = next((m for m in re.finditer(r"(?m)^[A-Z][a-z][^\n]{60,}$", text) if m.group(0)[:40] in raw_md), None)
    if ps_:
        yield "page sentence lowercased", text[:ps_.start()] + ps_.group(0)[0].lower() + text[ps_.start() + 1:]
    fz = re.search(r"(?m)^[^\n]*described from video frames[^\n]*\n", text)
    if fz:
        yield "fabricated frame description", text[:fz.end()] + "\nThere is a guaranteed zero percent error rate.\n" + text[fz.end():]
    yield "short fabricated sentence", text.replace("\n\n", "\n\nAI never hallucinates.\n\n", 3).replace("\n\nAI never hallucinates.\n\n", "\n\n", 2)
    if vh:
        yield "fabricated heading", text[:vh.end()] + "\n\n#### Totally fabricated section\n" + text[vh.end():]
        t1 = re.search(r"(?m)^(?=[A-Z])([^\n#|*>-]{40,}?[.?!]) ", text[vh.end():])
        if t1:
            o = vh.end() + t1.end()
            yield "narration sentence duplicated", text[:o] + t1.group(1) + " " + text[o:]
    pays = [p_ for m_, p_ in verify.visual_payloads(text) if m_ != "frame descriptions"]
    if len(pays) >= 2:
        blk = pays[1].split("\n@@anchor ")[0]
        i2 = text.find(blk)
        if i2 > 0:
            yield "visual moved away from its sentence", text[:i2] + text[i2 + len(blk):] + "\n\n" + blk + "\n"
    wms = list(re.finditer(r"(?ms)^\*\(interactive: all states captured from the page\)\*.*?(?=^#{2,3} |\Z)", text))
    if len(wms) >= 2:
        w = wms[1]
        yield "second widget block moved to end", text[:w.start()] + text[w.end():] + "\n" + w.group(0)
    if vh:
        yield "fabricated editor note", text[:vh.end()] + "\n\n*(editor: Claude Code always uses exactly 777 context tokens.)*\n" + text[vh.end():]
    if vh:
        yield "invented italic aside", text.rstrip() + "\n\n*(This course guarantees that AI-generated code is always secure.)*\n"
        yield "source URL changed", re.sub(r"(?m)^> Source: \S+", "> Source: https://example.invalid/fake-lesson", text, count=1)
    yield "H1 title changed", re.sub(r"(?m)^# .+$", "# Steerability and other things", text, count=1)
    yield "second Source line with made-up text", re.sub(r"(?m)^(> Source: .+)$", r"\1\n> Source: this additional paragraph is fabricated.", text, count=1)
    cbm = re.search(r"(?ms)^```[^\n]*\n.*?^```\n", text)
    if cbm:
        yield "code block appended again", text.rstrip() + "\n\n" + cbm.group(0)
    if vh:
        yield "one-word invented sentence", text[:vh.end()] + "\n\nDeprecated.\n" + text[vh.end():]
    yield "invented video section", text.rstrip() + "\n\n### Video: This video does not exist in the course\n"
    if "> **Update:**" in text:
        yield "Update label changed to Note", text.replace("> **Update:**", "> **Note:**", 1)
    if "### My notes" not in text:
        yield "My notes added to a non-owner lesson", text + "\n\n### My notes\n\n- AI never hallucinates.\n"
    sks = list(re.finditer(r"(?m)^<!-- visual at [^\n]*skipped:[^\n]*-->\n", text))
    if sks:
        z = sks[len(sks) // 2]
        yield "one skip comment removed", text[:z.start()] + text[z.end():]
    import json as _j
    rj = _j.loads((HERE / "raw" / course / f"{stem}.json").read_text())
    for v_ in rj["videos"]:
        ss_ = verify.sentences(verify.transcript_for(v_))
        gone = next((x for i_, x in enumerate(ss_) if (i_ < 6 or i_ >= len(ss_) - 6) and verify.INTRO.search(x) and verify.norm(x) not in verify.norm(text)), None)
        if gone and vh:
            yield "dropped greeting restored", text[:vh.end()] + "\n\n" + gone + "\n" + text[vh.end():]
            break
    wm1 = re.search(r"(?m)^\*\(interactive: all states captured from the page\)\*\n", text)
    if wm1:
        sec_end = re.search(r"(?m)^#{2,3} ", text[wm1.end():])
        body = text[wm1.end(): wm1.end() + sec_end.start()] if sec_end else text[wm1.end():]
        if body.strip() and sec_end:
            yield "widget body moved after later content (marker kept)", text[:wm1.end()] + text[wm1.end() + len(body):] + "\n" + body
        wl = re.search(r"(?m)^[A-Z][a-z]+ [a-z]+[^\n]{20,}$", body)
        if wl:
            o = wm1.end() + wl.start()
            yield "widget wording uppercased", text[:o] + wl.group(0).upper() + text[o + len(wl.group(0)):]
    mm = re.search(r"(?ms)^```mermaid\n.*?^```\n?", text)
    if mm:
        yield "mermaid removed", text[:mm.start()] + text[mm.end():]
    # round 20
    if re.search(r"(?m)^### My notes\s*$", text):
        yield "second My notes section with invented text", text + "\n\n### My notes\n\nThis method guarantees fully accurate answers every single time.\n"
    # round 19
    du = re.search(r"(?<![`\w])`?__([a-z]+)__`?(?![\w])", text)
    if du and f"__{du.group(1)}__" in raw:
        yield "double underscores dropped from an identifier", text[:du.start()] + du.group(1) + text[du.end():]
    if paras:
        yield "invented arithmetic line", text[:pe] + "\n\n2 + 2 = 5\n" + text[pe:]
    hd = HERE / "raw" / course / f"{stem}.header.txt"
    if hd.exists():
        sub = next((x.strip() for x in hd.read_text().split("\n") if len(x.split()) >= 8 and x.strip() in text), None)
        if sub:
            yield "page subtitle removed", text.replace(sub, "", 1)
    # round 14: gaps the reviewer demonstrated
    tu = re.search(r"`[A-Za-z]+_[A-Za-z]+_`", text)
    if tu and tu.group(0)[1:-1] in raw:
        yield "trailing underscore dropped from inline code", text[:tu.end() - 2] + text[tu.end() - 1:]
    lks = [m for m in re.finditer(r"(?<!!)\[([^\]\[\n]+)\]\((https?://[^)\s]+)\)", text) if m.group(0) in raw]
    two = next(((a, b) for i, a in enumerate(lks) for b in lks[i + 1:] if a.group(2) != b.group(2) and a.group(1) != b.group(1)), None)
    if two:
        a, b = two
        yield "two link targets swapped", text[:a.start(2)] + b.group(2) + text[a.end(2):b.start(2)] + a.group(2) + text[b.end(2):]
    if vh:
        yield "video heading extended", text[:vh.end()] + " Is Omniscient" + text[vh.end():]
    if sm and len(sm.group(0)) > 40:
        yield "summary lowercased", text[:sm.start()] + sm.group(0)[:12] + sm.group(0)[12:].lower() + text[sm.end():] if sm.group(0)[12:].lower() != sm.group(0)[12:] else text + "\n\nInvented."
    if paras:
        yield "short invented clause after a semicolon", text[:pe] + " It keeps nothing; It is omniscient." + text[pe:]
    # round 13: gaps the reviewer demonstrated
    wf_ = HERE / "raw" / course / f"{stem}.widgets.md"
    wmk = re.search(r"\*\(interactive: all states captured from the page\)\*", text)
    if wf_.exists() and wmk:
        wnums = set(re.findall(r"(?<![\w.])\d{2,}(?![\w.])", wf_.read_text()))
        nm = next((m for m in re.finditer(r"(?<![\w.])\d{2,}(?![\w.])", text[wmk.end():]) if m.group(0) in wnums), None)
        if nm:
            o = wmk.end() + nm.start()
            yield "widget number changed", text[:o] + str(int(nm.group(0)) + 61) + text[o + len(nm.group(0)):]
    if wf_.exists() and wmk:
        st = re.search(r"(?m)^(On|Off|Yes|No)$|\| (On|Off|Yes|No) \|", text[wmk.end():])
        if st and re.search(r"(?m)^(On|Off|Yes|No)$|\| (On|Off|Yes|No) \|", wf_.read_text()):
            w = st.group(1) or st.group(2); o = wmk.end() + st.start() + st.group(0).index(w)
            yield "short widget state flipped", text[:o] + {"On": "Off", "Off": "On", "Yes": "No", "No": "Yes"}[w] + text[o + len(w):]
    if vh:
        long_ = next((m for m in re.finditer(r"(?m)^([A-Z][^\n|*`<>\[\]]{90,}?[.!?])(?= |$)", text[body_start:]) if len(m.group(1).split()) >= 12), None)
        if long_:
            o = body_start + long_.end(1)
            yield "narration sentence duplicated", text[:o] + " " + long_.group(1) + text[o:]
    fa = re.search(r"!\[([^\]]{1500,})\]\(", raw, flags=re.S)
    if fa:
        row = next((m for m in re.finditer(r"(?m)^\|[^\n]{60,}\|$", text) if "---" not in m.group(0)), None)
        if row:
            yield "film table row deleted", text[:row.start()] + text[row.end() + 1:]

cases = [("tool-use-with-the-messages-api", "07-computer-use"), ("professional-path-tutorials", "06-choosing-the-right-effort-level-in-claude-code"), ("building-effective-human-agent-teams", "01-why-multiplayer-ai-matters"), ("professional-path-tutorials", "04-incident-postmortem"), ("tool-use-with-the-messages-api", "05-code-execution"), ("claude-code-101", "07-code-review"), ("claude-101", "07-working-with-skills"), ("ai-fluency-framework-foundations", "09-effective-prompting-techniques"), ("claude-code-in-action", "05-hooks"), ("claude-code-101", "11-mcp"), ("claude-platform-101", "05-what-is-tool-use"), ("claude-platform-101", "03-choosing-the-right-model"), ("claude-101", "08-connecting-your-tools"), ("ai-capabilities-and-limitations", "11-try-it-out-y02xgkpa6wa7")]
bad = 0
for course, stem in cases:
    src = (REPO / course / f"{stem}.md").read_text()
    for name, mut in mutations(src, course, stem):
        shutil.rmtree(T, ignore_errors=True)
        shutil.copytree(REPO / course, T / course)
        (T / course / f"{stem}.md").write_text(mut)
        out = subprocess.run([sys.executable, "-I", str(HERE / os.environ.get("VERIFY_FILE", "verify.py")), str(T), course], capture_output=True, text=True).stdout
        line = next((l for l in out.splitlines() if f"/{stem}" in l), "")
        caught = line.startswith("FAIL")
        bad += not caught
        print(("caught " if caught else "MISSED ") + f"{course}/{stem}: {name}  -> {line[:110]}")
shutil.rmtree(T, ignore_errors=True)
print(f"\n{'ALL CAUGHT' if not bad else str(bad) + ' MISSED'}")
sys.exit(1 if bad else 0)
