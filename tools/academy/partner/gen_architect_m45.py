#!/usr/bin/env python3
"""Generate the Markdown lesson files for Architect - Professional modules 4 and 5
from the saved module pages. Usage: python3 -I gen_architect_m45.py"""
import re, os, json, subprocess
from html.parser import HTMLParser

A = 'tools/academy'
REPO = '.'
VOID = {'br', 'meta', 'input', 'img', 'hr', 'link'}
SKIP_TAGS = {'script', 'style', 'button', 'textarea', 'select'}


class N:
    def __init__(s, tag, attrs, parent=None):
        s.tag, s.a, s.c, s.p = tag, dict(attrs), [], parent

    def cls(s):
        return (s.a.get('class') or '').split()

    def has(s, c):
        return c in s.cls()

    def walk(s):
        for ch in s.c:
            if isinstance(ch, N):
                yield ch
                yield from ch.walk()

    def all(s, pred):
        return [n for n in s.walk() if pred(n)]

    def by_class(s, c):
        return s.all(lambda n: n.has(c))

    def by_tag(s, t):
        return s.all(lambda n: n.tag == t)

    def by_id(s, i):
        r = s.all(lambda n: n.a.get('id') == i)
        return r[0] if r else None

    def kids(s):
        return [c for c in s.c if isinstance(c, N)]


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.root = N('root', {})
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
    p = P()
    p.feed(h)
    return p.root


def wrap(inner, mark):
    m = re.match(r'(\s*)(.*?)(\s*)$', inner, re.S)
    if not m.group(2):
        return inner
    return m.group(1) + mark + m.group(2) + mark + m.group(3)


def inl(n, skip=()):
    if isinstance(n, str):
        return n
    if n.tag in SKIP_TAGS:
        return ''
    if any(c in skip for c in n.cls()):
        return ''
    if n.tag == 'br':
        return ' '
    inner = ''.join(inl(c, skip) for c in n.c)
    if n.has('pt-inline'):
        return wrap(inner, '**') + ' '
    if n.tag in ('strong', 'b'):
        return wrap(inner, '**')
    if n.tag == 'em':
        return wrap(inner, '*')
    if n.tag == 'a':
        return '[%s](%s)' % (inner.strip(), n.a.get('href', ''))
    return inner


def ws(t):
    return re.sub(r'\s+', ' ', t).strip()


def T(n, skip=()):
    return ws(inl(n, skip))


def table(n):
    rows = []
    for tr in n.by_tag('tr'):
        rows.append([T(c).replace('|', '\\|') for c in tr.kids() if c.tag in ('th', 'td')])
    out = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * len(rows[0])]
    out += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
    return '\n'.join(out)


def q(parts):
    """blockquote from a list of paragraphs"""
    return '\n>\n'.join('\n'.join('> ' + l for l in p.split('\n')) for p in parts if p)


def quote(n):
    parts = []
    for ch in n.c:
        if isinstance(ch, str):
            if ch.strip():
                parts.append(ws(ch))
        elif ch.tag in SKIP_TAGS:
            continue
        elif ch.has('callout-label') or ch.has('panel-title') or ch.has('scenario-label') or ch.has('pt-chip'):
            parts.append('**' + T(ch) + '**')
        elif ch.tag in ('strong', 'b'):
            parts.append(T(ch))
        elif ch.has('callout-row'):
            parts.append('\n'.join('- ' + T(i) for i in ch.by_class('callout-item')))
        elif ch.has('dialogue'):
            for line in ch.by_class('dialogue-line'):
                t = T(line)
                if 'italic' in line.a.get('style', ''):
                    t = '*' + t + '*'
                parts.append(t)
        else:
            t = T(ch)
            if t:
                parts.append(t)
    return q(parts)


def split_br(n):
    paras, cur = [], ''
    for ch in n.c:
        if isinstance(ch, N) and ch.tag == 'br':
            paras.append(cur)
            cur = ''
        else:
            cur += inl(ch)
    paras.append(cur)
    return [ws(p) for p in paras if p.strip()]


