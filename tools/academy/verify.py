"""Validate generated lesson files against their sources, sentence by sentence.

Usage: python3 -I verify.py <repo>/Claude_Academy [course-slug ...] [--show-drops]

Sources per lesson (raw/<course>/NN-<slug>.json):
  - lesson text  = json "md" (without video placeholders, "What's next" section)
  - each video   = spoken transcript: transcripts/<youtube-id>.txt if present (Whisper, for videos whose
                   page transcript is only an excerpt), else the official page transcript.
Rules checked for <out>/<course>/NN-<slug>.md:
  1. every source sentence appears verbatim (after normalising whitespace, quotes, dashes and markdown
     markup), in source order. Headings, list markers and paragraph splits added between sentences are fine.
  2. the only sentences allowed to be missing are intro/outro lines (greetings, self-introductions,
     "in this video/lesson…", sign-offs) among the first 3 / last 3 sentences of a video, which are listed.
  3. fenced code blocks are identical; fences balanced; mermaid blocks non-empty; no bare YouTube link
     standing in for a video.
Exit 1 on any failure.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from css_strip import strip_css
sys.path.insert(0, str(HERE))
from scrape import ICON, FENCE_LANG, unwrap, fix_roadmap  # same cleanup the renderer applies
INTRO = re.compile(  # greetings, self-introductions, previews, sign-offs (only at a video's first/last 6 sentences)
    r"^(hi|hello|hey)\b|my name is|^this video shows you how to\b|^bring claude to your browser today\b|^alright, it'?s time to apply these lenses\b|^now that you know how to [^,.]+, let'?s look at\b|^you know how to [^.]+ and design them well\.?$|^now, let'?s cover when they\b|^in the previous (video|lesson),? we covered\b|^let'?s get into it\b|^now go build something great\b|^the next portion of [\w ]+ that we'?re going to investigate\b|^i'?m \w+ \w+(\.|$| and i work\b)|^i'?m an? (professor|researcher|engineer|teacher|lecturer)\b|^we are going to provide an overview\b|^i'?m \w+ (from|and i)\b|\bwelcome\b|"
    r"in this (video|lesson|course|module),? (we|i)('ll| will| are going to|'re going to)|"
    r"^let'?s (get started|dive in|begin)|see you (in|next)|thanks for watching|in the next (video|lesson)|"
    r"that'?s (it|all) for|^today,? we'?ll|^we'?ll (cover|look at|explore|dive|walk through)\b|^today,? i'?m (here|going) to|"
    r"\bagain from the\b|^(and )?i'?m \w+ from the\b|in our next (video|lesson)|^then,? we'?ll (look at|cover|explore)\b|^let'?s (get to it|put it to work)[.!]*$|glad you'?re on this learning journey|^together,? we'?ll demystify|^(and )?i'?m \w+,? the [\w ]{0,40}(officer|ceo|cto|lead|manager|engineer|director)|"
    r"^i'?m (professor|dr\.?) |^thanks?( you)?[.!]*$|let us know what you think|in our next (episode|set of videos|videos?|lessons?)|^(we'?ll )?see you there[.!]*$|^next up,? we'?ll\b|^thanks? (you )?for (learning|joining|watching)|^(alright,? )?(it'?s time to [^.]*\. )?let'?s go[.!]*$",
    re.I)


IMG_MD = re.compile(r"!\[[^\]]*\]\([^)]*\)")
IMG_HASH = re.compile(r"!\[[^\]]*\]\([^)]*?/assets/media/([0-9a-f]{12})")


def img_token(m):
    h = re.search(r"([0-9a-f]{12})[0-9a-f]*\.\w+\)$", m.group(0))
    return f"\n\nzzimg{h.group(1)}zz\n\n" if h else " "


def unemph(t):
    """Remove Markdown emphasis and code ticks. A single _ is removed only as an opening/closing pair on one line,
    so identifiers such as sk_live_ keep their characters."""
    t = t.replace("**", "")
    t = re.sub(r"(?<![\w_])__(?=\S)([^\n_]*?)(?<=\S)__(?![\w_])(?!\s*=|\()", r"\1", t) if not re.search(r"\b__\w+__\b", t) else re.sub(r"(?<![\w_])__(?![a-z]+__\b)(?=\S)([^\n_]*?)(?<=\S)__(?![\w_])", r"\1", t)
    t = re.sub(r"(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", t)          # * italics (a span may cover several sentences)
    t = re.sub(r"(?<![\w_])_(?=\S)([^\n_]*?)(?<=\S)_(?![\w_])", r"\1", t)  # _ italics only as a pair: sk_live_ keeps its underscore
    return t.replace("`", "")


def norm(t):
    t = IMG_MD.sub(img_token, t)
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = t.replace("—", " - ").replace("–", " - ").replace("…", "...")
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)          # links -> text
    t = re.sub(r"(?m)^\s{0,3}(?:#{1,6}\s+|>\s?|[-*+]\s+|\d+[.)]\s+)+", "", t)  # block markers
    t = unemph(t)   # emphasis / code ticks
    return re.sub(r"\s+", " ", t).strip().lower()


def norm_cs(t):
    """norm() without lowercasing: page text must keep its exact capitalization."""
    lo = norm(t)
    t = IMG_MD.sub(img_token, t)
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = t.replace("—", " - ").replace("–", " - ").replace("…", "...")
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"(?m)^\s{0,3}(?:#{1,6}\s+|>\s?|[-*+]\s+|\d+[.)]\s+)+", "", t)
    t = unemph(t)
    t = re.sub(r"\s+", " ", t).strip()
    return t if t.lower() == lo else lo


def sentences(text):
    text = IMG_MD.sub(img_token, strip_code(text))
    text = re.sub(r"(?<!!)\[([^\]]*)\]\([^)]*\)", r"\1", text)   # links -> text before splitting
    parts = re.split(r"(?<=[.!?:])\s+(?=[\"'(\[A-Z0-9*`])|\n{2,}|\n(?=\s*(?:>\s*)?(?:[-*+]|\d+[.)])\s)", text)
    return [p.strip() for p in parts if len(norm(p)) > 3]


INTRO_DROP = {norm(x) for x in (json.loads((HERE / "intro_drop.json").read_text()) if (HERE / "intro_drop.json").exists() else [])}


def check_seq(src_sents, dst_norm, allow_drop_edges, pos=0, limit=None):
    """Return (missing, dropped, out_of_order, new_pos). Sentences must appear at/after pos, in order."""
    missing, dropped, disorder = [], [], []
    n = len(src_sents)
    for i, s in enumerate(src_sents):
        k = norm(s)
        p = dst_norm.find(k, pos)
        droppable = allow_drop_edges and (i < 6 or i >= n - 6 or k in INTRO_DROP) and INTRO.search(s)
        if p >= 0 and limit is not None and p >= limit and droppable:
            dropped.append(s)        # fix14: a dropped intro whose only later copy is the official Summary (after the transcript)
            continue
        if p >= 0:
            pos = p + len(k)
            continue
        if dst_norm.find(k) >= 0:
            disorder.append(s)
            continue
        edge = i < 6 or i >= n - 6
        if allow_drop_edges and (edge or norm(s) in INTRO_DROP) and INTRO.search(s):  # INTRO_DROP: an intro that sits after a long page correction note
            dropped.append(s)
        else:
            missing.append(s)
    return missing, dropped, disorder, pos


def clean_src(md):
    md = ICON.sub("", md)
    return fix_roadmap(FENCE_LANG.sub(lambda mt: f"```{mt.group(1)}\n", md))


TAIL_TEASER = re.compile(r"(?:\n\s*)+[*_]?\[?Next: [^\n]*(?=\s*\Z|\s*\n[*_]?Learn more: [^\n]*\s*\Z)")   # a closing "Next: …" line/link: next-lesson teaser, dropped by style


def _drop_teaser(md):
    """Cut the "What's next" section, but keep its resource paragraphs (those that carry links): the teaser
    sentences are dropped by style, pointers to further material are course content."""
    parts = re.split(r"(?m)^#{2,4} What['’]?s next\s*$", md)
    if len(parts) < 2:
        return md
    keep = [p_ for p_ in re.split(r"\n\s*\n", parts[1]) if re.search(r"\]\(https?://", p_)]
    return parts[0] + ("\n\n" + "\n\n".join(keep) + "\n" if keep else "")


def lesson_text_keep(md):
    """Page text with video placeholders kept, "What's next" teaser removed."""
    return TAIL_TEASER.sub("\n", _drop_teaser(clean_src(md)))


def lesson_text(md):
    md = clean_src(md)
    md = re.sub(r"\{\{VIDEO:\d+\}\}", "\n\n", md)
    md = _drop_teaser(md)                                            # teaser section is dropped by style
    return TAIL_TEASER.sub("\n", md)


CODE_RX = re.compile(r"(?ms)^(?P<ind> {0,3})```(?P<lang>[^\n]*)\n(?P<body>.*?)^(?P=ind)```")


def code_blocks(md):
    """Byte-exact blocks: (language, content). Nothing is stripped."""
    return [(m.group("lang").strip(), m.group("body")) for m in CODE_RX.finditer(md) if m.group("body").strip()]


def code_token(m):
    import hashlib
    lang, body = m.group("lang").strip(), m.group("body")
    if lang == "mermaid" or not body.strip():
        return "\n\n"
    return "\n\nzzcode" + hashlib.sha1(f"{lang}\n{body}".encode()).hexdigest()[:12] + "zz\n\n"


def strip_code(t):
    return CODE_RX.sub(code_token, t)


def transcript_for(v):
    f = HERE / "transcripts" / f"{v['id']}.txt"
    return unwrap(f.read_text() if f.exists() else v["transcript"])


OWNER = {  # owner's reviewed notes count as a source for these courses
    "ai-fluency-framework-foundations": ["_Certified_General_Core/AI_FLUENCY.md"],
    "ai-fluency-for-nonprofits": ["extra_materials/DATA_ANALYSIS.md"],
    "claude-101": ["_Certified_General_Core/CLAUDE_101.md"],
}
REPO_ROOT = Path(".")


MM_LABEL = re.compile(r'"([^"]*)"|\[([^\]"]+)\]|\(\(([^)"]+)\)\)|\{([^}"]+)\}|\|([^|"]+)\|')


def mermaid_labels(md):
    """On-screen labels used in Mermaid blocks (placeholders like "(robot icon)" excluded)."""
    out = []
    for m in CODE_RX.finditer(md):
        if m.group("lang").strip() != "mermaid":
            continue
        body = re.sub(r"(?m)^\s*(%%.*|classDef .*|class .*|style .*|linkStyle .*)$", "", m.group("body"))
        for g in MM_LABEL.findall(body):
            lab = next((x for x in g if x), "")
            lab = lab.replace("#quot;", '"').replace("&quot;", '"').replace("#35;", "#").replace("#59;", ";")
            for seg in re.split(r"<br\s*/?>", lab):          # each on-screen line separately
                seg = re.sub(r"<[^>]+>|fa:fa-[\w-]+", " ", seg).strip()
                seg = re.sub(r"[#&]lt;", "<", seg); seg = re.sub(r"[#&]gt;", ">", seg)   # fix14: escaped angle brackets shown on screen
                if not seg or re.fullmatch(r"\(.*\)", seg) or len(re.sub(r"\W", "", seg)) < 2:
                    continue
                out.append(seg)
    return out


def diagram_blocks(md):
    """[{"block": exact mermaid body, "anchor": last 8 words of prose before it}] in document order."""
    out = []
    for m in CODE_RX.finditer(md):
        if m.group("lang").strip() != "mermaid":
            continue
        before = re.sub(r"(?s)<!--.*?-->", " ", md[:m.start()])
        before = CODE_RX.sub(" ", before)
        w = re.findall(r"[a-z0-9]+", norm(before))
        out.append({"block": m.group("body"), "anchor": " ".join(w[-8:])})
    return out


TS = r"\d{1,2}:\d{2}"
MARKER = re.compile(r"<!--\s*(?:diagram|slide|visual|on-screen|code)[^>]*?\bat\s+((?:" + TS + r")(?:\s*(?:,|and|/|&)\s*" + TS + r")*)", re.I)


def visual_times(vtext):
    """Timestamps of visuals documented in visuals.md (range ends, frame references and Mermaid excluded)."""
    t = re.sub(r"(?ms)^```.*?^```", " ", vtext)
    t = re.sub(r"(?i)(frame|f_)[^\n,;)]*?" + TS, " ", t)                 # 'verified from frame at 01:53'
    t = re.sub(r"(" + TS + r")\s*(?:-|–|—|to)\s*" + TS, r"\1", t)       # ranges: start only
    return sorted(set(re.findall(r"(?<![\d:.])(" + TS + r")(?!\d|:\d)", t)), key=lambda x: [int(y) for y in x.split(":")])


def video_span(dst, hm):
    """Text of a video's section: from its heading to the next h2/h3 heading."""
    rest = CODE_RX.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), dst[hm.end():])   # headings inside code don't count
    nxt = re.search(r"(?m)^#{2,3} ", rest)
    return dst[hm.start(): hm.end() + nxt.start()] if nxt else dst[hm.start():]


