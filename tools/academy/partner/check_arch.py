#!/usr/bin/env python3
"""Strict checker for the Architect - Professional modules.

    python3 check_arch.py <slug> <folder>        exit 0 = clean, exit 1 = at least one failure (each names file + item)

<slug>   name of the saved module page  A/partner/<slug>.html
<folder> folder with the Markdown files (absolute path, or a folder name under REPO/Claude_Academy)

What fails the check (letters as in the task list):
 a  a text block of a source section missing from, or out of order in, that section's file. Comparison is
    case-sensitive and keeps punctuation, digits, currency and operators (only whitespace is collapsed and Markdown
    marks are removed).
 b  the same for short fragments: every text node of the section (options, labels, cells of 1-3 words).
 c  tables: row count, column count and the text of every cell in its row/column position; every Markdown table is a
    well-formed GFM table (header, one separator row, same number of cells in every row). Drop-zone grids that are
    not HTML tables (row heads x column heads) must be written out as a table with every zone in position, in the
    place the grid has on the page.
 d  exercises: options (DOM), answer keys and feedback (inline script) for every exercise, attached to the right item
    (see arch_exercises.py: one spec per exercise, built from the DOM and the script).
 e  calculators: controls table, formula block (verbatim script lines), results table, and the formula written in the
    checker reproducing the module's own script function (run with node) on random configurations.
 f  one Mermaid block per source diagram, in the place the diagram has on the page (between the source text before
    and after it). The block is parsed (Mermaid `%%` comments and HTML comments are not part of the diagram) and
    compared with a model built from the markup: flowcharts - direction keyword, node labels in order, the complete
    multiset of directed edges by endpoints, groups with their members, and no visible link where the markup has
    none (layout links `~~~` stay invisible); quadrant charts - both axes with their low and high end, every
    quadrant label in its position, every plotted item on its side of both axes.
 g  code: every source <code>/pre element byte-identical in the file, and no other code spans.
 h  README: one numbered link per menu section, in menu order, target exists, target H1 = section label; README H1 =
    the module's own title; exactly one Source line, holding only the page URL.
 d' display audit: every string literal of the page script that an exercise can show (validation prompts, skip
    messages, tiered feedback, rationales) is written out verbatim in the file of its screen; strings proven
    unreachable or belonging to page chrome / the module quiz are listed with the reason (run with -v). The number
    of checkpoints found in the source (markup and script) must equal the number of exercises verified. An editor
    note that reads like an answer key must be the one verified for that line. Every Markdown table must be claimed
    by a check. Hover definitions are counted per screen.
 s  structure: no HTML comment (their content is not counted as written), no raw HTML, no line or table that renders
    as an indented code block; README overview = the lines of the opening card, fenced blocks are checked too.
 i  reverse: every line / fragment of the Markdown outside *( ... )* editor notes exists in the source (section DOM
    text, attributes, inline script). Editor notes that carry answer keys are verified by (d). A paragraph may not
    appear more often than in the source; every link text points to the target it has in the source. Inside a
    calculator write-up every block is an expected part or an editor note.
"""
import sys, re, os, json, subprocess, random, hashlib

A = 'tools/academy'
REPO = '.'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html.parser import HTMLParser

SLUGS = {
    'claude-platform-solution-design': 'architect-professional-01-claude-platform-solution-design',
    'enterprise-integration-production': 'architect-professional-02-enterprise-integration-production',
    'responsible-ai-safety-risk-for-architects': 'architect-professional-03-responsible-ai-safety-risk-for-architects',
    'stakeholder-engagement-lifecycle-gtm': 'architect-professional-04-stakeholder-engagement-lifecycle-gtm',
    'developer-productivity-enablement': 'architect-professional-05-developer-productivity-enablement',
}
MC_LINE = '*(Module complete screen: not included.)*'
QUIZ_LINE = '*(Module quiz: not included.)*'
DIAGRAM_MARK = '<!-- diagram from the module -->'
CALC_OPEN = '<!-- calculator write-up: controls, script logic and results (from the module script) -->'
CALC_CLOSE = '<!-- end of calculator write-up -->'

# ------------------------------------------------------------------ DOM
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'line', 'rect', 'circle', 'path', 'polygon', 'polyline', 'ellipse',
        'use', 'stop', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'param', 'track'}
INLINE = {'strong', 'b', 'em', 'i', 'u', 'a', 'code', 'span', 'sup', 'sub', 'label', 'tspan'}


class N:
    def __init__(s, tag, attrs=None, parent=None):
        s.tag, s.a, s.c, s.p = tag, dict(attrs or {}), [], parent

    def cls(s):
        return (s.a.get('class') or '').split()

    def has(s, c):
        return c in s.cls()

    def kids(s):
        return [k for k in s.c if isinstance(k, N)]

    def walk(s):
        for k in s.c:
            if isinstance(k, N):
                yield k
                yield from k.walk()

    def all(s, pred):
        return [n for n in s.walk() if pred(n)]

    def by_class(s, c):
        return s.all(lambda n: n.has(c))

    def by_tag(s, t):
        return s.all(lambda n: n.tag == t)

    def by_id(s, i):
        r = s.all(lambda n: n.a.get('id') == i)
        return r[0] if r else None

    def text(s):
        out = []
        for k in s.c:
            if isinstance(k, str):
                out.append(k)
            elif k.tag == 'br':
                out.append(' ')
            elif k.tag in ('script', 'style'):
                pass
            else:
                out.append(k.text())
        return ''.join(out)

    def T(s):
        return ws(s.text())

    def up(s, pred):
        n = s.p
        while n is not None:
            if pred(n):
                return n
            n = n.p
        return None


class _P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.root = N('root')
        s.cur = s.root

    def handle_starttag(s, t, a):
        n = N(t, a, s.cur)
        s.cur.c.append(n)
        if t not in VOID:
            s.cur = n

    def handle_startendtag(s, t, a):
        s.cur.c.append(N(t, a, s.cur))

    def handle_endtag(s, t):
        n = s.cur
        while n is not None and n.tag != t:
            n = n.p
        if n is not None and n.p is not None:
            s.cur = n.p

    def handle_data(s, d):
        s.cur.c.append(d)


def parse(h):
    p = _P()
    p.feed(h)
    p.close()
    return p.root


def ws(t):
    return re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()


def find_wb(hay, needle, start=0):
    """index of needle in hay at/after start, as a whole token (no letter/digit glued to an alphanumeric edge)"""
    if not needle:
        return -1
    i = start
    while True:
        i = hay.find(needle, i)
        if i < 0:
            return -1
        j = i + len(needle)
        ok = True
        if needle[0].isalnum() and i > 0 and hay[i - 1].isalnum():
            ok = False
        if needle[-1].isalnum() and j < len(hay) and hay[j].isalnum():
            ok = False
        if ok:
            return i
        i += 1