class Mod:
    def __init__(s, slug, folder, title):
        s.slug, s.folder, s.title = slug, folder, title
        s.html = open('%s/partner/%s.html' % (A, slug)).read()
        s.meta = json.load(open('%s/partner/%s.meta.json' % (A, slug)))
        s.url = s.meta['page']
        s.dom = parse(s.html)
        s.js = '\n'.join(re.findall(r'<script[^>]*>(.*?)</script>', s.html, flags=re.S))
        s.fbs = s.parse_fb()
        s.cp = {}

    def parse_fb(s):
        js, out = s.js, {}
        for m in re.finditer(r"\bfb\('(\w+)','(\w+)',\s*", js):
            i, args = m.end(), []
            while js[i] in "'`\"":
                qc, j, buf = js[i], i + 1, ''
                while js[j] != qc:
                    if js[j] == '\\':
                        buf += js[j + 1]
                        j += 2
                    else:
                        buf += js[j]
                        j += 1
                args.append(buf)
                i = j + 1
                m2 = re.match(r'\s*,\s*', js[i:])
                if not m2:
                    break
                i += m2.end()
            if args:
                out.setdefault(m.group(1), []).append((m.group(2), args))
        return out

    def fb(s, fid, idx, note):
        """one feedback message as blocks: an editor note, then the message as a blockquote"""
        cls, args = s.fbs[fid][idx]
        msg = args[-1].replace('${correct}', 'N')
        root = parse(msg)
        paras, cur, reveal, retry = [], '', [], False
        for ch in root.c:
            if isinstance(ch, N) and ch.tag == 'br':
                paras.append(cur)
                cur = ''
            elif isinstance(ch, N) and ch.tag == 'button':
                if 'Try again' in ''.join(x for x in ch.c if isinstance(x, str)):
                    retry = True
            elif isinstance(ch, N) and ch.has('honor-reveal'):
                reveal.append(T(ch))
            else:
                cur += inl(ch)
        paras.append(cur)
        paras = [ws(p) for p in paras if p.strip()]
        if len(args) == 2 and args[0]:
            paras[0] = '**' + args[0] + '** ' + paras[0]
        out = ['*(%s)*' % note, q(paras)]
        if retry:
            out.append('*(a "Try again" button under this message resets the checkpoint)*')
        for r in reveal:
            out += ['*(shown by "Click to reveal")*', q([r])]
        return out

    def teaser(s, n):
        return T(n).startswith('The next module ')

    def blk(s, n):
        if isinstance(n, str):
            t = ws(n)
            return [t] if t else []
        if n.tag in SKIP_TAGS:
            return []
        c = n.cls()
        if 'screen-eyebrow' in c:
            return ['*' + T(n) + '*']
        if 'screen-meta' in c:
            spans = [T(x) for x in n.kids()]
            return ['*' + (' · '.join(spans) if spans else T(n)) + '*']
        if 'screen-title' in c:
            return ['## ' + T(n)]
        if 'section-h' in c:
            return ['### ' + T(n)]
        if 'cp-area' in c:
            sec = n.p
            return s.cp[sec.a['id']](sec, n)
        if n.tag in ('ul', 'ol'):
            ordered = n.tag == 'ol' or 'objective-list' in c
            items = []
            for i, li in enumerate([k for k in n.kids() if k.tag == 'li']):
                items.append(('%d. ' % (i + 1) if ordered else '- ') + T(li, skip=('lo-num',)))
            return ['\n'.join(items)]
        if n.tag == 'table':
            return [table(n)]
        if n.tag == 'details' and 'table-reveal' in c:
            return ['**' + T(n.by_tag('summary')[0]) + '** *(expandable table)*', table(n.by_tag('table')[0])]
        if 'pt-callout' in c:
            return [q(['**' + T(n.by_class('pt-chip')[0]) + '**\n' + T(n.by_class('pt-text')[0])])]
        if 'callout' in c or 'panel' in c or 'scenario' in c:
            return [quote(n)]
        if 'glossary-list' in c:
            out = ['*(each term expands to its definition; all are written out)*']
            for g in n.by_class('gloss-item'):
                out += ['#### ' + T(g.by_tag('summary')[0]), T(g.by_tag('p')[0])]
            return out
        if 'recap-grid' in c:
            out = []
            for i, it in enumerate(n.by_class('recap-item')):
                rn = T(it.by_class('rn')[0])
                pad = ' ' * (len(rn) + 2)
                out.append('%s. **%s**\n\n%s%s' % (rn, T(it.by_tag('h4')[0]), pad, T(it.by_tag('p')[0])))
            return ['\n\n'.join(out)]
        if 'finish-banner' in c:
            if s.teaser(n):
                return []      # next-module teaser (STYLE rule 8)
            out = []
            for k in n.kids():
                out.append('**' + T(k) + '**' if k.tag == 'h2' else T(k))
            return out
        if n.tag == 'p' or 'lede' in c or 'body-text' in c:
            t = T(n)
            return [t] if t else []
        out = []
        for ch in n.c:
            out += s.blk(ch)
        return out

    def screen(s, sid):
        sec = s.dom.by_id(sid)
        if sid in s.quiz:
            return ['## ' + T(sec.by_class('screen-title')[0]), '*(Module quiz: not included.)*']
        if sid == 'CERT':
            return ['*(Module complete screen: not included.)*']   # certificate / badge page (STYLE: skipped)
        out = []
        for ch in sec.c:
            out += s.blk(ch)
        return out

    def cert(s, sec):
        out = ['*' + T(sec.by_class('screen-meta')[0]) + '*', '## ' + T(sec.by_class('screen-title')[0])]
        rows = []
        for k in sec.kids():
            if k.tag == 'p':
                out.append(T(k))
        for r in sec.all(lambda n: (n.a.get('id') or '').startswith('cert-row-')):
            badge = T(r.all(lambda n: (n.a.get('id') or '').startswith('cert-badge-'))[0])
            ps = r.by_tag('p')
            here = [T(x) for x in r.kids() if x.tag == 'span']
            rows.append('- %s **%s**<br/>%s%s' % (badge, T(ps[0]), T(ps[1]), ''.join('<br/>*' + h + '*' for h in here)))
        out.append('\n'.join(rows))
        return out

    def write(s):
        secs = re.search(r'const SECTIONS = \[(.*?)\];', s.js, re.S).group(1)
        labels = re.findall(r"label: '([^']+)'", secs)
        screens = re.findall(r"\{ id:'(\w+)', section:(\d+)", s.js)
        d = '%s/Claude_Academy/%s' % (REPO, s.folder)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if f.endswith('.md'):
                os.remove(os.path.join(d, f))
        files = []
        for i, lab in enumerate(labels):
            ids = [sid for sid, si in screens if int(si) == i and sid != 'CERT']
            if lab == 'Module Complete':
                ids = ['CERT']
            slug = re.sub(r'[^a-z0-9]+', '-', lab.lower()).strip('-')
            fn = '%02d-%s.md' % (i + 1, slug)
            blocks = ['# ' + lab, '> Source: ' + s.url]
            for sid in ids:
                blocks += s.screen(sid)
            open(os.path.join(d, fn), 'w').write('\n\n'.join(blocks) + '\n')
            files.append((lab, fn))
        splash = s.dom.by_class('splash-card')[0]
        intro = [T(splash.by_class('splash-eyebrow')[0]), T(splash.by_class('splash-sub')[0]), T(splash.by_class('splash-meta')[0]),
                 T(s.dom.by_id('S01').by_class('lede')[0])]
        assert s.title == T(splash.by_class('splash-title')[0]), (s.title, T(splash.by_class('splash-title')[0]))
        rd = ['# ' + s.title, '\n\n'.join(intro),
              '> Source: %s' % s.url, '*(Partner Academy, Claude Certified Architect – Professional prep)*',
              '## Lessons',
              '\n'.join('%d. [%s](%s)' % (i + 1, lab, fn) for i, (lab, fn) in enumerate(files))]
        open(os.path.join(d, 'README.md'), 'w').write('\n\n'.join(rd) + '\n')
        print(s.folder, [f for _, f in files])