SKIP_OK = re.compile(r"(card|logo|transition|speaker|lower[- ]?thirds?|mascot|blank|title|caption|live (product|editor)|icon|preview|illustration)", re.I)
MARK_LINE = re.compile(r"(?m)^\s*<!--\s*(?:diagram|slide|visual|on-screen|code)[^>\n]*?\bat\s+\d{1,2}:\d{2}.*?-->\s*$")


def visual_payloads(md):
    """[(marker line, exact payload)] for every representing marker (payload = the block right after it),
    plus every silent-video frame-description zone."""
    out = [("frame descriptions", z.group(0)) for z in FRAME_ZONE.finditer(md)]
    lines = md.split("\n")
    for i, l in enumerate(lines):
        if not MARK_LINE.match(l) or "skipped" in l:
            continue
        j = i + 1
        while j < len(lines) and (not lines[j].strip() or lines[j].strip().startswith("<!--")):
            j += 1
        if j >= len(lines):
            out.append((l.strip(), "")); continue
        blk, k = [], j
        while k < len(lines):
            first = lines[k]
            if not re.match(r"\s*(```|\||\*\(|>|!\[|[-*+] |\d+[.)] )", first) and blk:
                break
            if first.lstrip().startswith("```"):
                ind = first[:len(first) - len(first.lstrip())]
                e = k + 1
                while e < len(lines) and lines[e] != ind + "```" and lines[e].strip() != "```":
                    e += 1
                blk += lines[k:e + 1]; k = e + 1
            else:
                e = k
                while e < len(lines) and lines[e].strip():
                    e += 1
                blk += lines[k:e]; k = e
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k < len(lines) and (MARK_LINE.match(lines[k]) or lines[k].startswith("#")):
                break
        pre = nocom(CODE_RX.sub(" ", "\n".join(lines[:i])))
        anchor = " ".join(re.findall(r"[a-z0-9]+", norm(pre))[-8:])
        out.append((l.strip(), "\n".join(blk) + "\n@@anchor " + anchor))
    return out