def node(code):
    r = subprocess.run(['node', '-e', code], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('node failed: ' + r.stderr[-800:])
    return r.stdout


def js_const(js, name):
    """source text of `const NAME = ...;` (object/array/Set literal) from the script"""
    m = re.search(r'\bconst %s\s*=\s*' % re.escape(name), js)
    if not m:
        raise KeyError(name)
    i = m.end()
    depth, q, j = 0, None, i
    while j < len(js):
        ch = js[j]
        if q:
            if ch == '\\':
                j += 1
            elif ch == q:
                q = None
        elif ch in '\'"`':
            q = ch
        elif js.startswith('//', j):
            j = js.find('\n', j)
            continue
        elif js.startswith('/*', j):
            j = js.find('*/', j) + 1
        elif ch in '([{':
            depth += 1
        elif ch in ')]}':
            depth -= 1
        elif ch == ';' and depth == 0:
            break
        j += 1
    return js[i:j]


def js_eval(js, names):
    """evaluate const literals with node -> dict"""
    src = ''.join('const %s = %s;\n' % (n, js_const(js, n)) for n in names)
    out = node(src + 'const __o={};%s process.stdout.write(JSON.stringify(__o,(k,v)=>v instanceof Set?[...v]:v));'
               % ''.join('__o[%s]=%s;' % (json.dumps(n), n) for n in names))
    return json.loads(out)


def js_function(js, name):
    """source text of `function name(...){...}`"""
    m = re.search(r'\bfunction %s\s*\(' % re.escape(name), js)
    if not m:
        raise KeyError(name)
    i = js.index('{', m.end())
    depth, q, j = 0, None, i
    while j < len(js):
        ch = js[j]
        if q:
            if ch == '\\':
                j += 1
            elif ch == q:
                q = None
        elif ch in '\'"`':
            q = ch
        elif js.startswith('//', j):
            j = js.find('\n', j)
            continue
        elif js.startswith('/*', j):
            j = js.find('*/', j) + 1
        elif ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return js[m.start():j + 1]
        j += 1
    raise ValueError(name)


def js_calls(src, fname='fb'):
    """all calls fname(...) in a piece of script: list of argument lists (string literals decoded, other
    expressions kept as source text prefixed with '\\x00')"""
    out = []
    for m in re.finditer(r'(?<![\w.])%s\(' % re.escape(fname), src):
        i = m.end()
        args, cur, depth, lit = [], '', 0, None
        j = i
        only_lit = True
        while j < len(src):
            ch = src[j]
            if ch in '\'"`' and depth == 0 and not cur.strip():
                q, k, buf = ch, j + 1, ''
                while src[k] != q:
                    if src[k] == '\\':
                        nx = src[k + 1]
                        buf += {'n': '\n', 't': '\t'}.get(nx, nx)
                        k += 2
                    else:
                        buf += src[k]
                        k += 1
                lit = buf
                j = k + 1
                continue
            if ch in '\'"`':
                q, k = ch, j + 1
                while src[k] != q:
                    k += 2 if src[k] == '\\' else 1
                cur += src[j:k + 1]
                j = k + 1
                continue
            if ch in '([{':
                depth += 1
            elif ch in ')]}':
                if depth == 0:
                    break
                depth -= 1
            if ch == ',' and depth == 0:
                args.append(lit if (lit is not None and not cur.strip()) else '\x00' + ((json.dumps(lit) if lit is not None else '') + cur).strip())
                cur, lit = '', None
            else:
                cur += ch
            j += 1
        args.append(lit if (lit is not None and not cur.strip()) else '\x00' + ((json.dumps(lit) if lit is not None else '') + cur).strip())
        out.append(args)
    return out


def html_text(s):
    """feedback HTML string -> plain text (tags dropped, <br>/<p> become spaces)"""
    s = re.sub(r'<button.*?</button>', ' ', s, flags=re.S)
    s = re.sub(r'<(br|/p|/div|p|div)[^>]*>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return ws(s)


# ------------------------------------------------------------------ source model
BLOCKCLS = {'lo-num', 'mc-opt-letter', 'mc-opt-label', 'diagram-node-num', 'snum', 'sdesc', 'sig-label', 'pt-chip',
            'quiz-q-num', 'rn', 'recap-num', 'recap-label', 'dc-num', 's25-exemplar'}
CHROME_BTN = {'submit-btn', 'skip-btn', 'check-btn', 'btn', 'nav-btn', 'toc-btn'}


class Source:
    cache = {}

    @classmethod
    def get(cls, slug):
        if slug not in cls.cache:
            cls.cache[slug] = cls(slug)
        return cls.cache[slug]

    def __init__(s, slug):
        s.slug = slug
        s.html = open('%s/partner/%s.html' % (A, slug), encoding='utf8').read()
        s.meta = json.load(open('%s/partner/%s.meta.json' % (A, slug)))
        s.dom = parse(s.html)
        s.main = s.dom.by_tag('main')[0]
        s.js = '\n'.join(x.text_raw() if False else ''.join(k for k in x.c if isinstance(k, str))
                         for x in s.dom.by_tag('script') if not x.a.get('src'))
        s.screen = {x.a['id']: x for x in s.main.by_tag('section') if x.has('screen')}
        d = js_eval(s.js, ['SECTIONS', 'SCREENS'])
        s.SECTIONS, s.SCREENS = d['SECTIONS'], d['SCREENS']
        s.title = {x['id']: x['title'] for x in s.SCREENS}
        s.quiz = [x['id'] for x in s.SCREENS if x['title'].lower().startswith('module quiz')]
        s.sections = []          # (label, [screen ids])
        for i, sec in enumerate(s.SECTIONS):
            ids = sec['screens'] if 'screens' in sec else [x['id'] for x in s.SCREENS if x['section'] == i]
            s.sections.append([sec['label'], [x for x in ids if x != 'CERT']])
        for sec in s.sections:
            if sec[0] == 'Module Complete':
                sec[1] = ['CERT']
        splash = s.dom.by_class('splash-card')[0]
        s.module_title = splash.by_class('splash-title')[0].T()
        s.cfg = MODCFG[slug]
        # corpora for the reverse check
        TAG = r'</?(?:strong|b|em|i|br|p|div|span|button|ul|ol|li|a|code)\b[^<>\n]*>'
        s.js_text = ws(re.sub(TAG, ' ', s.js.replace("\\'", "'").replace('\\"', '"').replace('\\n', ' ')))
        s.js_text2 = ws(re.sub(TAG, '', s.js.replace("\\'", "'").replace('\\"', '"').replace('\\n', ' ')))
        s.tmpl = []
        for sent in re.split(r'(?<=[.!?])\s+|[`\'"]', s.js_text):
            if '${' in sent and len(sent) < 600 and len(re.findall(r'[A-Za-z]', re.sub(r'\$\{.*?\}', '', sent))) >= 6:
                rx = re.escape(ws(sent))
                rx = re.sub(r'\\\$\\\{.*?\\\}', '.{1,300}?', rx)
                try:
                    s.tmpl.append(re.compile(rx))
                except re.error:
                    pass
        s.em_paren = {ws(e.text()) for e in s.main.all(lambda n: n.tag in ('em', 'i')) if ws(e.text()).startswith('(')}
        s.all_text = ' \n '.join(b for b, _ in s.blocks(s.dom, everything=True))
        s._sec, s._secsid = {}, {}

    # ---- which nodes are not lesson content
    def skipped(s, n):
        if n.tag in ('script', 'style', 'textarea', 'input'):
            return True
        if n.tag == 'button' and (set(n.cls()) & CHROME_BTN or not n.cls()):
            return True
        if n.tag == 'option' and n.a.get('value') == '':
            return True
        if n.has('flip-hint') or n.has('diagram-arrow') or n.has('box') or n.has('tab-strip'):
            return True
        return s.cfg['skip'](n)

    def blocks(s, root, everything=False, flags=False):
        """[(block text, [text-node runs])] in document order; a block ends at every non-inline element boundary.
        Tab labels are emitted in front of their panels. With flags=True a third item tells whether the block sits
        inside a diagram / drop-zone grid (its position in the text flow is not meaningful): the outermost such
        element, else None."""
        out, buf, runs = [], [], []
        fl = []

        def flush():
            t = ws(''.join(buf))
            if t and (everything or re.search(r'\w', t)):       # separators and glyphs (·, ↓, ✓) are not text
                rr = [r for r in (ws(x) for x in runs) if r]
                out.append((t, rr, fl[0] if fl else None) if flags else (t, rr))
            buf.clear()
            runs.clear()

        def walk(n):
            for k in n.c:
                if isinstance(k, str):
                    buf.append(k)
                    runs.append(k)
                    continue
                if not everything and s.skipped(k):
                    if k.tag not in INLINE:
                        flush()
                    continue
                if everything and k.tag in ('script', 'style'):
                    continue
                if k.tag == 'br':
                    buf.append(' ')
                    continue
                if k.has('tab-panel') and not everything:
                    tabs = k.up(lambda x: x.has('tabs'))
                    for b in (tabs.by_class('tab-btn') if tabs else []):
                        if b.a.get('data-tab') == k.a.get('data-tab'):
                            flush()
                            buf.append(b.text())
                            runs.append(b.text())
                            flush()
                isfl = s.cfg['diagram'](k) or s.cfg.get('float', _none)(k)
                if isfl:
                    fl.append(k)
                lone = not any(isinstance(x, str) and x.strip() for x in n.c) and len(n.kids()) > 1
                if k.tag in INLINE and not (set(k.cls()) & BLOCKCLS) and not lone:
                    walk(k)
                else:
                    flush()
                    walk(k)
                    flush()
                if isfl:
                    fl.pop()
        walk(root)
        flush()
        return out

    def section_blocks(s, idx):
        """forward fragments of menu section idx (screens in order, tab labels moved in front of their panels)"""
        if idx in s._sec:
            return s._sec[idx]
        label, ids = s.sections[idx]
        out, sids = [], []
        for sid in ids:
            if sid == 'CERT' or sid in s.quiz:
                continue
            b = s.blocks(s.screen[sid], flags=True)
            out += b
            sids += [sid] * len(b)
        s._sec[idx] = out
        s._secsid[idx] = sids
        return out

    def section_corpus(s, idx):
        label, ids = s.sections[idx]
        parts = [label]
        for sid in ids:
            if sid == 'CERT':
                continue
            sec = s.screen[sid]
            parts.append(s.title[sid])
            parts += [b for b, _ in s.blocks(sec, everything=True)]
            for n in sec.walk():
                for k in ('placeholder', 'data-tip', 'value', 'aria-label', 'title'):
                    if n.a.get(k):
                        parts += [ws(x) for x in n.a[k].split('\n')]
                if n.tag == 'button' and 'innerHTML=' in n.a.get('onclick', ''):
                    parts.append(html_text(n.a['onclick']))
        return ' \n '.join(parts)


# ------------------------------------------------------------------ Markdown model
NOTE_RX = re.compile(r'\*\((.*?)\)\*(?!\*)')
FENCE_RX = re.compile(r'^(\s*(?:>\s*)*)```(\w*)\s*$')


def fence_spans(text):
    """character spans of fenced code blocks (fence lines included)"""
    spans, pos, start = [], 0, None
    for ln in text.split('\n'):
        if FENCE_RX.match(ln):
            if start is None:
                start = pos
            else:
                spans.append((start, pos + len(ln)))
                start = None
        pos += len(ln) + 1
    if start is not None:
        spans.append((start, len(text)))
    return spans


def strip_comments(text):
    """(text without HTML comments, [(line, comment)]): a comment hides what it wraps from the reader, so nothing
    inside one counts as written. The three marker comments of the converter stay (each on a line of its own).
    Line numbers are kept."""
    fences = fence_spans(text)
    hidden, out, last = [], [], 0
    for m in re.finditer(r'<!--(?:.*?-->|.*\Z)', text, flags=re.S):
        if any(a <= m.start() < b for a, b in fences):
            continue
        ls, le = text.rfind('\n', 0, m.start()) + 1, text.find('\n', m.end())
        le = len(text) if le < 0 else le
        if m.group(0) in (DIAGRAM_MARK, CALC_OPEN, CALC_CLOSE) and ls == m.start() and le == m.end():
            continue
        hidden.append((text.count('\n', 0, m.start()) + 1, m.group(0)))
        out.append(text[last:m.start()] + '\n' * m.group(0).count('\n'))
        last = m.end()
    out.append(text[last:])
    return ''.join(out), hidden


def md_plain(t):
    """Markdown inline text -> plain text (marks removed; case, punctuation and symbols kept)"""
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'\1', t)
    t = t.replace('<br/>', ' ')
    t = t.replace('\\*', '\x01').replace('\\|', '|')
    t = t.replace('**', '').replace('*', '').replace('`', '')
    t = t.replace('\x01', '*')
    return ws(t)


class Unit:
    def __init__(s, kind, raw, line, cells=None, lang=None):
        s.kind, s.raw, s.line, s.cells, s.lang = kind, raw, line, cells, lang


def split_row(line):
    cells = re.split(r'(?<!\\)\|', line.strip())
    return [c.strip() for c in cells[1:-1]]


class MD:
    def __init__(s, path, src=None, text=None):
        s.path, s.name = path, os.path.basename(path)
        s.raw_text = text if text is not None else open(path, encoding='utf8').read()
        s.text, s.hidden = strip_comments(s.raw_text)
        s.em_paren = src.em_paren if src else set()
        s.lines = s.text.split('\n')
        s.units = []          # every line as a unit: h, p, li, q, tr, sep, note, code, comment, blank
        s.tables = []         # list of (first line, [rows of raw cells])
        s.fences = []         # (lang, content, line, preceding non-blank line)
        i, prev = 0, ''
        while i < len(s.lines):
            ln = s.lines[i]
            m = FENCE_RX.match(ln)
            if m:
                pre, lang, j, body = m.group(1), m.group(2), i + 1, []
                while j < len(s.lines) and not FENCE_RX.match(s.lines[j]):
                    body.append(s.lines[j][len(pre):] if s.lines[j].startswith(pre) else s.lines[j])
                    j += 1
                s.fences.append((lang, '\n'.join(body), i + 1, prev))
                s.units.append(Unit('code', '\n'.join(body), i + 1, lang=lang))
                i = j + 1
                prev = '```'
                continue
            st = ln.strip()
            if not st:
                s.units.append(Unit('blank', '', i + 1))
            elif st.startswith('<!--'):
                s.units.append(Unit('comment', st, i + 1))
            elif st.startswith('|'):
                cells = split_row(st)
                if all(re.fullmatch(r':?-{3,}:?', c) for c in cells):
                    s.units.append(Unit('sep', st, i + 1))
                else:
                    if s.units and s.units[-1].kind in ('tr', 'sep'):
                        s.tables[-1][1].append(cells)
                    else:
                        s.tables.append((i + 1, [cells]))
                    s.units.append(Unit('tr', st, i + 1, cells=cells))
            else:
                body = re.sub(r'^(\s*>\s?)+', '', ln)
                quoted = body != ln
                ind = len(body) - len(body.lstrip())
                b = body.strip()
                kind = 'q' if quoted else 'p'
                if re.match(r'#{1,6} ', b):
                    kind, b = 'h', b
                elif re.match(r'(-|\d+\.) ', b):
                    kind = 'li'
                u = Unit(kind, b, i + 1)
                u.indent, u.quoted = ind, quoted
                if not b:
                    u.kind = 'blank' if not quoted else 'qblank'
                s.units.append(u)
            if st:
                prev = st
            i += 1

    def is_note(s, inner):
        return ('(' + inner + ')') not in s.em_paren

    def strip_notes(s, t, repl=' \x02 '):
        return NOTE_RX.sub(lambda m: repl if s.is_note(m.group(1)) else m.group(0), t)

    def notes(s, t):
        return [m.group(1) for m in NOTE_RX.finditer(t) if s.is_note(m.group(1))]

    def body(s, u):
        """unit text without list/heading marker"""
        b = u.raw
        if u.kind == 'h':
            return re.sub(r'^#{1,6} ', '', b)
        if u.kind == 'li':
            return re.sub(r'^- ', '', b)
        return b

    def stream(s, calc=False, offsets=None):
        """plain text of the file in order, editor notes and calculator write-ups removed, Mermaid labels kept.
        With offsets={} the dict is filled with {line number: offset of that line's text in the stream}."""
        out, skip = [], False
        lines = []
        for u in s.units:
            if u.line <= 3 and (u.raw.startswith('# ') or u.raw.startswith('Source: ')):
                continue
            if u.kind == 'comment':
                if u.raw == CALC_OPEN:
                    skip = True
                elif u.raw == CALC_CLOSE:
                    skip = False
                continue
            if skip and not calc:
                continue
            if u.kind in ('blank', 'qblank', 'sep'):
                continue
            if u.kind == 'code':
                if u.lang == 'mermaid':
                    out.append(' | '.join(mermaid_labels(u.raw)))
                    lines.append(u.line)
                elif u.lang in ('text', ''):
                    out.append(ws(u.raw))
                    lines.append(u.line)
                continue
            lines.append(u.line)
            if u.kind == 'tr':
                out.append(' | '.join(md_plain(s.strip_notes(c, ' ')) for c in u.cells))
                continue
            out.append(md_plain(s.strip_notes(s.body(u), ' ')))
        text, pos = [], 0
        for piece, line in zip(out, lines):
            piece = ws(piece)
            if offsets is not None:
                offsets[line] = pos
            if piece:
                text.append(piece)
                pos += len(piece) + 1
        return ' '.join(text)

    def region(s, start_heading, level='## '):
        """units from the heading `## start_heading` up to the next heading of the same level"""
        a = None
        for k, u in enumerate(s.units):
            if u.kind == 'h' and u.raw.startswith(level):
                if a is not None:
                    return s.units[a:k]
                if md_plain(u.raw[len(level):]) == start_heading:
                    a = k
        return s.units[a:] if a is not None else None


def mermaid_labels(body):
    labs = []
    for ln in body.split('\n'):
        st = ln.strip()
        if st.startswith('%%'):
            continue
        for m in re.finditer(r'"([^"]*)"', st):
            labs.append(m.group(1).replace('#quot;', '"').replace('<br/>', ' '))
        m = re.match(r'([^\[\]"]+?): \[[\d., ]+\]$', st)
        if m:
            labs.append(m.group(1).strip())
    return [ws(x) for x in labs if ws(x)]


def mermaid_lines(body):
    """the lines of a Mermaid block that are part of the diagram: HTML comments and `%%` comment lines removed"""
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    return [st for st in (ln.strip() for ln in body.split('\n')) if st and not st.startswith('%%')]


def _mlabel(x):
    return ws(x.replace('#quot;', '"').replace('<br/>', ' '))


def mermaid_parse(body):
    """Mermaid block -> model. flowchart: dir, nodes {id: label}, top (ids outside groups, in order), groups
    [{id, title, dir, nodes}], links [(from id, operator, to id)]; quadrantChart: axes {x|y: (low, high)}, quads
    {1..4: label}, points [(label, x, y)]. Lines that are none of these are listed in `bad`."""
    M = dict(kind=None, dir=None, nodes={}, top=[], groups=[], links=[], axes={}, quads={}, points=[], bad=[])
    cur = None
    for k, st in enumerate(mermaid_lines(body)):
        if k == 0:
            m = re.fullmatch(r'flowchart (\w+)', st)
            if m:
                M['kind'], M['dir'] = 'flow', m.group(1)
            elif st == 'quadrantChart':
                M['kind'] = 'quadrant'
            else:
                M['bad'].append(st)
            continue
        if M['kind'] == 'flow':
            m = re.fullmatch(r'subgraph (\w+)\["([^"]*)"\]', st)
            if m and cur is None:
                cur = dict(id=m.group(1), title=_mlabel(m.group(2)), dir=None, nodes=[])
                M['groups'].append(cur)
                continue
            if st == 'end' and cur is not None:
                cur = None
                continue
            m = re.fullmatch(r'direction (\w+)', st)
            if m and cur is not None and cur['dir'] is None and not cur['nodes']:
                cur['dir'] = m.group(1)
                continue
            m = re.fullmatch(r'(\w+)\["([^"]*)"\]', st)
            if m and m.group(1) not in M['nodes']:
                M['nodes'][m.group(1)] = _mlabel(m.group(2))
                (cur['nodes'] if cur is not None else M['top']).append(m.group(1))
                continue
            tk = st.split()
            if len(tk) >= 3 and len(tk) % 2 == 1 and all(re.fullmatch(r'\w+', x) for x in tk[0::2]) \
                    and not any(re.search(r'[\w"\[\]]', x.replace('x', '').replace('o', '')) for x in tk[1::2]):
                M['links'] += list(zip(tk[0::2], tk[1::2], tk[2::2]))
                continue
        elif M['kind'] == 'quadrant':
            m = re.fullmatch(r'([xy])-axis "([^"]*)" --> "([^"]*)"', st)
            if m and m.group(1) not in M['axes']:
                M['axes'][m.group(1)] = (_mlabel(m.group(2)), _mlabel(m.group(3)))
                continue
            m = re.fullmatch(r'quadrant-([1-4]) "([^"]*)"', st)
            if m and int(m.group(1)) not in M['quads']:
                M['quads'][int(m.group(1))] = _mlabel(m.group(2))
                continue
            m = re.fullmatch(r'([^\[\]":]+): \[(\d*\.?\d+), (\d*\.?\d+)\]', st)
            if m:
                M['points'].append((ws(m.group(1)), float(m.group(2)), float(m.group(3))))
                continue
        M['bad'].append(st)
    if cur is not None:
        M['bad'].append('subgraph %s is not closed' % cur['id'])
    return M


DIRS = {'↓': ('TD', 'TB'), '→': ('LR',), '↑': ('BT',), '←': ('RL',)}
DIRNAME = {'TD': 'top to bottom', 'TB': 'top to bottom', 'LR': 'left to right', 'BT': 'bottom to top', 'RL': 'right to left'}
BAND = 0.1      # a plotted item closer than this to the middle of an axis counts as sitting on the dividing line


def side(rel):
    return 'low' if rel < -BAND else 'high' if rel > BAND else 'middle'


def compare_diagram(M, W):
    """differences between a parsed Mermaid block M and the model W built from the source markup"""
    from collections import Counter
    out = ['line %r is not a node, link, group, axis, quadrant or item line of the diagram' % b[:80] for b in M['bad']]
    if M['kind'] != W['kind']:
        return out + ['is a %s, the source diagram needs a %s' % (M['kind'], W['kind'])]
    if W['kind'] == 'flow':
        if M['dir'] not in W['dirs']:
            out.append('direction keyword %s (%s); the source layout runs %s (%s)' % (M['dir'], DIRNAME.get(M['dir'], 'unknown'), DIRNAME[W['dirs'][0]], ' or '.join(W['dirs'])))
        name = dict(M['nodes'])
        name.update({g['id']: g['title'] for g in M['groups']})
        got = [name[i] for i in M['top']]
        if got != W['nodes']:
            miss, extra = [x for x in W['nodes'] if x not in got], [x for x in got if x not in W['nodes']]
            out.append('nodes differ from the source: %s' % ('; '.join(['missing %r' % x[:60] for x in miss] + ['not in the source %r' % x[:60] for x in extra]) or 'same labels in another order'))
        wg, gg = W.get('groups', []), M['groups']
        if [g['title'] for g in gg] != [g[0] for g in wg]:
            out.append('groups %r, the source has %r in this order' % ([g['title'] for g in gg], [g[0] for g in wg]))
        else:
            for g, (title, dirs, labs) in zip(gg, wg):
                if g['dir'] not in dirs:
                    out.append('group %r: direction %s, the source layout runs %s (%s)' % (title, g['dir'], DIRNAME[dirs[0]], ' or '.join(dirs)))
                if [name[i] for i in g['nodes']] != labs:
                    out.append('group %r: members %r, the source has %r in this order' % (title, [name[i][:40] for i in g['nodes']], [x[:40] for x in labs]))
        directed, invisible = Counter(), Counter()
        for a, op, b in M['links']:
            if a not in name or b not in name:
                out.append('link %s %s %s uses an undeclared node' % (a, op, b))
            elif op == '-->':
                directed[(name[a], name[b])] += 1
            elif op == '~~~':
                invisible[(name[a], name[b])] += 1
            else:
                out.append('link %s %s %s is drawn as a visible connection of another kind; the source has only arrows (-->)%s'
                           % (a, op, b, '' if W['edges'] else ' - and none in this diagram'))
        we = Counter(W['edges'])
        for (a, b), n in (we - directed).items():
            out.append('connection %r --> %r is missing (%d in the block, %d in the source)%s'
                       % (a[:50], b[:50], directed[(a, b)], we[(a, b)], '; it is drawn in the opposite direction' if directed[(b, a)] > we[(b, a)] else ''))
        for (a, b), n in (directed - we).items():
            out.append('connection %r --> %r is not in the source (%d in the block, %d in the source)' % (a[:50], b[:50], directed[(a, b)], we[(a, b)]))
        wi = Counter()
        for title, dirs, labs in wg:
            wi.update(zip(labs, labs[1:]))
        wi.update(zip([g[0] for g in wg], [g[0] for g in wg][1:]))
        if invisible != wi:
            for (a, b), n in (wi - invisible).items():
                out.append('layout link %r ~~~ %r is missing (it keeps the source order of the zones)' % (a[:50], b[:50]))
            for (a, b), n in (invisible - wi).items():
                out.append('layout link %r ~~~ %r does not follow the source order' % (a[:50], b[:50]))
        return out
    for ax in 'xy':
        if M['axes'].get(ax) != W['axes'][ax]:
            g = M['axes'].get(ax)
            out.append('%s-axis is %s; the source has low end %r, high end %r%s' % (
                ax, 'missing or incomplete' if g is None else 'low end %r, high end %r' % g, W['axes'][ax][0], W['axes'][ax][1],
                ' (reversed)' if g == W['axes'][ax][::-1] else ''))
    pos = {1: 'top right', 2: 'top left', 3: 'bottom left', 4: 'bottom right'}
    for q in sorted(set(M['quads']) | set(W['quads'])):
        if M['quads'].get(q) != W['quads'].get(q):
            out.append('quadrant-%d (%s) is %r, the source has %r there' % (q, pos[q], M['quads'].get(q), W['quads'].get(q)))
    gp = {l: (x, y) for l, x, y in M['points']}
    wp = {p[0]: p for p in W['points']}
    if len(gp) != len(M['points']) or sorted(gp) != sorted(wp):
        out.append('plotted items %r, the source has %r' % ([p[0] for p in M['points']], sorted(wp)))
    else:
        for l, (x, y) in gp.items():
            for axn, v, ws_ in (('x', x, wp[l][1]), ('y', y, wp[l][2])):
                if side(v - 0.5) != ws_:
                    out.append('item %r: %s = %.2f puts it on the %s side of the %s-axis, in the source it is on the %s side (%s to %s)'
                               % (l, axn, v, side(v - 0.5), axn, ws_, W['axes'][axn][0], W['axes'][axn][1]))
        for axn, gi, wi_ in (('x', 0, 3), ('y', 1, 4)):
            if sorted(gp, key=lambda l: (gp[l][gi], l)) != sorted(wp, key=lambda l: (wp[l][wi_], l)):
                out.append('items along the %s-axis are ordered %r, in the source %r' % (axn, sorted(gp, key=lambda l: gp[l][gi]), sorted(wp, key=lambda l: wp[l][wi_])))
    return out


def css_rule(src, cls):
    """declarations of the first CSS rule for .cls in the page"""
    m = re.search(r'\.%s\s*\{([^}]*)\}' % re.escape(cls), src.html)
    return m.group(1) if m else ''


def css_columns(decl):
    m = re.search(r'grid-template-columns:\s*([^;]+)', decl)
    if not m:
        return 1
    r = re.match(r'repeat\((\d+)', m.group(1).strip())
    return int(r.group(1)) if r else len(m.group(1).split())


def node_label(x):
    """label of a diagram node as written in the Mermaid block: its number (if the node shows one) and its text"""
    if x.has('signal-item'):
        d = [k for k in x.kids() if not k.has('box')]
        lab = N('x')
        lab.c = [k for k in d[0].c if not (isinstance(k, N) and k.has('sig-label'))]
        t = lab.T()
    else:
        sp = [k for k in x.by_tag('span') if not k.has('diagram-node-num')]
        t = sp[0].T() if sp else x.T()
    num = x.by_class('diagram-node-num')
    return '%s. %s' % (num[0].T(), t) if num else t


def flow_model(src, n):
    """rows of nodes with arrow elements between them: an arrow row with k arrows between a row of m and a row of
    n nodes connects them one-to-many (m = 1), many-to-one (n = 1) or column by column (m = n); side boxes and
    annotations carry no arrows"""
    def isnode(x):
        return x.has('diagram-node') or x.has('signal-item')
    nodes, edges, glyphs, prev, arrows = [], [], set(), None, 0
    for k in n.by_class('diagram-flow')[0].kids():
        if k.has('diagram-arrow') or k.has('diagram-arrow-row'):
            a = [k] if k.has('diagram-arrow') else k.by_class('diagram-arrow')
            arrows += len(a)
            glyphs |= {x.T() for x in a}
        elif k.has('diagram-row'):
            row = [node_label(x) for x in k.all(isnode)]
            nodes += row
            if prev is not None and arrows:
                if len(prev) == 1 and arrows == len(row):
                    edges += [(prev[0], r) for r in row]
                elif len(row) == 1 and arrows == len(prev):
                    edges += [(p, row[0]) for p in prev]
                elif len(prev) == len(row) == arrows:
                    edges += list(zip(prev, row))
                else:
                    raise ValueError('diagram: %d arrows between rows of %d and %d nodes' % (arrows, len(prev), len(row)))
            prev, arrows = row, 0
        elif k.has('diagram-side'):
            nodes += [node_label(x) for x in k.all(isnode)]
    if len(glyphs) > 1 or not glyphs <= set(DIRS):
        raise ValueError('diagram: arrow glyphs %r' % glyphs)
    return dict(kind='flow', dirs=DIRS[glyphs.pop()] if glyphs else ('TD', 'TB'), nodes=nodes, edges=edges, groups=[])


def trace_model(src, n):
    """labelled lists of boxes stacked on top of each other, no connections (single-column grids)"""
    groups = []
    for k in n.kids():
        if k.has('bucket-label'):
            groups.append((k.T(), ('TB', 'TD'), []))
        else:
            if 'grid-template-columns' in k.a.get('style', ''):
                raise ValueError('diagram: trace list with columns')
            groups[-1][2].extend(x.T() for x in k.by_class('diagram-trace-node'))
    return dict(kind='flow', dirs=('TB', 'TD'), nodes=[], edges=[], groups=groups)


def svg_quadrant_model(src, n):
    """SVG plane: the two solid lines are the axes, the two dashed lines split the plane; text under the horizontal
    axis = its low (left) and high (right) end, text left of the vertical axis = its low (bottom) and high (top) end,
    text above the plane = the name of the vertical axis. Cards are absolutely positioned (left/top in percent)."""
    svg = n.by_tag('svg')[0]
    vw, vh = [float(x) for x in svg.a['viewbox'].split()[2:]]

    def f(l, k):
        return float(l.a[k])
    solid = [l for l in svg.by_tag('line') if 'stroke-dasharray' not in l.a]
    dash = [l for l in svg.by_tag('line') if 'stroke-dasharray' in l.a]
    vx, hz = [l for l in solid if l.a['x1'] == l.a['x2']][0], [l for l in solid if l.a['y1'] == l.a['y2']][0]
    x0, y0 = f(vx, 'x1'), f(hz, 'y1')
    x1, ytop = max(f(hz, 'x1'), f(hz, 'x2')), min(f(vx, 'y1'), f(vx, 'y2'))
    dx, dy = f([l for l in dash if l.a['x1'] == l.a['x2']][0], 'x1'), f([l for l in dash if l.a['y1'] == l.a['y2']][0], 'y1')
    texts = [(float(x.a['x']), float(x.a['y']), x.T()) for x in svg.by_tag('text')]
    xl = sorted(x for x in texts if x[1] > y0)
    yl = sorted((x for x in texts if x[0] < x0 and x[1] <= y0), key=lambda x: -x[1])
    title = [x for x in texts if x not in xl and x not in yl]
    axes = dict(x=(xl[0][2], xl[-1][2]), y=((title[0][2] + ': ' if title else '') + yl[0][2], yl[-1][2]))
    box, card = css_rule(src, 'diagram-quadrant'), css_rule(src, 'diagram-quadrant-card')
    bw, bh = float(re.search(r'max-width:([\d.]+)px', box).group(1)), float(re.search(r'[; ]height:([\d.]+)px', box).group(1))
    cw, fs = float(re.search(r'[; ]width:([\d.]+)px', card).group(1)), float(re.search(r'font-size:([\d.]+)px', card).group(1))
    lh, pad = float(re.search(r'line-height:([\d.]+)', card).group(1)), float(re.search(r'padding:([\d.]+)px', card).group(1))
    pts = []
    for c in n.by_class('diagram-quadrant-card'):
        left, top = [float(re.search(r'%s:([\d.]+)%%' % k, c.a['style']).group(1)) for k in ('left', 'top')]
        title_ = c.by_class('qc-title')[0].T()
        desc = ws(''.join(k for k in c.c if isinstance(k, str)))
        # height of the card: title line + wrapped description (average glyph about 0.55 em) + padding
        lines = 1 + -(-int(len(desc) * 0.55 * fs) // int(cw - 2 * pad - 3))
        cx, cy = (left / 100 * bw + cw / 2) * vw / bw, (top / 100 * bh + (2 * pad + lines * fs * lh) / 2) * vh / bh
        rx, ry = (cx - dx) / (x1 - x0), (dy - cy) / (y0 - ytop)
        pts.append((title_, side(rx), side(ry), rx, ry))
    return dict(kind='quadrant', axes=axes, quads={}, points=pts)


def plane_model(src, n):
    """CSS grid of drop zones with the axis labels written next to it; an arrow glyph on a label tells which end of
    which axis it names (← low x, → high x, ↓ low y, ↑ high y)"""
    ends = {}
    for k in n.p.kids():
        if k.tag == 'div' and 'font-size' in k.a.get('style', '') and not k.cls():
            for piece in ([c.T() for c in k.kids()] or [x.strip() for x in k.T().split(' / ')]):
                m = re.match(r'^([←↑↓→])\s*(.*)$', piece) or re.match(r'^(.*?)\s*([←↑↓→])$', piece)
                g, lab = (m.group(1), m.group(2)) if m.group(1) in '←↑↓→' else (m.group(2), m.group(1))
                if g in ends:
                    raise ValueError('plane: two labels for %s' % g)
                ends[g] = lab
    zones = [z.by_class('plane-zone-label')[0].T() for z in n.kids() if z.has('plane-zone')]
    if css_columns(css_rule(src, 'plane-grid')) != 2 or len(zones) != 4:
        raise ValueError('plane: not a two-by-two grid')
    return dict(kind='quadrant', axes=dict(x=(ends['←'], ends['→']), y=(ends['↓'], ends['↑'])),
                quads={2: zones[0], 1: zones[1], 3: zones[2], 4: zones[3]}, points=[])


def default_model(src, sid, n):
    if n.has('diagram-quadrant'):
        return svg_quadrant_model(src, n)
    if n.has('plane-grid'):
        return plane_model(src, n)
    if n.by_class('diagram-flow'):
        return flow_model(src, n)
    if n.by_class('diagram-trace-node'):
        return trace_model(src, n)
    raise ValueError('no model for diagram %s:%s' % (sid, '.'.join(n.cls())))


def check_place(src, idx, md, R, code, root, line, where, name):
    """the Markdown item at `line` renders the source element `root`: it must sit between the source text that
    precedes the element and the source text that follows it (so it cannot move to another screen)"""
    own = [k for k, b in enumerate(src.section_blocks(idx)) if b[2] is root]
    pos = R.offsets.get(md.name, {}).get(line)
    if not own or pos is None:
        return
    anch = R.anchors.get(md.name, [])
    before, after = [a for a in anch if a[0] < own[0]], [a for a in anch if a[0] > own[-1]]
    if before and before[-1][2] > pos:
        R.err(code, where, name, 'not in its place: it is written before %r, which precedes it in the source' % before[-1][3][:70])
    if after and after[0][1] < pos:
        R.err(code, where, name, 'not in its place: it is written after %r, which follows it in the source' % after[0][3][:70])


# ------------------------------------------------------------------ the check
class Report:
    def __init__(s):
        s.errors, s.info, s.binds, s.computed = [], [], [], set()
        s.anchors, s.offsets = {}, {}      # per file: [(source block index, start, end)] and {line: stream offset}
        s.claimed = set()                  # (file, first line) of every Markdown table verified by some check
        s.keynotes = {}                    # (file, line) -> editor notes verified by an exercise spec on that line

    def err(s, code, where, item, msg=''):
        s.errors.append('[%s] %s: %s%s' % (code, where, item, (' -- ' + msg) if msg else ''))

    def note(s, t):
        s.info.append(t)


def sentences(t):
    return [x for x in re.split(r'(?<=[.!?])["”’)]*\s+', t) if x.strip()]


def check(slug, folder, quiet=True):
    src = Source.get(slug)
    R = Report()
    if not os.path.isabs(folder):
        folder = os.path.join(REPO, 'Claude_Academy', folder)
    files = sorted(f for f in os.listdir(folder) if re.match(r'\d\d-.*\.md$', f))
    mds = {f: MD(os.path.join(folder, f), src) for f in files}
    check_readme(src, folder, files, mds, R)
    secfile = {}
    for i, (label, ids) in enumerate(src.sections):
        if i < len(files):
            secfile[i] = mds[files[i]]
    import arch_exercises
    arch_exercises.check(src, secfile, R)
    for i, md in secfile.items():
        label, ids = src.sections[i]
        if ids == ['CERT']:
            body = [u.raw for u in md.units if u.kind not in ('blank',)]
            want = ['# ' + label, 'Source: ' + src.meta['page'], MC_LINE]
            got = [re.sub(r'^> ', '', x) if False else x for x in body]
            if [u.raw for u in md.units if u.kind != 'blank'] != want:
                R.err('h', md.name, 'module-complete file', 'must hold only the title, the Source line and %r' % MC_LINE)
            continue
        if src.cfg.get('screen_headings'):
            want = [src.title[sid] for sid in ids if sid != 'CERT']
            got = [(md_plain(u.raw[3:]), u.line) for u in md.units if u.kind == 'h' and u.raw.startswith('## ')]
            if [g for g, _ in got] != want:
                R.err('a', md.name, 'screen headings', 'the "## " headings are %r; the screens of this section are titled %r in the page script, in this order'
                      % ([g for g, _ in got], want))
        check_forward(src, i, md, R)
        check_tables(src, i, md, R)
        check_table_form(md, R)
        check_grids(src, i, md, R)
        check_duplicates(src, i, md, R)
        check_code(src, i, md, R)
        check_diagrams(src, i, md, R)
        check_calculators(src, i, md, R)
        check_reverse(src, i, md, R)
        check_misc(src, i, md, R)
        for line, rows in md.tables:
            if (md.name, line) not in R.claimed:
                R.err('c', '%s:%d' % (md.name, line), 'table %r' % ' | '.join(rows[0])[:60],
                      'not verified by any check: it is neither a source table, a drop-zone grid, an exercise table nor a calculator table (header changed, or table invented)')
    arch_exercises.check_keynotes(src, secfile, R)
    arch_exercises.check_display(src, secfile, R)
    return R


# ---- h
def check_readme(src, folder, files, mds, R):
    p = os.path.join(folder, 'README.md')
    if not os.path.exists(p):
        R.err('h', 'README.md', 'file', 'missing')
        return
    md = MD(p, src)
    first = md.lines[0] if md.lines else ''
    if first != '# ' + src.module_title:
        R.err('h', 'README.md', 'line 1', 'title %r is not the module title %r' % (first, '# ' + src.module_title))
    links = [(int(m.group(1)), m.group(2), m.group(3), k + 1) for k, ln in enumerate(md.lines)
             for m in [re.match(r'(\d+)\. \[([^\]]+)\]\(([^)]+)\)', ln)] if m]
    labels = [l for l, _ in src.sections]
    if len(files) != len(labels):
        R.err('h', 'README.md', 'lesson files', '%d numbered files for %d menu sections' % (len(files), len(labels)))
    if len(links) != len(labels):
        R.err('h', 'README.md', 'index', '%d numbered links for %d menu sections' % (len(links), len(labels)))
    for k, label in enumerate(labels):
        if k >= len(links):
            R.err('h', 'README.md', 'section %d %r' % (k + 1, label), 'no numbered link')
            continue
        n, text, target, line = links[k]
        where = 'README.md:%d' % line
        if n != k + 1:
            R.err('h', where, 'link %r' % text, 'numbered %d, expected %d' % (n, k + 1))
        if text != label:
            R.err('h', where, 'link %d' % (k + 1), 'label %r is not menu section %r' % (text, label))
        tp = os.path.join(folder, target)
        if not os.path.isfile(tp):
            R.err('h', where, 'link %r' % text, 'target %r does not exist' % target)
            continue
        if k < len(files) and target != files[k]:
            R.err('h', where, 'link %r' % text, 'target %r is not file %d (%r)' % (target, k + 1, files[k]))
        h1 = open(tp, encoding='utf8').read().split('\n')[0]
        if h1 != '# ' + label:
            R.err('h', target, 'H1', '%r is not the section title %r' % (h1, '# ' + label))
        srcline = [l for l in open(tp, encoding='utf8').read().split('\n')[1:4] if l.strip()]
        if not srcline or srcline[0] != '> Source: ' + src.meta['page']:
            R.err('h', target, 'Source line', 'expected "> Source: %s"' % src.meta['page'])
    # the Source line holds the page URL and nothing else (a descriptor goes into an editor note on its own line)
    want = '> Source: ' + src.meta['page']
    srcl = [k + 1 for k, ln in enumerate(md.lines) if re.match(r'\s*(>\s*)*Source\b', ln) or src.meta['page'] in ln]
    if [md.lines[k - 1] for k in srcl] != [want]:
        for k in srcl or [1]:
            if not srcl or md.lines[k - 1] != want:
                R.err('h', 'README.md:%d' % k, 'Source line', 'expected exactly one line %r (found %r)' % (want, md.lines[k - 1][:160] if srcl else None))
        if want in [md.lines[k - 1] for k in srcl] and len(srcl) > 1 and all(md.lines[k - 1] == want for k in srcl):
            R.err('h', 'README.md:%d' % srcl[1], 'Source line', 'written %d times' % len(srcl))
    check_structure(md, R)
    # overview: the lines of the module's opening card (eyebrow, summary, counts), each as a paragraph of its own
    # between the title and the Source line; any other paragraph there is a complete text block of the first screen
    splash = src.dom.by_class('splash-card')[0]
    need = [x[0].T() for x in (splash.by_class(c) for c in ('splash-eyebrow', 'splash-sub', 'splash-meta')) if x]
    end = srcl[0] if srcl else len(md.lines) + 1
    paras = [(u.line, md_plain(u.raw)) for u in md.units if u.kind == 'p' and 1 < u.line < end]
    for t in need:
        n = sum(1 for _, x in paras if x == t)
        if n != 1:
            R.err('h', 'README.md', 'overview line %r' % t[:70], '%s (a line of the module\'s opening card; it must be a paragraph between the title and the Source line)' % ('missing' if not n else 'written %d times' % n))
    first = [b for b, _ in src.blocks(src.screen[src.SCREENS[0]['id']])]
    extra = [(line, x) for line, x in paras if x not in need]
    for line, x in extra:
        if x not in first:
            R.err('h', 'README.md:%d' % line, 'overview paragraph %r' % x[:70], 'is neither a line of the opening card nor a complete paragraph of the first screen')
    if len(extra) != src.cfg.get('readme_intro', 1):
        R.err('h', 'README.md', 'overview', '%d paragraph(s) from the first screen, expected %d' % (len(extra), src.cfg.get('readme_intro', 1)))
    # reverse check of the README prose against the whole page
    corpus = src.all_text + ' \n ' + ' \n '.join(x['title'] for x in src.SCREENS)
    for u in md.units:
        if u.kind == 'code':
            if u.lang == 'mermaid':
                R.err('f', 'README.md:%d' % u.line, 'Mermaid block', 'the README has no diagram in the source')
            for cl in u.raw.split('\n'):
                if ws(cl) and not reverse_ok(src, corpus, ws(cl)):
                    R.err('i', 'README.md:%d' % u.line, 'fenced block line %r' % ws(cl)[:80], 'not in the module page')
            continue
        if u.kind in ('blank', 'comment', 'sep'):
            continue
        b = md.body(u)
        if md.lines[u.line - 1] == want or u.raw in ('## Sections', '## Lessons'):
            continue
        m = re.match(r'(\d+)\. \[[^\]]+\]\([^)]+\.md\)(?: — (.*))?$', b)
        if m and src.cfg.get('screen_headings') and int(m.group(1)) <= len(src.sections):
            want_t = '; '.join(src.title[sid] if sid != 'CERT' else src.title.get(sid, 'Module Complete') for sid in src.sections[int(m.group(1)) - 1][1])
            if (m.group(2) or '') != want_t:
                R.err('h', 'README.md:%d' % u.line, 'index entry %s' % m.group(1), 'screen titles after the link are %r, the page script has %r' % (m.group(2), want_t))
        elif m and m.group(2):
            R.err('h', 'README.md:%d' % u.line, 'index entry %s' % m.group(1), 'text after the link: %r' % m.group(2)[:60])
        if re.match(r'\d+\. \[[^\]]+\]\([^)]+\.md\)', b):
            b = re.sub(r'^\d+\. \[[^\]]+\]\([^)]+\.md\)( — )?', '', b)       # the index entry itself is checked above
            b = '<br/>'.join(b.split('; '))
        for piece in pieces(md, b):
            if not reverse_ok(src, corpus, piece):
                R.err('i', 'README.md:%d' % u.line, repr(piece[:90]), 'not in the module page')


ANCHOR = 5      # blocks longer than this many words are matched first and fix the positions of the short ones


# ---- a, b
def check_forward(src, idx, md, R):
    R.offsets[md.name] = {}
    stream = md.stream(calc=True, offsets=R.offsets[md.name])
    raw = md.text
    nblocks = nfall = 0

    def code(t):
        return 'a' if len(t.split()) > 3 else 'b'
    # tokens: whole blocks; a long block that is not in the file as one piece is replaced by its text-node runs
    toks = []
    for bi, (block, runs, fl) in enumerate(src.section_blocks(idx)):
        nblocks += 1
        if fl:
            for r in (runs if find_wb(stream, block) < 0 else [block]):
                if find_wb(stream, r) < 0:
                    R.err(code(r), md.name, repr(r[:100]), 'missing (case- and punctuation-sensitive)')
            continue
        if len(block.split()) > ANCHOR and find_wb(stream, block) < 0:
            nfall += 1
            toks += [(r, block, bi) for r in runs]
        else:
            toks.append((block, runs, bi))
    # pass 1: long tokens are anchors, matched greedily in order
    tokpos = []
    pos, anchor = 0, {}
    for k, (t, _, _bi) in enumerate(toks):
        if len(t.split()) <= ANCHOR:
            continue
        j = find_wb(stream, t, pos)
        if j >= 0:
            anchor[k] = (j, j + len(t))
            tokpos.append((_bi, j))
            pos = j + len(t)
        elif find_wb(stream, t) >= 0:
            R.err('a', md.name, repr(t[:100]), 'present but out of order')
        else:
            R.err('a', md.name, repr(t[:100]), 'missing (case- and punctuation-sensitive)')
    # pass 2: short tokens must sit between the anchors around them
    keys = sorted(anchor)
    R.anchors[md.name] = [(toks[k][2],) + anchor[k] + (toks[k][0],) for k in keys]
    pos = 0
    import bisect
    for k, (t, runs, _bi) in enumerate(toks):
        if k in anchor:
            pos = anchor[k][1]
            continue
        if len(t.split()) > ANCHOR:
            continue
        nx = bisect.bisect_right(keys, k)
        end = anchor[keys[nx]][0] if nx < len(keys) else len(stream)
        win = stream[:end]
        parts = [t] if find_wb(win, t, pos) >= 0 or not isinstance(runs, list) or len(runs) < 2 else runs
        for r in parts:
            j = find_wb(win, r, pos)
            if j >= 0:
                tokpos.append((_bi, j))
                pos = j + len(r)
            elif find_wb(stream, r) >= 0:
                R.err('b', md.name, repr(r[:100]), 'present but out of order (not between its neighbours)')
            else:
                R.err('b', md.name, repr(r[:100]), 'missing (case- and punctuation-sensitive)')
    # attribute text shown to the learner: placeholders and hover definitions (no position in the text flow)
    label, ids = src.sections[idx]
    for sid in ids:
        if sid in src.quiz:
            continue
        for n in src.screen[sid].walk():
            if src.cfg['skip'](n):
                continue
            ph = n.a.get('placeholder') if n.tag in ('textarea', 'input') else None
            if ph and ph.strip():
                lines = [ws(x) for x in ph.split('\n') if ws(x)]
                mdl = [re.sub(r'(<br/>)?\s*$', '', re.sub(r'^(\s*>\s?)+', '', l)).strip() for l in md.lines]
                mdl = [l for l in mdl if l]
                if len(lines) == 1:
                    if lines[0] not in raw:
                        R.err('b', md.name, 'placeholder %r' % lines[0][:80], 'missing')
                else:
                    ok = any(mdl[k:k + len(lines)] == lines for k in range(len(mdl)))
                    if not ok:
                        R.err('b', md.name, 'placeholder %r' % lines[0][:60], 'its %d lines are not written as %d separate lines' % (len(lines), len(lines)))
    # hover definitions (data-tip): each one once per occurrence, inside the part of the file that renders its screen
    # (from the first source text of the screen to the first source text of the next screen)
    from collections import Counter
    sids = src._secsid[idx]
    start = {}
    for bi, j in tokpos:
        start[sids[bi]] = min(j, start.get(sids[bi], j))
    seq = [sid for sid in ids if sid in start]
    for sid in ids:
        if sid in src.quiz or sid == 'CERT':
            continue
        tips = Counter(ws(n.a['data-tip']) for n in src.screen[sid].walk() if n.a.get('data-tip') and not src.cfg['skip'](n))
        if not tips:
            continue
        if sid not in start:
            R.err('b', md.name, 'hover definitions of screen %s' % sid, 'no text of this screen found, cannot place its %d definitions' % sum(tips.values()))
            continue
        nxt = seq[seq.index(sid) + 1:]
        region = stream[start[sid]:start[nxt[0]] if nxt else len(stream)]
        for tip, n in tips.items():
            got = region.count(md_plain(tip))
            if got < n:
                R.err('b', md.name, 'hover definition %r' % tip[:70], 'screen %s has it %d time%s, the part of the file for that screen %d' % (sid, n, '' if n == 1 else 's', got))
    R.note('%s: %d source text blocks checked in order (%d compared node by node)' % (md.name, nblocks, nfall))


# ---- c
def src_tables(src, idx):
    out = []
    for sid in src.sections[idx][1]:
        if sid in src.quiz or sid == 'CERT':
            continue
        for t in src.screen[sid].by_tag('table'):
            if t.by_tag('button') or t.by_tag('select') or src.cfg['skip'](t):
                continue
            rows = []
            for tr in t.by_tag('tr'):
                cells = []
                for c in tr.kids():
                    if c.tag in ('td', 'th'):
                        cells.append(cell_text(src, c))
                        cells += [''] * (int(c.a.get('colspan', 1)) - 1)
                rows.append(cells)
            out.append((sid, rows))
    return out


def cell_text(src, c):
    return ws(' '.join(b for b, _ in src.blocks(c)))


def md_cell(md, c):
    t = md_plain(md.strip_notes(c, ' '))
    return ws(re.sub(r'(^|\s)(•|\d+\.)\s', ' ', ' ' + t)) if False else t


def check_tables(src, idx, md, R):
    k = 0
    for sid, rows in src_tables(src, idx):
        head = rows[0]
        found = None
        for j in range(k, len(md.tables)):
            if [md_cell(md, c) for c in md.tables[j][1][0]] == head:
                found = j
                break
        item = 'table %r (screen %s)' % (' | '.join(head)[:70], sid)
        if found is None:
            R.err('c', md.name, item, 'no Markdown table with this header row after line %d'
                  % (md.tables[k - 1][0] if k else 0))
            continue
        k = found + 1
        line, mrows = md.tables[found]
        R.claimed.add((md.name, line))
        if len(mrows) != len(rows):
            R.err('c', '%s:%d' % (md.name, line), item, '%d rows, source has %d' % (len(mrows), len(rows)))
        for r, (sr, mr) in enumerate(zip(rows, mrows)):
            if len(sr) != len(mr):
                R.err('c', '%s:%d' % (md.name, line + r + (1 if r else 0)), item, 'row %d has %d cells, source has %d' % (r + 1, len(mr), len(sr)))
                continue
            for cidx, (sc, mc) in enumerate(zip(sr, mr)):
                got = md_cell(md, mc)
                if got != sc and ws(got.replace('• ', '')) != sc and ws(re.sub(r'(^| )\d+\. ', ' ', got.replace('• ', ''))) != sc:
                    R.err('c', '%s:%d' % (md.name, line + r + (1 if r else 0)), item,
                          'row %d col %d is %r, source %r' % (r + 1, cidx + 1, got[:60], sc[:60]))


def check_table_form(md, R):
    """every run of table lines is a GFM table: header row, one separator row right under it, the same number of
    cells in every row, every row closed with a pipe"""
    U, k = md.units, 0
    while k < len(U):
        if U[k].kind not in ('tr', 'sep'):
            k += 1
            continue
        j = k + 1
        while j < len(U) and U[j].kind in ('tr', 'sep') and U[j].line == U[j - 1].line + 1:
            j += 1
        grp, where = U[k:j], '%s:%d' % (md.name, U[k].line)
        k = j
        if grp[0].kind != 'tr' or len(grp) < 2 or grp[1].kind != 'sep':
            R.err('c', where, 'table %r' % grp[0].raw[:60], 'no separator row under the header row (not a table in GFM)')
            continue
        n = len(split_row(grp[0].raw))
        if not any(md_plain(c) for c in split_row(grp[0].raw)):
            R.err('c', where, 'table', 'every header cell is empty')
        seen = {}
        for g in grp[2:]:
            if g.kind == 'tr':
                key = tuple(g.cells)
                if key in seen and any(g.cells):
                    R.err('c', '%s:%d' % (md.name, g.line), 'table %r' % grp[0].raw[:60], 'row is a duplicate of line %d' % seen[key])
                seen.setdefault(key, g.line)
        for g in grp:
            if g.kind == 'sep' and g is not grp[1]:
                R.err('c', '%s:%d' % (md.name, g.line), 'table %r' % grp[0].raw[:60], 'second separator row')
            if not g.raw.endswith('|') or g.raw.endswith('\\|'):
                R.err('c', '%s:%d' % (md.name, g.line), 'table %r' % grp[0].raw[:60], 'row is not closed with a pipe')
            elif len(split_row(g.raw)) != n:
                R.err('c', '%s:%d' % (md.name, g.line), 'table %r' % grp[0].raw[:60], 'row has %d cells, the header has %d' % (len(split_row(g.raw)), n))


def src_grids(src, idx):
    """drop-zone grids that are not HTML tables: [(screen, element, rows of cells)]; a head cell holds its label, a
    zone is an empty cell. The number of columns comes from the grid's CSS rule."""
    out = []
    pred = src.cfg.get('grid')
    for sid in src.sections[idx][1]:
        if pred is None or sid in src.quiz or sid == 'CERT':
            continue
        for n in src.screen[sid].all(pred):
            cols = css_columns(css_rule(src, n.cls()[0]))
            cells = [k.T() for k in n.kids()]
            if cols < 2 or len(cells) % cols:
                raise ValueError('grid %s: %d cells in %d columns' % (sid, len(cells), cols))
            out.append((sid, n, [cells[r:r + cols] for r in range(0, len(cells), cols)]))
    return out


def check_grids(src, idx, md, R):
    for sid, n, rows in src_grids(src, idx):
        zones = sum(1 for k in n.kids() if any('zone' in c for c in k.cls()))
        name = 'grid %s:%s (%d zones; columns %s; rows %s)' % (sid, '.'.join(n.cls()), zones, ', '.join(x for x in rows[0] if x), ', '.join(r[0] for r in rows[1:]))
        got = [(line, [[md_cell(md, c) for c in r] for r in mrows]) for line, mrows in md.tables]
        hit = [line for line, g in got if g == rows]
        if len(hit) == 1:
            R.claimed.add((md.name, hit[0]))
            check_place(src, idx, md, R, 'c', n, hit[0], '%s:%d' % (md.name, hit[0]), name)
            continue
        if len(hit) > 1:
            R.err('c', '%s:%d' % (md.name, hit[1]), name, 'written out %d times' % len(hit))
            continue
        near = [(line, g) for line, g in got if g and (g[0] == rows[0] or [r[:1] for r in g] == [r[:1] for r in rows])]
        if not near:
            R.err('c', md.name, name, 'the grid is not written out as a table with every zone, row head and column head in position')
            continue
        line, g = near[0]
        if len(g) != len(rows):
            R.err('c', '%s:%d' % (md.name, line), name, '%d rows, the source grid has %d' % (len(g), len(rows)))
        for r, (sr, mr) in enumerate(zip(rows, g)):
            if sr != mr:
                R.err('c', '%s:%d' % (md.name, line + r + (1 if r else 0)), name, 'row %d is %r, the source grid has %r' % (r + 1, mr, sr))


def count_wb(hay, needle):
    n, i = 0, find_wb(hay, needle)
    while i >= 0:
        n += 1
        i = find_wb(hay, needle, i + len(needle))
    return n


def check_duplicates(src, idx, md, R):
    """a paragraph / list item / quoted line may not be written more often than its text occurs in the source
    (section markup, attributes and the page script together)"""
    seen, in_calc = {}, False
    for u in md.units:
        if u.kind == 'comment':
            in_calc = u.raw == CALC_OPEN if u.raw in (CALC_OPEN, CALC_CLOSE) else in_calc
        if in_calc or u.kind not in ('p', 'q', 'li') or (md.name, u.line) in R.computed:
            continue
        t = md_plain(md.strip_notes(md.body(u), ' '))
        # the longest piece of source text in the line (a line may be composed: "term: definition", "a · b · c")
        parts = [re.sub(r'^[:,;]\s+', '', x) for q in emphasis_split(md, md.body(u)) for x in q.split(' · ')]
        longest = max(parts, key=len) if parts else ''
        if len(longest.split()) > ANCHOR:
            seen.setdefault(t, [longest, []])[1].append(u.line)
    corpus = None
    for t, (longest, lines) in seen.items():
        if len(lines) < 2:
            continue
        corpus = corpus or src.section_corpus(idx)
        n = count_wb(corpus, longest) + count_wb(src.js_text, longest)
        if len(lines) > max(n, 1):
            R.err('i', '%s:%d' % (md.name, lines[max(n, 1)]), repr(t[:90]), 'written %d times (lines %s), the source has it %s'
                  % (len(lines), ', '.join(map(str, lines)), '%d time%s' % (n, '' if n == 1 else 's') if n else 'once at most'))


# ---- g
def src_code(src, idx):
    out = []
    for sid in src.sections[idx][1]:
        if sid in src.quiz or sid == 'CERT':
            continue
        for n in src.screen[sid].walk():
            if n.tag in ('code', 'pre'):
                out.append(('inline' if n.tag == 'code' else 'block', n.text() if n.tag == 'pre' else ''.join(k if isinstance(k, str) else k.text() for k in n.c)))
            elif 'white-space:pre-wrap' in (n.a.get('style') or '').replace(' ', ''):
                out.append(('block', n.text().strip('\n')))
    return out


def check_code(src, idx, md, R):
    want = src_code(src, idx)
    got = []
    in_calc = False
    for u in md.units:
        if u.kind == 'comment':
            in_calc = u.raw == CALC_OPEN if u.raw in (CALC_OPEN, CALC_CLOSE) else in_calc
        if in_calc:
            continue
        if u.kind == 'code':
            if u.lang != 'mermaid':
                got.append(('block', u.raw, u.line))
        elif u.kind not in ('blank', 'comment', 'sep'):
            for m in re.finditer(r'`([^`]+)`', u.raw):
                got.append(('inline', m.group(1).replace('\\|', '|'), u.line))
    gi = 0
    for kind, text in want:
        if gi < len(got) and got[gi][0] == kind and got[gi][1] == text:
            gi += 1
            continue
        nxt = next((k for k in range(gi, len(got)) if got[k][:2] == (kind, text)), None)
        if nxt is None:
            R.err('g', md.name, 'code %r' % text[:60], 'source code element not reproduced byte-for-byte (next code in file: %r)'
                  % (got[gi][1][:40] if gi < len(got) else None))
        else:
            for k in range(gi, nxt):
                R.err('g', '%s:%d' % (md.name, got[k][2]), 'code %r' % got[k][1][:60], 'not a code element of the source section at this position')
            gi = nxt + 1
    for k in range(gi, len(got)):
        R.err('g', '%s:%d' % (md.name, got[k][2]), 'code %r' % got[k][1][:60], 'not a code element of the source section')


# ---- f
def src_diagrams(src, idx):
    out = []
    for sid in src.sections[idx][1]:
        if sid in src.quiz or sid == 'CERT':
            continue
        for n in src.screen[sid].walk():
            if src.cfg['diagram'](n):
                out.append((sid, n))
    return out


def check_diagrams(src, idx, md, R):
    want = src_diagrams(src, idx)
    got = [f for f in md.fences if f[0] == 'mermaid']
    for lang, body, line, prev in got:
        if prev != DIAGRAM_MARK:
            R.err('f', '%s:%d' % (md.name, line), 'Mermaid block', 'not preceded by %s' % DIAGRAM_MARK)
    if len(got) != len(want):
        R.err('f', md.name, 'Mermaid blocks', '%d in the file, %d diagrams in the source section (%s)'
              % (len(got), len(want), ', '.join('%s:%s' % (sid, '.'.join(n.cls()) or n.a.get('id', n.tag)) for sid, n in want)))
    used = set()
    for sid, n in want:
        texts = [b for b, _ in src.blocks(n, everything=True)]
        dtext = ' \n '.join(texts) + ' \n ' + ' \n '.join(r for _, rs in src.blocks(n, everything=True) for r in rs)
        extra = src.cfg.get('diagram_context', lambda n: [])(n)
        dtext += ' \n ' + ' \n '.join(extra)
        # the block for this diagram = the unused block sharing the most labels with it
        best, score = None, -1
        for k, (lang, body, line, prev) in enumerate(got):
            if k in used:
                continue
            sc = sum(1 for l in mermaid_labels(body) if find_wb(dtext, l) >= 0 or find_wb(dtext, re.sub(r'^\d+\. ', '', l)) >= 0)
            if sc > score:
                best, score = k, sc
        name = 'diagram %s:%s' % (sid, '.'.join(n.cls()) or n.a.get('id', n.tag))
        if best is None or score <= 0:
            R.err('f', md.name, name, 'no Mermaid block carries its labels')
            continue
        used.add(best)
        lang, body, line, prev = got[best]
        where = '%s:%d' % (md.name, line)
        labs = mermaid_labels(body)
        for l in labs:
            if find_wb(dtext, l) < 0:
                m = re.match(r'(\d+)\. (.*)$', l)
                if not (m and find_wb(dtext, m.group(2)) >= 0 and find_wb(dtext, m.group(1)) >= 0) and \
                        not (': ' in l and all(find_wb(dtext, x) >= 0 for x in l.split(': '))):
                    R.err('f', where, name, 'label %r is not in the diagram markup' % l)
        joined = ' \n '.join(labs)
        for r in src.cfg.get('diagram_required', default_required)(src, n):
            if find_wb(joined, r) < 0:
                R.err('f', where, name, 'source label %r is not a label of the Mermaid block' % r[:80])
        model = src.cfg.get('diagram_model', default_model)(src, sid, n)
        for msg in compare_diagram(mermaid_parse(body), model):
            R.err('f', where, name, msg)
        check_place(src, idx, md, R, 'f', n, line, where, name)


def default_required(src, n):
    """labels of a source diagram that must be Mermaid labels: node / zone / axis texts"""
    out = []
    for c in ('diagram-trace-node', 'bucket-label', 'plane-zone-label', 'qc-title', 'ctrl-grid-label'):
        out += [x.T() for x in n.by_class(c)]
    for x in n.by_class('diagram-node'):
        sp = [k for k in x.by_tag('span') if not k.has('diagram-node-num')]
        out.append(sp[0].T() if sp else x.T())
    for x in n.by_class('signal-item'):
        d = [k for k in x.kids() if not k.has('box')]
        if d:
            lab = N('x')
            lab.c = [k for k in d[0].c if not (isinstance(k, N) and k.has('sig-label'))]
            out.append(lab.T())
    for x in n.by_tag('text'):
        out.append(x.T())
    return [o for o in out if o]


# ---- e
def check_calculators(src, idx, md, R):
    import arch_calc
    arch_calc.check(src, idx, md, R)


# ---- links: every link text points to the target it has in the source
LINK_RX = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')


def src_links(src, idx):
    """[(link text, target)] of the section, in document order"""
    return [(a.T(), a.a['href']) for sid in src.sections[idx][1] if sid != 'CERT' and sid not in src.quiz
            for a in src.screen[sid].by_tag('a') if (a.a.get('href') or '').startswith('http') and not src.cfg['skip'](a)]


def md_links(md):
    return [(md_plain(m.group(1)), m.group(2), u.line) for u in md.units if u.kind not in ('code', 'comment', 'blank')
            for m in LINK_RX.finditer(u.raw)]


def check_links(src, idx, md, R):
    from collections import Counter
    want, got = src_links(src, idx), md_links(md)
    target = {}
    for t, h in want:
        target.setdefault(t, set()).add(h)
    cw, cg = Counter(want), Counter((t, h) for t, h, _ in got)
    for (t, h), n in cw.items():
        if cg[(t, h)] < n:
            R.err('b', md.name, 'link %r -> %s' % (t, h), 'source link missing (the text must point to this target; %d in the file, %d in the source)' % (cg[(t, h)], n))
    seen = Counter()
    for t, h, line in got:
        seen[(t, h)] += 1
        if (t, h) not in cw:
            R.err('i', '%s:%d' % (md.name, line), 'link %r -> %s' % (t, h),
                  'in the source this text points to %s' % ', '.join(sorted(target[t])) if t in target else 'not a link of the source section')
        elif seen[(t, h)] > cw[(t, h)]:
            R.err('i', '%s:%d' % (md.name, line), 'link %r -> %s' % (t, h), 'written more often than in the source (%d)' % cw[(t, h)])


# ---- i
def pieces(md, body):
    """split a Markdown line at markup boundaries: editor notes, <br/>, table cells are handled by the caller"""
    out = []
    for part in md.strip_notes(body, '\x02').split('\x02'):
        for p in part.split('<br/>'):
            p = md_plain(p)
            if p and re.search(r'\w', p):
                out.append(p)
    return out


ENUM_RX = re.compile(r'^(?:[A-Za-z]|\d{1,2})[.:)]?$')


def reverse_ok(src, corpus, piece):
    def has(x):
        if not x or not re.search(r'\w', x):
            return True
        if find_wb(corpus, x) >= 0 or find_wb(src.js_text, x) >= 0 or find_wb(src.js_text2, x) >= 0:
            return True
        return any(rx.fullmatch(x) for rx in src.tmpl)

    def has_loose(x):
        if has(x):
            return True
        y = re.sub(r'^[:,;]\s+', '', x)
        if y != x and has(y):
            return True
        y = re.sub(r'^(?:\d{1,2}\.|[-•])\s+', '', y)
        if has(y):
            return True
        if ENUM_RX.match(y) and has(re.sub(r'[.:)]$', '', y)):
            return True
        return False
    if has_loose(piece):
        return True
    # split at emphasis-free glue the generators add: " · " between labels, then sentence by sentence
    for sub in piece.split(' · '):
        if has_loose(sub):
            continue
        for sent in sentences(sub):
            if not has_loose(sent):
                return False
    return True


def emphasis_split(md, body):
    """pieces of a line split at bold/italic boundaries as well"""
    out = []
    for part in md.strip_notes(body, '\x02').split('\x02'):
        for p in part.split('<br/>'):
            p = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'\1', p)
            for q in re.split(r'\*\*|(?<!\\)\*|`', p):
                q = md_plain(q)
                if q and re.search(r'\w', q):
                    out.append(q)
    return out


def check_reverse(src, idx, md, R):
    corpus = src.section_corpus(idx)
    hrefs = {a.a.get('href') for sid in src.sections[idx][1] if sid != 'CERT' for a in src.screen[sid].by_tag('a')}
    check_links(src, idx, md, R)
    in_calc = False
    n = 0
    for u in md.units:
        if u.kind == 'comment':
            if u.raw == CALC_OPEN:
                in_calc = True
            elif u.raw == CALC_CLOSE:
                in_calc = False
            elif u.raw != DIAGRAM_MARK:
                R.err('i', '%s:%d' % (md.name, u.line), u.raw[:60], 'unknown HTML comment')
            continue
        if in_calc or u.kind in ('blank', 'qblank', 'sep'):
            continue
        if (md.name, u.line) in R.computed:
            continue                    # values computed by the module script, verified by (d) against a node run
        if u.kind == 'code':
            continue                    # (f) and (g)
        if u.line <= 3 and (u.raw == '# ' + src.sections[idx][0] or u.raw == 'Source: ' + src.meta['page']):
            continue
        bodies = u.cells if u.kind == 'tr' else [md.body(u)]
        for url in re.findall(r'\]\((https?://[^)\s]+)\)', u.raw):
            if url not in hrefs:
                R.err('i', '%s:%d' % (md.name, u.line), 'link %s' % url, 'not a link of the source section')
        for b in bodies:
            for piece in pieces(md, b):
                n += 1
                if reverse_ok(src, corpus, piece):
                    continue
                bad = [q for q in emphasis_split(md, b) if not reverse_ok(src, corpus, q)]
                # the line as a whole is not source text: accept it only if every emphasis-delimited part is
                if bad or not emphasis_split(md, b):
                    for q in (bad or [piece]):
                        R.err('i', '%s:%d' % (md.name, u.line), repr(q[:100]), 'not in the source section (case- and punctuation-sensitive)')
                    break
    R.note('%s: %d Markdown fragments checked against the source' % (md.name, n))


def check_structure(md, R):
    """things that change what a reader sees without changing the words: HTML comments, raw HTML, link reference
    definitions, lines that render as an indented code block, indented tables"""
    for line, c in md.hidden:
        R.err('i', '%s:%d' % (md.name, line), 'HTML comment %r' % c[:50], 'a comment hides its content from the reader; only the converter markers are allowed, each on its own line')
    fence, inlist = False, False
    offset, conts = 0, 0            # text column of the last list item, continuation paragraphs it already has
    blank = False
    for k, ln in enumerate(md.lines):
        where = '%s:%d' % (md.name, k + 1)
        if FENCE_RX.match(ln):
            fence = not fence
            if re.match(r'\s', ln):
                R.err('i', where, 'code fence', 'indented fence')
            continue
        if fence:
            continue
        if not ln.strip():
            blank = True
            continue
        body = re.sub(r'^(>\s?)+', '', ln)
        ind = len(body) - len(body.lstrip(' '))
        mli = re.match(r'(\s*)((?:-|\d+\.) )', body)
        if body.startswith('\t') or (ind >= 4 and not inlist):
            R.err('c' if body.lstrip().startswith('|') else 'i', where, repr(ln[:50]), 'indented four or more spaces outside a list: it renders as a code block')
        elif body.lstrip().startswith('|') and ind:
            R.err('c', where, repr(ln[:50]), 'indented table line')
        elif ind and not mli and inlist:
            # an indented paragraph belongs to the list item above it: one per item, aligned with the item's text
            if blank:
                conts += 1
            if ind != offset or conts > 1:
                R.err('i', where, repr(ln[:50]), 'indented %d spaces under a list item whose text starts at column %d%s: it is drawn into that item (or renders as code)'
                      % (ind, offset, ', which already has a paragraph of its own' if conts > 1 else ''))
        if mli:
            offset, conts = len(mli.group(0)), 0
        inlist = bool(mli) or (inlist and ind >= 2)
        blank = False
        code = re.sub(r'`[^`]*`', '', body)
        for m in re.finditer(r'<(?!br/>)[A-Za-z/!?][^>\n]*>?', code):
            if ln.strip() not in (DIAGRAM_MARK, CALC_OPEN, CALC_CLOSE):
                R.err('i', where, 'raw HTML %r' % m.group(0)[:40], 'only <br/> is allowed outside code')
        if re.match(r'\s*\[[^\]]+\]:\s', body):
            R.err('i', where, repr(ln[:50]), 'link reference definition (renders as nothing)')


def check_misc(src, idx, md, R):
    check_structure(md, R)
    label, ids = src.sections[idx]
    for sid in ids:
        if sid in src.quiz and QUIZ_LINE not in md.text:
            R.err('a', md.name, 'module quiz', 'the line %r is missing' % QUIZ_LINE)
    for pat, why in src.cfg.get('forbidden', []) + FORBID_ALL:
        if re.search(pat, md.text):
            R.err('i', md.name, repr(pat), why)


# ------------------------------------------------------------------ per-module configuration
def _none(n):
    return False


def _diag_common(n):
    return n.has('arch-diagram') or n.has('diagram-quadrant') or n.has('plane-grid')


def _m1_skip(n):
    return n.a.get('id') in ('s23-cost', 's23-lat')          # empty readouts, filled by the script (calculator, check e)


def _m1_float(n):
    """option lists repeated in every row of a matching exercise; the calculator box"""
    return n.tag == 'select' or n.has('assign-opt') or n.has('bucket-cols3') or (n.tag == 'div' and n.p is not None and bool([k for k in n.kids() if k.tag == 'label' and k.by_tag('select')]))


def _m2_skip(n):
    return n.tag == 'p' and n.T().startswith('Module 3 covers ')                  # next-module teaser


def _m2_diag(n):
    """S16 experiment-design plane: the flex box holding the vertical axis label and the rows of drop zones"""
    return _diag_common(n) or (n.tag == 'div' and 'display:flex' in n.a.get('style', '') and bool(n.by_class('b-zone')))


def _m2_float(n):
    """horizontal axis labels of the S16 plane (written under the diagram) and the calculator box"""
    return (n.tag == 'div' and 'grid-template-columns:110px' in n.a.get('style', '')) or n.has('calc-controls') or n.has('calc-readouts')


def _m2_model(src, sid, n):
    """S16 plane: one grid row per confidence level (row head + its zones, left to right), rows stacked"""
    if not n.by_class('b-zone'):
        return default_model(src, sid, n)
    rows = n.all(lambda x: x.tag == 'div' and 'grid-template-columns' in x.a.get('style', ''))
    return dict(kind='flow', dirs=('TB', 'TD'), nodes=[], edges=[],
                groups=[(r.kids()[0].T(), ('LR',), [c.T() for c in r.kids()[1:]]) for r in rows])


def _m2_req(src, n):
    if n.by_class('b-zone'):
        return [b for b, _ in src.blocks(n, everything=True) if not b.startswith('↑')]
    return default_required(src, n)


def _m3_skip(n):
    return (n.tag == 'h3' and n.T() == 'What comes next') or (n.tag == 'p' and n.T().startswith('The next module shifts '))


def _m4_skip(n):
    return n.has('finish-banner') and n.T().startswith('The next module ')      # next-module teaser


def _m4_ctx(n):
    """axis labels of the S13 plane are siblings of the grid"""
    if not n.has('plane-grid'):
        return []
    out = []
    for k in n.p.kids():
        if k.tag == 'div' and 'font-size' in k.a.get('style', '') and not k.cls():
            out += [re.sub(r'^[←↑↓→]\s*|\s*[←↑↓→]$', '', x.strip()) for x in re.split(r'/', k.T()) for x in ([x] if not k.kids() else [])]
            out += [re.sub(r'^[←↑↓→]\s*|\s*[←↑↓→]$', '', c.T()) for c in k.kids()]
    return out


def _m4_req(src, n):
    return default_required(src, n) + _m4_ctx(n)


MODCFG = {
    'claude-platform-solution-design': dict(skip=_m1_skip, diagram=_diag_common, float=_m1_float, readme_intro=0, screen_headings=True),
    'enterprise-integration-production': dict(skip=_m2_skip, diagram=_m2_diag, diagram_required=_m2_req, diagram_model=_m2_model, float=_m2_float,
                                              forbidden=[(r'Module 3 covers', 'next-module teaser (STYLE: no teasers)')]),
    'responsible-ai-safety-risk-for-architects': dict(skip=_m3_skip, diagram=_diag_common, float=lambda n: n.has('ctrl-grid'), grid=lambda n: n.has('ctrl-grid'),
                                                      forbidden=[(r'What comes next|The next module shifts', 'next-module teaser (STYLE: no teasers)')]),
    'stakeholder-engagement-lifecycle-gtm': dict(skip=_m4_skip, diagram=_diag_common, diagram_context=_m4_ctx, diagram_required=_m4_req,
                                                 forbidden=[(r'The next module covers', 'next-module teaser (STYLE: no teasers)')]),
    'developer-productivity-enablement': dict(skip=_none, diagram=_diag_common),
}
FORBID_ALL = [(r'Congratulations! You have successfully completed', 'completion screen (STYLE: no certificate/badge pages)'),
              (r'\bM[1-5]\b.{0,6}Claude Platform & Solution Design', 'M1-M5 curriculum cards of the completion screen')]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    if not args or args[0] not in SLUGS:
        print(__doc__)
        sys.exit(2)
    slug, folder = args[0], args[1] if len(args) > 1 else SLUGS[args[0]]
    R = check(slug, folder)
    if '-v' in sys.argv:
        for t in R.info:
            print('  ' + t)
    for e in R.errors:
        print(e)
    print('%s: %s (%d failure%s)' % (slug, 'OK' if not R.errors else 'FAIL', len(R.errors), '' if len(R.errors) == 1 else 's'))
    sys.exit(1 if R.errors else 0)


if __name__ == '__main__':
    main()