def mmq(t):
    return t.replace('"', '#quot;')


def opts(n):
    """multiple-choice options as a list"""
    return '\n'.join('- **%s** %s' % (T(o.by_class('mc-opt-letter')[0]), T(o.by_class('mc-opt-label')[0]))
                     for o in n.by_class('mc-opt'))


def sel_opts(sel, indent=''):
    return '\n'.join(indent + '- ' + T(o) for o in sel.by_tag('option') if o.a.get('value', 'x') != '')


# ---------------------------------------------------------------- Module 5
m5 = Mod('developer-productivity-enablement', 'architect-professional-05-developer-productivity-enablement',
         'Team Enablement and Operational Productivity')
m5.quiz = {'S07'}
m5.skip = dict(re.findall(r"^\s*(S\d+): '([^']+)'", re.search(r'const SKIP_FB = \{(.*?)\};', m5.js, re.S).group(1), re.M))


def m5_s03(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    key = dict(re.findall(r"(s03sel\d):'(\w+)'", m5.js))
    for row in cp.by_class('scenario-select-row'):
        sel = row.by_tag('select')[0]
        right = [T(o) for o in sel.by_tag('option') if o.a.get('value') == key[sel.a['id']]][0]
        out.append('**%s** %s\n\n%s' % (T(row.by_class('snum')[0]), T(row.by_class('sdesc')[0]), sel_opts(sel)))
        out.append('*(correct mechanism: %s)*' % right)
    out += m5.fb('s03Fb', 0, 'feedback on "Check selections" when all four are correct')
    out += m5.fb('s03Fb', 1, 'feedback when two or three are correct; N is the number correct')
    out += m5.fb('s03Fb', 2, 'feedback when fewer than two are correct')
    out += ['*(feedback on "Skip for now")*', q(['**Skipped**\n' + m5.skip['S03']])]
    return out


def m5_s05(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    items = []
    for hb in cp.by_class('honor-block'):
        items.append('- **%s** *(text box: "%s")*' % (T(hb.by_class('honor-q')[0]), hb.by_tag('textarea')[0].a['placeholder']))
    out.append('\n'.join(items))
    out.append('*(model answer, shown by "Reveal model answer" once all four boxes are filled)*')
    out.append(q(split_br(cp.by_class('honor-reveal')[0])))
    out += m5.fb('s05Fb', 0, 'feedback on "Mark checklist complete"')
    out += ['*(feedback on "Skip for now")*', q(['**Skipped**\n' + m5.skip['S05']])]
    return out


m5.cp = {'S03': m5_s03, 'S05': m5_s05}
m5.write()

# ---------------------------------------------------------------- Module 4
m4 = Mod('stakeholder-engagement-lifecycle-gtm', 'architect-professional-04-stakeholder-engagement-lifecycle-gtm',
         'Stakeholder Engagement, Lifecycle & Go-to-Market')
m4.quiz = set()
m4.skip = dict(re.findall(r"^\s*(S\d+): '([^']+)'", re.search(r'const SKIP_MESSAGES = \{(.*?)\};', m4.js, re.S).group(1), re.M))


def m4_skip(sid):
    if sid in m4.skip:
        return ['*(feedback on "Skip")*', q([m4.skip[sid]])]
    return ['*("Skip" moves on to the next screen with no message)*']


def m4_s04(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    ad = cp.by_class('arch-diagram')[0]
    # CSS diagram: two labelled groups of boxes, no connectors in the markup -> subgraphs, invisible links only
    lines, groups = ['flowchart TB'], []
    for k in ad.kids():
        if k.has('bucket-label'):
            groups.append([T(k), []])
        else:
            groups[-1][1] += [T(x) for x in k.by_class('diagram-trace-node')]
    assert not ad.by_class('diagram-arrow')
    for gi, (lab, nodes) in enumerate(groups):
        lines.append('    subgraph g%d["%s"]' % (gi + 1, mmq(lab)))
        lines.append('        direction TB')
        ids = ['g%dn%d' % (gi + 1, j + 1) for j in range(len(nodes))]
        for i_, t in zip(ids, nodes):
            lines.append('        %s["%s"]' % (i_, mmq(t)))
        lines.append('        ' + ' ~~~ '.join(ids))
        lines.append('    end')
    lines.append('    ' + ' ~~~ '.join('g%d' % (gi + 1) for gi in range(len(groups))))
    out += ['<!-- diagram from the module -->', '```mermaid\n' + '\n'.join(lines) + '\n```']
    hs = cp.by_class('section-h')
    out += ['### ' + T(hs[0]), opts(cp.by_id('s04Part1')), '*(correct: D)*',
            '*(Part 2 appears once D is chosen in Part 1)*',
            '### ' + T(hs[1]), opts(cp.by_id('s04Part2')), '*(correct: D)*']
    out += m4.fb('s04Fb', 0, 'feedback on "Check answer" when Part 1 is A, B or C')
    out += m4.fb('s04Fb', 1, 'feedback when Part 1 is D and Part 2 is A, B or C')
    out += m4.fb('s04Fb', 2, 'feedback when Part 1 is D and Part 2 is D')
    out += m4_skip('S04')
    return out


def m4_s07(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    out.append(quote(cp.by_class('scenario')[0]))
    out.append(table(cp.by_tag('table')[0]))
    hs = cp.by_class('section-h')
    out += ['### ' + T(hs[0]), opts(cp.by_id('s07Part1')), '*(correct: A)*',
            '*(Part 2 appears once A is chosen in Part 1)*',
            '### ' + T(hs[1]), opts(cp.by_id('s07Part2')), '*(correct: C)*']
    out += m4.fb('s07Fb', 0, 'feedback on "Check answer" when Part 1 is B or C')
    out += m4.fb('s07Fb', 1, 'feedback when Part 1 is A and Part 2 is A, B or D')
    out += m4.fb('s07Fb', 2, 'feedback when Part 1 is A and Part 2 is C')
    out += m4_skip('S07')
    return out


def js_obj(js, name):
    src = re.search(r'const %s = \{.*?\n?\};' % name, js, re.S).group(0)
    r = subprocess.run(['node', '-e', src + ';console.log(JSON.stringify(%s))' % name], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def m4_s10(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    out.append('\n'.join('- ' + T(c) for c in cp.by_class('chip')))
    labels = {b.a['id'].split('-', 1)[1]: T(b.by_class('bucket-label')[0]) for b in cp.by_class('bucket')}
    out.append('*(the four buckets)*')
    out.append('\n'.join('- ' + v for v in labels.values()))
    key = js_obj(m4.js, 'S10_CORRECT')
    out.append('*(answer key from the page script: %s)*' % '; '.join(
        '%s: %s' % (lab, ', '.join(k for k, v in key.items() if v == b)) for b, lab in labels.items()))
    out += m4.fb('s10Fb', 0, 'feedback on "Check placements" when eight or nine are placed correctly')
    out += m4.fb('s10Fb', 1, 'feedback when five to seven are placed correctly')
    out += m4.fb('s10Fb', 2, 'feedback when fewer than five are placed correctly')
    out += m4_skip('S10')
    return out


def m4_s13(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    chips = {c.a['data-id']: T(c) for c in cp.by_class('chip')}
    out.append('\n'.join('- ' + v for v in chips.values()))
    axes = [k for k in cp.kids() if k.tag == 'div' and 'font-size' in k.a.get('style', '')]
    top = [T(x) for x in axes[0].kids()]
    z = {x.a['id'][4:]: T(x.by_class('plane-zone-label')[0]) for x in cp.by_class('plane-zone')}
    zl = list(z.values())
    # CSS plane: two axes, four drop zones (grid order: top-left, top-right, bottom-left, bottom-right)
    grid = cp.by_class('plane-grid')[0]
    assert [x.a['id'] for x in grid.kids()] == ['s13-handoff-intention', 's13-compliance-intention', 's13-handoff-evidence', 's13-compliance-evidence']
    assert top == ['← Handoff recipient', 'Compliance reviewer →'] and T(axes[1]) == '↑ Documents intention / Documents evidence ↓'
    out.append('*(the plane: a two-by-two grid of drop zones; the axis labels as written on the page are below the diagram)*')
    out += ['<!-- diagram from the module -->', '```mermaid\n' + '\n'.join([
        'quadrantChart',
        '    x-axis "Handoff recipient" --> "Compliance reviewer"',
        '    y-axis "Documents evidence" --> "Documents intention"',
        '    quadrant-1 "%s"' % zl[1], '    quadrant-2 "%s"' % zl[0],
        '    quadrant-3 "%s"' % zl[2], '    quadrant-4 "%s"' % zl[3]]) + '\n```']
    out.append('- ' + top[0] + '\n- ' + top[1])
    out.append(T(axes[1]))
    key = js_obj(m4.js, 'S13_CORRECT')
    out.append('*(answer key from the page script: %s)*' % '; '.join(
        '%s: %s' % (lab, ', '.join(chips[k] for k, v in key.items() if v == zid) or 'none') for zid, lab in z.items()))
    out += m4.fb('s13Fb', 0, 'feedback on "Check placements" when five or six are placed correctly')
    out += m4.fb('s13Fb', 1, 'feedback when four are placed correctly')
    out += m4.fb('s13Fb', 2, 'feedback when fewer than four are placed correctly')
    out += m4_skip('S13')
    return out


def m4_s16(sec, cp):
    out = [T(cp.by_class('cp-intro')[0])]
    forms = cp.by_class('calc-form')

    def form(f):
        return '\n'.join('- %s\n%s' % (T(r.by_class('calc-label')[0]), sel_opts(r.by_tag('select')[0], '  '))
                         for r in f.by_class('calc-row'))
    out.append(form(forms[0]))
    out.append('*(once all three variables are set, three answer selectors appear)*')
    out.append(form(forms[1]))
    out.append('*(result panel, shown only when all three answers match the decision model)*')
    res = cp.by_id('s16Result')
    out.append('\n'.join('- ' + T(r) for r in res.by_class('calc-result-row') if T(r)))
    tbl = js_obj(m4.js, 'S16_TABLE')
    names = {}
    for sid in ('s16Cloud', 's16Reg', 's16Perf'):
        for o in cp.by_id(sid).by_tag('option'):
            names[o.a.get('value')] = T(o)
    out.append('*(the decision model in the page script: six curated combinations; the last column is the rationale line of the result panel)*')
    rows = ['| *(Variables set)* | Recommended primary platform | Secondary platform | Required outcome fields for reuse | *(Rationale)* |', '|---|---|---|---|---|']
    for k, v in tbl.items():
        a, b, c = k.split('-')
        rows.append('| %s<br/>%s<br/>%s | %s | %s | %s | %s |' % (names[a], names[b], names[c], v['primary'], v['secondary'], v['fields'], v['rationale']))
    out.append('\n'.join(rows))
    disp = parse(tbl['aws-strict-compliance']['displayHtml'])
    out.append('*(for AWS, Strict, Compliance-sensitive the result panel shows this text instead of the row above)*')
    out.append(q([T(r) for r in disp.by_class('calc-result-row')]))
    out.append('*(any other combination is computed by the script from the single values below)*')
    out.append('\n'.join([
        '| Primary cloud platform | Recommended primary platform | Secondary platform |', '|---|---|---|',
        '| AWS | AWS Bedrock | Direct Anthropic API for non-regulated tasks |',
        '| GCP | GCP Vertex AI | Direct Anthropic API for non-regulated tasks |',
        '| Microsoft Foundry | Microsoft Foundry route (verify residency) | Direct Anthropic API for non-regulated tasks |',
        '| Direct (no cloud) | Direct Anthropic API | None required |']))
    out.append('\n'.join([
        '| Regulatory obligation level | Required outcome fields for reuse | *(Rationale)* |', '|---|---|---|',
        '| Strict | Control in place (auditable) + Measurement owner | Apply the decision matrix: governing criterion is residency (strict obligation). |',
        '| Moderate | Metric before + Metric after | Apply the decision matrix: governing criterion is procurement fit (moderate obligation). |',
        '| None | Metric before + Metric after | Apply the decision matrix: governing criterion is latency/cost preference (no obligation). |']))
    out += m4.fb('s16Fb', 0, 'feedback on "Check answer" when all three answers are right, for AWS, Strict, Compliance-sensitive')
    out += m4.fb('s16Fb', 1, 'feedback when all three answers are right, for any other combination')
    out += m4.fb('s16Fb', 2, 'feedback when two answers are right and the obligation level is Strict')
    out += m4.fb('s16Fb', 3, 'feedback when two answers are right and the obligation level is not Strict')
    out += m4.fb('s16Fb', 4, 'feedback when fewer than two answers are right, for Strict and Compliance-sensitive')
    out += m4.fb('s16Fb', 5, 'feedback when fewer than two answers are right, for any other combination')
    out += m4_skip('S16')
    return out


def m4_s17(sec, cp):
    out = [T(cp.by_class('cp-intro')[0]), quote(cp.by_class('scenario')[0])]
    for hb in cp.by_class('honor-block'):
        out.append('**' + T(hb.by_class('honor-q')[0]) + '**')
        out.append('*(text box: "%s")*' % hb.by_tag('textarea')[0].a['placeholder'])
        out.append('*(model answer, shown by "Reveal model answer")*')
        out.append(q([T(hb.by_class('honor-reveal')[0])]))
    out += m4.fb('s17Fb', 0, 'feedback on "Mark all decisions complete", enabled once all seven boxes are filled')
    return out


m4.cp = {'S04': m4_s04, 'S07': m4_s07, 'S10': m4_s10, 'S13': m4_s13, 'S16': m4_s16, 'S17': m4_s17}
m4.write()