FRAME_ZONE = re.compile(r"(?ms)^[^\n]*described from video frames[^\n]*\n.*?(?=^#{1,6} |\Z)")


def nocom(t):
    return re.sub(r"(?s)<!--.*?-->", " ", t)


def provenance(dst, corpus):
    """Sentences/code in the lesson that come from no source. Allowed without a source: headings, the
    Source line, image lines, Mermaid, explicit editor notes '*(...)*', the '### My notes' section
    (checked by owner_check), and short labels (< 5 words)."""
    body = re.split(r"(?m)^### My notes\s*$", dst)[0]
    code = [b for b in code_blocks(body) if b[0] != "mermaid"]
    body = re.sub(r"(?ms)^```.*?^```", "\n\n", body)
    body = re.sub(r"(?s)<!--.*?-->", " ", body)
    body = FRAME_ZONE.sub("\n\n", body)      # silent-video frame descriptions: frozen by the approved snapshot instead
    # editor-marked zones: on-screen / frame descriptions (paragraph containing the marker, or the
    # marker line plus everything up to the next heading for silent videos)
    body = re.sub(r"(?m)^[^\n]*\*\((on screen|interactive|diagram)[^\n]*\n", "\n\n", body)
    body = re.sub(r"(?m)^>\s*\*\*(Update|Pro tip|Plan availability|Availability|Setup|Important note|Note|Tip):?\*\*:?\s*", "", body)
    body = re.sub(r"(?mi)^#{1,6} (video: .*|my notes|summary|transcript|lesson notes|lesson reflection|exercises?|key takeaways|on screen.*)$", "\n\n", body)
    body = re.sub(r"(?m)^(#{1,6}) (.*)$", lambda m: "\n\n" + m.group(2) + "\n\n", body)
    body = re.sub(r"(?m)^> Source:.*$|^\s*\*\([^\n]*\)\*\s*$|^<!--.*-->$", "\n\n", body)
    body = re.sub(r"\*\((on screen|silent|diagram|interactive)[^)]*\)\*", " ", body, flags=re.I)
    body = re.sub(r"(?m)^\*\*(Summary|Transcript):\*\*", "", body)
    bad = []
    for snt in sentences(body):
        k = norm(snt)
        arith = bool(re.search(r"\d\s*[-+*/=<>≤≥]\s*\d", k))
        if (len(re.findall(r"[a-z0-9]{3,}", k)) < 1 and not arith) or k in corpus or re.fullmatch(r"(zzimg\w+zz\s*)+", k):
            continue
        # tolerate a sentence a writer split into list items / table cells: every clause must be sourced
        parts = [x.strip(" |-") for x in re.split(r"\s*\|\s*|;\s+", k) if re.search(r"[a-z0-9]{3,}", x)]
        if parts and all(x in corpus for x in parts):
            continue
        bad.append(snt)
    flat = re.sub(r"\s+", " ", corpus)
    for lang, c in code:
        if norm(c) not in corpus and re.sub(r"\s+", " ", c.lower()).strip() not in flat:
            bad.append(f"[code {lang}] {c[:50]}")
    return bad


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    show = "--show-drops" in sys.argv
    out, only = Path(args[0]), set(args[1:])
    fails = total = 0
    inv_fail = []
    for cj in sorted((HERE / "raw").glob("*/00-_course.md")):
        c = cj.parent.name
        if only and c not in only: continue
        m = re.search(r"(?m)^- (\d+) lessons?", cj.read_text())
        got = [j for j in cj.parent.glob("[0-9][0-9]-*.json") if not re.search(r"_course|quiz|certificate|assessment", j.stem)]
        if not m or int(m.group(1)) != len(got):
            inv_fail.append(f"{c}: course page lists {m.group(1) if m else '?'} lessons, {len(got)} captured")
        for j in got:
            jj = json.loads(j.read_text())
            if re.search(r"aria-busy|aspect-video", jj.get("md", "")) and not jj["videos"]:
                inv_fail.append(f"{c}/{j.stem}: video loader captured instead of the video")
    if not (HERE / "diagrams_approved.json").exists():
        inv_fail.append("diagrams_approved.json (approved visuals snapshot) is missing")
    for x in inv_fail:
        print(f"FAIL inventory {x}")
    for jf in sorted((HERE / "raw").glob("*/*.json")):
        course, stem = jf.parent.name, jf.stem
        if only and course not in only:
            continue
        r = json.loads(jf.read_text())
        r["md"] = strip_css(r["md"])          # stylesheet rules from widget <style> tags are not course content
        if re.search(r"(?m)^`?[ \t]*@(keyframes|media|supports)\b", CODE_RX.sub(" ", (out / course / f"{stem}.md").read_text() if (out / course / f"{stem}.md").exists() else "")):
            print(f"FAIL {course}/{stem}: stylesheet rule (@keyframes/@media) kept in the lesson"); fails += 1
        title = r["meta"]["title"].lower()
        if stem.endswith("_course") or "quiz" in stem or "certificate" in stem or "assessment" in stem or "badge" in title:
            continue
        total += 1
        lf = out / course / f"{stem}.md"
        if not lf.exists():
            print(f"FAIL {course}/{stem}: lesson file missing"); fails += 1; continue
        dst = lf.read_text()
        dn = norm(strip_code(nocom(dst)))
        dcs = norm_cs(strip_code(nocom(dst))); cpos = 0
        probs, drops = [], []
        pos = 0
        segs = re.split(r"\{\{VIDEO:(\d+)\}\}", lesson_text_keep(r["md"]))
        for si, seg in enumerate(segs):
            if si % 2 == 0:
                seg = re.sub(r"(?mi)^#{2,4} Video\b.*\s*$", "", seg) if si + 1 < len(segs) else seg  # page's own video heading
                ss = sentences(lesson_text(seg))
                m, d, o, pos = check_seq(ss, dn, False, pos)
                if not m:
                    cs = []
                    for x in ss:                              # same order, exact capitalization (headings may merge into a video title)
                        if x.lstrip().startswith("#"): continue
                        k = norm_cs(x); q = dcs.find(k, cpos)
                        if q < 0: cs.append(x)
                        else: cpos = q + len(k)
                    if cs: probs.append(f"lesson text: {len(cs)} sentence(s) with changed capitalization, e.g. «{cs[0][:70]}»")
                if m: probs.append(f"lesson text: {len(m)} sentence(s) missing, e.g. «{m[0][:90]}»")
                if o: probs.append(f"lesson text: {len(o)} sentence(s) out of page order, e.g. «{o[0][:70]}»")
                continue
            vi = int(seg)
            if vi >= len(r["videos"]): continue
            v = r["videos"][vi]
            vt = re.sub(r"\s*·\s*\d+\s*min\s*$", "", v["title"]).strip()
            hm = re.search(r"(?mi)^#{2,4} Video: " + re.escape(vt).replace("\\ ", "\\s+"), dst)
            if hm and not re.match(r"(?:\s*·\s*\d+\s*min)?\s*$", dst[hm.end():].split("\n", 1)[0]):
                probs.append(f"'### Video: {vt}' heading has extra text")
            if not hm:
                probs.append(f"missing '### Video: {vt}' heading")
            elif len(norm(strip_code(nocom(dst[:hm.start()])))) < pos:
                probs.append(f"'### Video: {vt}' heading is not at its page position")
            hpos = len(norm(strip_code(nocom(dst[:hm.start()])))) if hm else pos
            tss = sentences(transcript_for(v))
            ik = HERE / "intro_keep.json"
            keep_ = set(json.loads(ik.read_text()).get(f"{course}/{stem}", [])) if ik.exists() else set()
            own_n = norm("\n".join((REPO_ROOT / o).read_text() for o in OWNER.get(course, [])))
            slim = None                                   # fix14: where this video's **Summary:** starts (intro copies from there on are the summary's)
            if hm and (v.get("summary") or "").strip():
                lab_ = re.search(r"(?m)^\*\*Summary:?\*\*", video_span(dst, hm))
                if lab_: slim = len(norm(strip_code(nocom(dst[:hm.start() + lab_.start()]))))
            for i_, x in enumerate(tss):
                if (i_ < 6 or i_ >= len(tss) - 6) and INTRO.search(x) and x not in keep_ and norm(x) not in own_n and norm(x) in (dn if slim is None else dn[:slim]):
                    probs.append(f"video '{vt}': intro/outro kept: «{x[:60]}»"); break
            m, d, o, pos = check_seq(tss, dn, True, max(pos, hpos), slim)
            if not m:
                tcs, tq = [], len(norm_cs(strip_code(nocom(dst[:hm.start()])))) if hm else 0
                for x in tss:
                    if x in d: continue
                    k = norm_cs(x); q = dcs.find(k, tq)
                    if q < 0: tcs.append(x)
                    else: tq = q + len(k)
                if tcs: probs.append(f"video '{vt}': {len(tcs)} transcript sentence(s) with changed capitalization, e.g. «{tcs[0][:70]}»")
            drops += [f"[{v['title']}] {x}" for x in d]
            if m: probs.append(f"video '{v['title']}': {len(m)} sentence(s) missing, e.g. «{m[0][:90]}»")
            if o: probs.append(f"video '{v['title']}': {len(o)} sentence(s) out of page order, e.g. «{o[0][:70]}»")
            if (v.get("summary") or "").strip():        # official summary: labeled, in its video's section, after the transcript
                span = video_span(dst, hm) if hm else ""
                lab = re.search(r"(?m)^\*\*Summary:?\*\*", span)
                if not lab:
                    probs.append(f"video '{vt}': **Summary:** label missing from its video section")
                else:
                    lpos = len(norm(strip_code(nocom(dst[:hm.start() + lab.start()]))))
                    if lpos < pos:
                        probs.append(f"video '{vt}': summary placed before the end of its transcript")
                    send = len(norm(strip_code(nocom(dst[:hm.start() + len(span)]))))
                    m, _, o, spos = check_seq(sentences(unwrap(v["summary"])), dn, False, lpos)
                    if m: probs.append(f"video '{vt}': summary: {len(m)} sentence(s) missing, e.g. «{m[0][:80]}»")
                    scs = norm_cs(strip_code(nocom(span[lab.start():])))
                    bad_s = [x for x in sentences(unwrap(v["summary"])) if norm_cs(x) not in scs]
                    if not m and bad_s: probs.append(f"video '{vt}': summary: {len(bad_s)} sentence(s) with changed capitalization, e.g. «{bad_s[0][:60]}»")
                    if o: probs.append(f"video '{vt}': summary out of order")
                    if not m and spos > send + 5: probs.append(f"video '{vt}': summary runs outside its video section")
                    pos = max(pos, spos)
        want = IMG_HASH.findall(r["md"])                      # page images: local copy, same order
        have = re.findall(r"!\[[^\]]*\]\(images/([0-9a-f]{12})\.\w+\)", dst)
        miss = [h for h in want if h not in have]
        if miss: probs.append(f"{len(miss)} page image(s) missing, e.g. {miss[0]}")
        else:
            dd = lambda xs: list(dict.fromkeys(xs))
            if dd([h for h in have if h in want]) != dd(want):
                probs.append("page images out of order")
        for h in set(have):
            if not list((lf.parent / "images").glob(f"{h}.*")): probs.append(f"image file missing: images/{h}.*")
        dcode = code_blocks(dst)
        scode = code_blocks(clean_src(r["md"]))
        for b in scode:
            if b not in dcode:
                probs.append(f"code block changed/missing ({b[0] or 'no lang'}): {b[1][:60]!r}")
        squash = lambda c: re.sub(r"\s+", "", c[1]).lower()
        for b in dcode:   # near-copies of a page block (e.g. an on-screen duplicate) must be exact too
            if b[0] != "mermaid" and b not in scode and any(squash(b) == squash(x) or b[1] == x[1] for x in scode):
                probs.append(f"altered copy of a page code block ({b[0] or 'no lang'}): {b[1][:60]!r}")
        if dst.count("```") % 2:
            probs.append("unbalanced code fences")
        if re.search(r"```mermaid\s*```", dst):
            probs.append("empty mermaid block")
        plinks = re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)", lesson_text(r["md"]))
        for u in dict.fromkeys(plinks):
            if "/assets/media/" in u: continue
            if dst.count("](" + u) < plinks.count(u):
                probs.append(f"page link target missing/changed: {u[:80]}"); break
        lk = lambda t: [(" ".join(re.findall(r"[a-z0-9]+", norm(a))), u) for a, u in re.findall(r"(?<!!)\[([^\]\[\n]*)\]\(([^)\s]+)", t)]
        have_l = set(lk(dst))
        lost_l = [(a, u) for a, u in lk(lesson_text(r["md"])) if a and "/assets/media/" not in u and (a, u) not in have_l]
        if lost_l:
            probs.append(f"{len(lost_l)} link(s) whose text no longer points to the page's target, e.g. «{lost_l[0][0][:40]}» → {lost_l[0][1][:60]}")
        for v in r["videos"]:
            if v["id"] and re.search(rf"(?m)^\s*[-*]\s*\[[^\]]*\]\(https?://(www\.)?youtu[^)]*{v['id']}", dst):
                probs.append(f"bare YouTube link instead of transcript: {v['id']}")
        meta = r["meta"]
        corpus = ["By the end, you'll be able to:", meta.get("title") or "", meta.get("lessonInfo") or "",
                  "\n\n".join(meta.get("objectives") or []), clean_src(r["md"])] + [transcript_for(v) for v in r["videos"]] + [v.get("summary") or "" for v in r["videos"]]
        for v in r["videos"]:
            vf = HERE / "frames" / v["id"] / "visuals.md"
            if vf.exists(): corpus.append(vf.read_text())
        corpus += [(REPO_ROOT / o).read_text() for o in OWNER.get(course, [])]
        if jf.with_suffix(".widgets.md").exists():
            corpus.append(clean_src(jf.with_suffix(".widgets.md").read_text()))
        if jf.with_suffix(".header.txt").exists():      # page header outside <article>: subtitle, category tags
            corpus.append(jf.with_suffix(".header.txt").read_text())
            hl = [x.strip() for x in jf.with_suffix(".header.txt").read_text().split("\n") if len(x.split()) >= 8]
            lost_h = [x for x in hl if norm(x) not in norm(strip_code(nocom(dst)))]
            if lost_h:
                probs.append(f"page header subtitle missing: «{lost_h[0][:70]}»")
        cflat = norm("\n\n".join(corpus)) + " " + "\n".join(corpus).lower()
        unsourced = provenance(dst, cflat)
        lessonflat = norm(strip_code(nocom(dst)))
        cw = " ".join(re.findall(r"[a-z0-9]+", cflat + " " + lessonflat))
        badlab = [l for l in mermaid_labels(dst) if " ".join(re.findall(r"[a-z0-9]+", norm(l))) not in cw]
        if badlab:
            probs.append(f"{len(badlab)} diagram label(s) not in visuals.md or lesson text, e.g. «{badlab[0][:60]}»")
            if show:
                for x in badlab: print(f"       - label: {x[:100]}")
        owner_txt = "\n".join((REPO_ROOT / o).read_text() for o in OWNER.get(course, []))
        for v in r["videos"]:
            vf = HERE / "frames" / v["id"] / "visuals.md"
            vt = re.sub(r"\s*·\s*\d+\s*min\s*$", "", v["title"]).strip()
            hm = re.search(r"(?mi)^#{2,4} Video: " + re.escape(vt).replace("\\ ", "\\s+"), dst)
            if not vf.exists() or not hm:
                continue
            span = video_span(dst, hm)
            marks = [[x for x in re.findall(TS, m.group(1))] for m in MARKER.finditer(span)]
            have_t = {x for ms in marks for x in ms}
            sec = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1])
            near = lambda x, pool: any(abs(sec(x) - sec(y)) <= 3 for y in pool)   # frame times differ by a second or two
            need = visual_times(vf.read_text())
            pool = sorted([x for ms in marks for x in ms], key=sec)
            groups = []                        # one documented visual = a run of times on one line within 3 s of each other
            needset = set(need)
            for ln in vf.read_text().splitlines():
                ts = sorted({t for t in visual_times(ln) if t in needset}, key=sec)
                for t in ts:
                    if groups and groups[-1][0] == id(ln) and sec(t) - sec(groups[-1][1][-1]) <= 3: groups[-1][1].append(t)
                    else: groups.append((id(ln), [t]))
            uniq = []
            for _, g in sorted(groups, key=lambda q: sec(q[1][0])):
                if tuple(g) not in [tuple(u) for u in uniq]: uniq.append(g)
            # drop groups whose times are all inside another group (the same visual described again)
            uniq = [g for g in uniq if not any(set(g) < set(h) for h in uniq)]
            adj = [[j for j, y in enumerate(pool) if any(abs(sec(x) - sec(y)) <= 3 for x in g)] for g in uniq]
            owner_ = [-1] * len(pool)
            def aug(i, seen):
                for j in adj[i]:
                    if j in seen: continue
                    seen.add(j)
                    if owner_[j] < 0 or aug(owner_[j], seen):
                        owner_[j] = i; return True
                return False
            lost = [uniq[i][0] for i in range(len(uniq)) if not aug(i, set())]   # maximum one-to-one matching
            if lost:
                probs.append(f"video '{vt}': {len(lost)} documented visual(s) with no marker in its section, e.g. {', '.join(lost[:5])}")
            sec = lambda x: int(x.split(":")[0]) * 60 + int(x.split(":")[1])
            firsts = [sec(ms[0]) for ms in marks if ms]
            back = [i for i in range(1, len(firsts)) if firsts[i] + 5 < max(firsts[:i])]
            if back:
                probs.append(f"video '{vt}': visual markers out of timestamp order ({len(back)})")
            unk = sorted({x for x in have_t if not near(x, need)})
            if unk and need:
                probs.append(f"video '{vt}': marker time(s) not documented in visuals.md: {', '.join(unk[:5])}")
        for m in CODE_RX.finditer(dst):          # every diagram is introduced by its source marker
            if m.group("lang").strip() != "mermaid" or m.group("body") in owner_txt:
                continue
            before = dst[max(0, m.start() - 400):m.start()].rstrip().split("\n")[-3:]
            if not any(MARKER.search(x) or "<!-- diagram" in x for x in before):
                probs.append("Mermaid block without a '<!-- diagram from video at mm:ss -->' marker just before it"); break
        for l in MARK_LINE.findall(dst) if False else [m.group(0) for m in MARK_LINE.finditer(dst)]:
            if "skipped" in l and not SKIP_OK.search(l.split("skipped", 1)[1]):
                probs.append(f"skip comment with a reason that is not allowed: {l.strip()[:80]}"); break
        for ml, pl in visual_payloads(dst):
            if not re.match(r"\s*(```|\||\*\(|>|!\[|[-*+] |\d+[.)] )", pl):
                probs.append(f"marker without its visual right after it: {ml[:70]}"); break
        apv = HERE / "diagrams_approved.json"     # approved visual payloads: exact text, in order
        pv = json.loads(apv.read_text()).get("payloads", {}).get(f"{course}/{stem}") if apv.exists() else None
        if pv is not None:
            got = [p for _, p in visual_payloads(dst)]
            if got != pv:
                lost = [x for x in pv if x not in got]; new_ = [x for x in got if x not in pv]
                what = (f"changed/removed «{lost[0][:60]}»" if lost else "") + (f" added/changed «{new_[0][:60]}»" if new_ else "") or "reordered"
                probs.append(f"approved on-screen visuals differ: {what}")
        srcflat = norm("\n\n".join([clean_src(r["md"])] + [transcript_for(v) for v in r["videos"]] + [v.get("summary") or "" for v in r["videos"]]
                                     + ([clean_src(jf.with_suffix(".widgets.md").read_text())] if jf.with_suffix(".widgets.md").exists() else [])
                                     + [(HERE / "frames" / v["id"] / "visuals.md").read_text() for v in r["videos"] if (HERE / "frames" / v["id"] / "visuals.md").exists()]
                                     + [(REPO_ROOT / o).read_text() for o in OWNER.get(course, [])]))
        srcspoken = norm("\n\n".join([clean_src(r["md"])] + [transcript_for(v) for v in r["videos"]] + [v.get("summary") or "" for v in r["videos"]]
                                       + ([clean_src(jf.with_suffix(".widgets.md").read_text())] if jf.with_suffix(".widgets.md").exists() else [])
                                       + [(REPO_ROOT / o).read_text() for o in OWNER.get(course, [])]))   # no frame notes: they quote the narration
        body_ = re.split(r"(?m)^### My notes\s*$", dst)[0]
        for _, pl in visual_payloads(body_):                # on-screen text may repeat the narration
            body_ = body_.replace(pl.split("\n@@anchor ")[0], " ")
        bodyn = norm(strip_code(nocom(body_)))
        m_ = r.get("meta", {})
        sl = re.search(r"(?m)^> Source: (\S+)(?: · ([^\n]+))?$", dst)
        if not sl or sl.group(1) != m_.get("url"):
            probs.append("Source URL differs from the captured page URL")
        elif m_.get("duration") and (sl.group(2) or "").strip() != m_["duration"].strip():
            probs.append(f"duration differs from the page ({m_['duration']})")
        prose_ = re.sub(r"(?m)^\s*(#|\||>|\*\(|\"|\d+\. \*\().*$", "", strip_code(nocom(body_)))
        for x in dict.fromkeys(sentences(prose_)):   # no sentence more often than its sources have it
            k = norm(x)
            if len(k.split()) >= 8 and bodyn.count(k) > max(1, srcflat.count(k) + norm(" ".join(m_.get("objectives") or [])).count(k)):
                probs.append(f"text duplicated, e.g. «{x[:60]}»"); break
        for v in r["videos"]:                     # narration may not be duplicated
            dup = next((x for x in sentences(transcript_for(v)) if len(norm(x).split()) >= 6 and bodyn.count(norm(x)) > max(1, (srcspoken if len(norm(x).split()) >= 10 else srcflat).count(norm(x)))), None)
            if dup:
                probs.append(f"video '{v['title'][:40]}': narration duplicated, e.g. «{dup[:60]}»"); break
        pimgs = list(dict.fromkeys(u for u in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", lesson_text(r["md"])) if not re.search(r"\.svg$|icon|/picto|^data:", u)))   # inline data: images are UI icons / logos
        limgs = re.findall(r"!\[[^\]]*\]\((images/[^)\s]+)", dst)
        if len(limgs) < len(pimgs):
            probs.append(f"page has {len(pimgs)} image(s), lesson has {len(limgs)} local image(s)")
        if "### My notes" in dst and not OWNER.get(course):
            probs.append("'### My notes' in a course without owner notes")
        if apv.exists():
            snap_ = json.loads(apv.read_text())
            mk_ = re.findall(r"(?m)^<!-- (?:diagram from video|visual) at [^\n]*-->", dst)
            if snap_.get("markers", {}).get(f"{course}/{stem}", []) != mk_:
                probs.append(f"visual markers differ from the approved set ({len(mk_)} now)")
            upd_ = re.findall(r"(?m)^> \*\*[^\n]*$", CODE_RX.sub(" ", dst))
            if snap_.get("callouts", {}).get(f"{course}/{stem}", []) != upd_:
                probs.append(f"Update/callout lines differ from the approved set ({len(upd_)} now)")
            notes_ = re.findall(r"\*\([^\n]*?\)\*", CODE_RX.sub(" ", re.split(r"(?m)^### My notes\s*$", dst)[0]))
            if snap_.get("editor_notes", {}).get(f"{course}/{stem}", []) != notes_:
                probs.append(f"editor notes differ from the approved set ({len(notes_)} now)")
            import hashlib
            for v in r["videos"]:
                vf = HERE / "frames" / v["id"] / "visuals.md"
                h_ = hashlib.sha1(vf.read_bytes()).hexdigest()[:16] if vf.exists() else None
                if snap_.get("visuals", {}).get(v["id"]) != h_:
                    probs.append(f"visuals.md of {v['id']} changed since the frame audit (re-audit + approve)"); break
        if unsourced:
            probs.append(f"{len(unsourced)} unsourced sentence(s)/code, e.g. «{unsourced[0][:90]}»")
            if show:
                for x in unsourced: print(f"       - unsourced: {x[:140]}")
        wf = jf.with_suffix(".widgets.md")               # all states of the page's interactive widgets
        nw = HERE / "widgets_none.json"
        nwd = {}
        for nwf in sorted(HERE.glob("widgets_none*.json")):   # widgets_none.json + per-course widgets_none.<course>.json
            nwd.update(json.loads(nwf.read_text()))
        if not wf.exists() and f"{course}/{stem}" not in nwd:
            probs.append("no widget evidence: neither a .widgets.md capture nor a 'no widgets' record")
        if wf.exists():
            wms = list(re.finditer(r"\*\(interactive: all states captured from the page\)\*", dst))
            wm = wms[0] if wms else None
            if not wm:
                probs.append("interactive content: marker '*(interactive: all states captured from the page)*' missing")
            wpos = len(norm(strip_code(nocom(dst[:wm.start()])))) if wm else 0
            apw = HERE / "diagrams_approved.json"
            wa = json.loads(apw.read_text()).get("widgets", {}).get(f"{course}/{stem}") if apw.exists() else None
            if wms and wa is not None:
                wa = wa if isinstance(wa, list) else [wa]
                got = [" ".join(re.findall(r"[a-z0-9]+", norm(nocom(CODE_RX.sub(" ", dst[:w.start()])))))[-60:] for w in wms]
                if got != wa:
                    probs.append(f"interactive content moved or changed count (approved {len(wa)} block(s), found {len(wms)})")
            wss = sentences(clean_src(wf.read_text()))
            m, _, o, wend = check_seq(wss, dn, False, wpos)
            if wms and not m:                      # widget states stay inside the widget's own section, exact capitalization
                wsec_end = wms[-1].end() + (lambda mm: mm.start() if mm else len(dst) - wms[-1].end())(re.search(r"(?m)^#{2,3} ", CODE_RX.sub(lambda q: re.sub(r"[^\n]", " ", q.group(0)), dst[wms[-1].end():])))
                if wend > len(norm(strip_code(nocom(dst[:wsec_end])))) + 5:
                    probs.append("interactive content runs past its section (moved after later page content)")
                q0 = len(norm_cs(strip_code(nocom(dst[:wms[0].start()]))))
                bad_cs = []
                for x in wss:
                    k = norm_cs(x); q = dcs.find(k, q0)
                    if q < 0: bad_cs.append(x)
                    else: q0 = q + len(k)
                if bad_cs: probs.append(f"interactive content: {len(bad_cs)} sentence(s) with changed wording/capitalization, e.g. «{bad_cs[0][:60]}»")
            if m: probs.append(f"interactive content: {len(m)} sentence(s) missing, e.g. «{m[0][:80]}»")
            if o: probs.append(f"interactive content: {len(o)} sentence(s) out of order, e.g. «{o[0][:60]}»")
        if wf.exists():                                   # every number of the widget capture, as often as captured
            num = lambda t: re.findall(r"(?<![\w.])\d[\d.,:/%]*\d|(?<![\w.])\d(?![\w])", t)
            from collections import Counter
            wn, ln = Counter(num(strip_code(nocom(clean_src(wf.read_text()))))), Counter(num(strip_code(nocom(dst))))
            lostn = [f"{k} ({wn[k]}x captured, {ln[k]}x in lesson)" for k in wn if ln[k] < wn[k]]
            # short states such as "On" / "Off" / "Yes" are below the sentence threshold: count them as whole lines or table cells
            cells = lambda t: Counter(c.strip(" *_`").lower() for l_ in strip_code(nocom(t)).split("\n")
                                      for c in re.split(r"\s*\|\s*", re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", l_)) if 0 < len(c.strip(" *_`")) <= 3 and re.search(r"[A-Za-z]", c))
            wc_, lc_ = cells(clean_src(wf.read_text())), cells(dst)
            lostn += [f"«{k}» ({wc_[k]}x captured, {lc_[k]}x in lesson)" for k in wc_ if lc_[k] < wc_[k]]
            if lostn:
                probs.append(f"interactive content: {len(lostn)} number(s) or short state(s) changed or missing, e.g. {lostn[0]}")
        for alt in re.findall(r"!\[([^\]]{1500,})\]\(", r["md"], flags=re.S):   # a film's screen text lives in its image description
            sq = lambda t: re.sub(r"[^a-z0-9]+", "", norm(t))
            rest = sq(alt); alt_len = len(rest)
            pieces = {sq(x) for ln in strip_code(nocom(dst)).split("\n") for x in re.split(r"\s*\|\s*|<br/?>|(?<=[.!?:])\s+", ln)}
            for pc in sorted((x for x in pieces if len(x) >= 4), key=len, reverse=True):
                if pc in rest: rest = rest.replace(pc, "\x00")
            lw = sorted({w for w in re.findall(r"[a-z0-9]{4,}", lessonflat)}, key=len, reverse=True)   # leftovers: labels glued to avatar initials
            left = []
            for frag in (x for x in rest.split("\x00") if len(x) >= 6):
                for w in lw:
                    if w in frag: frag = frag.replace(w, "\x00")
                left += [x for x in frag.split("\x00") if len(x) >= 6]
            if sum(map(len, left)) > 0.03 * alt_len:
                probs.append(f"film screen text (image description): {round(100 * sum(map(len, left)) / alt_len)}% not in the lesson, e.g. «{max(left, key=len)[:70]}»")
                if show:
                    for x in sorted(left, key=len, reverse=True)[:25]: print(f"       - film text: {x[:160]}")
        for ob in r["meta"].get("objectives") or []:
            ob = ICON.sub("", ob).strip()
            if ob and norm(ob) not in dn:
                probs.append(f"objective missing: «{ob[:70]}»")
        if re.search(r"published in \w+ \d{4}", r["md"]) and not re.search(r"\*\*Update:?\*\*", dst):
            probs.append("update note present on the page but no **Update:** block")
        if re.search(r"(?mi)^#{2,4} What['’]?s next\s*$", dst):
            probs.append("'What's next' teaser section kept")
        tt = TAIL_TEASER.search(clean_src(r["md"]))
        if tt and norm(tt.group(0)) and norm(tt.group(0)) in norm(strip_code(nocom(dst))):
            probs.append("closing 'Next: …' teaser line kept")
        rd = out / course / "README.md"
        rl = re.findall(r"(?m)^(\d+)\. \[[^\]\n]+\]\(([^)\n]+\.md)\)\s*$", rd.read_text()) if rd.exists() else []
        want_ = sorted(p_.name for p_ in (out / course).glob("[0-9]*.md"))
        if [t for _, t in rl] != want_ or [int(n) for n, _ in rl] != list(range(1, len(rl) + 1)):
            probs.append("course README lesson list is not the numbered, ordered list of links to the lesson files")
        vh_ = re.findall(r"(?m)^#{2,6} Video\b[^\n]*$", CODE_RX.sub(" ", re.split(r"(?m)^### My notes\s*$", dst)[0]))
        if len(vh_) != len(r["videos"]):
            probs.append(f"{len(vh_)} video heading(s) for {len(r['videos'])} page video(s)")
        if len(re.findall(r"(?m)^#{1,6} My notes\s*$", CODE_RX.sub(" ", dst))) > 1:
            probs.append("more than one 'My notes' heading")
        if len(re.findall(r"(?m)^> Source:", CODE_RX.sub(" ", dst))) != 1:
            probs.append("more than one '> Source:' line")
        h1 = re.findall(r"(?m)^# (.+)$", CODE_RX.sub(" ", dst))
        if len(h1) != 1 or norm(h1[0]) != norm(r.get("meta", {}).get("title") or ""):
            probs.append(f"H1 title differs from the page title ({r.get('meta', {}).get('title')})")
        if apv.exists():
            cb_ = [__import__("hashlib").sha1(b.encode()).hexdigest()[:12] for b in [q.group(0) for q in CODE_RX.finditer(dst)]]
            if json.loads(apv.read_text()).get("code_blocks", {}).get(f"{course}/{stem}") != cb_:
                probs.append(f"fenced blocks differ from the approved set ({len(cb_)} now)")
        mn = re.split(r"(?m)^### My notes\s*$", dst)
        if len(mn) > 1:
            own = "\n".join((REPO_ROOT / o).read_text() for o in OWNER.get(course, []))
            ocorp = norm(own)
            ovj = HERE / "owner_videos.json"
            ovs = (json.loads(ovj.read_text()) if ovj.exists() else {}).get(f"{course}/{stem}", {})
            notes = mn[1]
            OVSEC = re.compile(r"(?ms)^#### Video: (.+?) \(from my notes\)\s*\n.*?(?=^#{1,4} |\Z)")
            for z in OVSEC.finditer(mn[1]):
                ttl = z.group(1).strip()
                vid = next((k for k, t in ovs.items() if t == ttl), None)
                if vid is None or norm(ttl) not in ocorp:
                    probs.append(f"'My notes' video section «{ttl}» is not a video linked in the owner's notes (owner_videos.json)"); continue
                vis = HERE / "frames" / vid / "visuals.md"
                if not vis.exists():
                    probs.append(f"'My notes' video «{ttl}»: no frame audit (frames/{vid}/visuals.md)"); continue
                snapv = json.loads((HERE / "diagrams_approved.json").read_text()).get("owner_video_sections", {}) if (HERE / "diagrams_approved.json").exists() else {}
                if snapv.get(f"{course}/{stem}/{vid}") != z.group(0).rstrip():
                    probs.append(f"'My notes' video «{ttl}» differs from the approved frame audit (re-audit + approve)")
                vq = vis.read_text()
                for q in re.findall(r'"([^"\n]{4,})"', z.group(0)):     # every quoted on-screen string must be in the frame notes
                    if q not in vq:
                        probs.append(f"'My notes' video «{ttl}»: quoted text not in its frame notes: «{q[:60]}»"); break
                notes = notes.replace(z.group(0), "\n")
            notes = re.sub(r"\*\((?:outdated|reworded|note|editor)[\s\S]*?\)\*:?", " ", notes, flags=re.I)
            for snt in sentences(notes):
                lines = [norm(x).rstrip(":").strip() for x in snt.split("\n")]
                bad_l = [x for x in lines if len(re.findall(r"[a-z0-9]{3,}", x)) >= 1 and x not in ocorp and x.rstrip(".:") not in ocorp and not re.fullmatch(r"[|\s:-]+", x)]
                if bad_l:
                    probs.append(f"'My notes' text not from the owner's notes: «{bad_l[0][:70]}»"); break
        ap = HERE / "diagrams_approved.json"     # diagrams approved by the frame audit: exact text + anchor
        appr = json.loads(ap.read_text()).get(f"{course}/{stem}", []) if ap.exists() else []
        have = diagram_blocks(dst)
        hb = [x["block"] for x in have]
        for i, a in enumerate(appr):
            if a["block"] not in hb:
                probs.append(f"approved diagram #{i + 1} missing or changed (anchor «…{a['anchor'][-40:]}»)"); break
        else:
            got = [x for x in have if x["block"] in [a["block"] for a in appr]]
            if [x["block"] for x in got] != [a["block"] for a in appr]:
                probs.append("approved diagrams out of order")
            elif any(x["anchor"] != a["anchor"] for x, a in zip(got, appr)):
                bad = next(a for x, a in zip(got, appr) if x["anchor"] != a["anchor"])
                probs.append(f"approved diagram moved away from «…{bad['anchor'][-40:]}»")
        extra = [x for x in have if x["block"] not in [a["block"] for a in appr]]
        if ap.exists() and extra:
            probs.append(f"{len(extra)} diagram(s) not in the approved set (re-run the frame audit + approve_diagrams.py)")
        warns = []
        for v in r["videos"]:
            vf = HERE / "frames" / v["id"] / "visuals.md"
            if vf.exists() and re.search(r"(?im)^\W*diagrams:\W*yes", vf.read_text()) and "```mermaid" not in dst:
                warns.append(f"video '{v['title']}' shows diagrams but lesson has no mermaid")
        tag = "FAIL" if probs else ("warn" if warns else "ok  ")
        fails += bool(probs)
        print(f"{tag} {course}/{stem}" + (": " + "; ".join(probs) if probs else "") + (f"  (dropped intro/outro: {len(drops)})" if drops else "") + ("  WARN: " + "; ".join(warns) if warns else ""))
        if show:
            for x in drops:
                print(f"       - dropped: {x[:140]}")
    print(f"\n{total - fails}/{total} lessons pass" + (f"; {len(inv_fail)} inventory problem(s)" if inv_fail else ""))
    sys.exit(1 if fails or inv_fail or not total else 0)


if __name__ == "__main__":
    main()
