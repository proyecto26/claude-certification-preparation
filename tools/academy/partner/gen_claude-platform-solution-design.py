#!/usr/bin/env python3
"""Generate the Markdown lesson files for claude-platform-solution-design from the saved module page."""
import sys, re, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from m1dom import parse, N
import check_arch as CA, arch_calc

SLUG = 'claude-platform-solution-design'
OUT = './Claude_Academy/architect-professional-01-' + SLUG
html = open(f'{HERE}/{SLUG}.html', encoding='utf8').read()
meta = json.load(open(f'{HERE}/{SLUG}.meta.json'))
URL = meta['page']
root = parse(html)
main = root.find('main')
SEC = {s.get('id'): s for s in main.els() if s.name == 'section'}

# ---------- inline script strings ----------
scripts = [s.text() for s in root.find_all('script')]
js = max(scripts, key=len)


def js_strings(js):
    i = 0; out = []
    while i < len(js):
        c = js[i]
        if js.startswith('//', i) and (i == 0 or js[i-1] != ':'):
            i = js.find('\n', i); continue
        if js.startswith('/*', i):
            i = js.find('*/', i) + 2; continue
        if c in '\'"`':
            j = i + 1; buf = []
            while js[j] != c:
                if js[j] == '\\': buf.append(js[j+1]); j += 2
                else: buf.append(js[j]); j += 1
            out.append(''.join(buf)); i = j + 1; continue
        i += 1
    return out


JS = js_strings(js)


def S(prefix, nth=0):
    """the script string literal starting with `prefix` (verbatim)"""
    hits = [s for s in JS if s.startswith(prefix)]
    assert hits, prefix
    return hits[nth]


def fb(s, **sub):
    """feedback HTML string -> Markdown"""
    for k, v in sub.items():
        s = s.replace('${' + k + '}', str(v))
    assert '${' not in s, s
    s = re.sub(r'<strong>(.*?)</strong>', r'**\1**', s)
    assert '<' not in s, s
    return s


# ---------- helpers ----------
def ws(t):
    return re.sub(r'\s+', ' ', t)


def inline(n, br='<br/>'):
    """inline Markdown for the children of n"""
    out = []
    for k in n.kids:
        if not isinstance(k, N):
            out.append(ws(k)); continue
        if k.name == 'br':
            out.append('\x00'); continue
        if k.name in ('input', 'textarea', 'select', 'button'):
            continue
        t = inline(k, br)
        if k.name in ('strong', 'b'):
            out.append(wrap(t, '**'))
        elif k.name in ('em', 'i'):
            out.append(wrap(t, '*'))
        elif k.name == 'code':
            out.append('`' + k.text() + '`')
        else:
            out.append(t)
    s = ''.join(out)
    s = re.sub(r' *\x00 *', '\x00', s)
    s = re.sub(r'\x00+', lambda m: '\x01' if len(m.group(0)) > 1 else '\x00', s)
    return ws(s).strip().replace('\x00', br).replace('\x01', br + br)


def wrap(t, mark):
    m = re.match(r'^(\s*)(.*?)(\s*)$', t, re.S)
    if not m.group(2): return t
    return f'{m.group(1)}{mark}{m.group(2)}{mark}{m.group(3)}'


def para(n):
    """paragraph(s) for a <p>; a double <br> splits paragraphs"""
    s = inline(n, br='\x02')
    parts = [p.strip() for p in s.split('\x02\x02')]
    return [p.replace('\x02', '  \n') for p in parts if p]


def cell(n):
    """table cell: inline content, block children joined with <br/>"""
    blocks = [k for k in n.els() if k.name in ('p', 'ul', 'ol', 'div')]
    if not blocks:
        return inline(n).replace('|', '\\|')
    parts = []
    for k in n.kids:
        if isinstance(k, N) and k.name in ('ul', 'ol'):
            for i, li in enumerate(k.els()):
                parts.append(('• ' if k.name == 'ul' else f'{i+1}. ') + inline(li))
        elif isinstance(k, N):
            parts.append(inline(k))
        elif k.strip():
            parts.append(ws(k).strip())
    return '<br/>'.join(p for p in parts if p).replace('|', '\\|')


def table(t):
    rows = []
    for tr in t.find_all('tr'):
        cs = [c for c in tr.els() if c.name in ('td', 'th')]
        if len(cs) == 1 and cs[0].get('colspan'):
            rows.append(['**' + cell(cs[0]) + '**'] + [''] * (int(cs[0].get('colspan')) - 1))
        else:
            rows.append([cell(c) for c in cs])
    head, body = rows[0], rows[1:]
    out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
    for r in body:
        assert len(r) == len(head), (head, r)
        out.append('| ' + ' | '.join(r) + ' |')
    return ['\n'.join(out)]


def mdtable(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(x.replace('|', '\\|') for x in r) + ' |')
    return '\n'.join(out)


def lst(l, indent=''):
    lines = []
    for i, li in enumerate(l.els()):
        assert li.name == 'li'
        mark = '-' if l.name == 'ul' else f'{i+1}.'
        sub = [k for k in li.els() if k.name in ('ul', 'ol')]
        if li.find('span', 'lo-num'):
            num = li.find('span', 'lo-num'); li.kids.remove(num)
            mark = num.text().strip() + '.'
        for s_ in sub: li.kids.remove(s_)
        lines.append(f'{indent}{mark} {inline(li)}')
        for s_ in sub:
            lines += lst(s_, indent + '   ')
    return lines


def quote(blocks):
    lines = []
    for i, b in enumerate(blocks):
        if i: lines.append('>')
        lines += ['> ' + l if l else '>' for l in b.split('\n')]
    return '\n'.join(lines)


def blocks_of(n):
    """generic blocks for the element children of n"""
    out = []
    for c in n.kids:
        if not isinstance(c, N):
            if c.strip(): out.append(ws(c).strip())
            continue
        out += block(c)
    return out


def labelled_box(n, label_cls):
    lab = n.find('div', label_cls)
    out = []
    if lab is not None:
        out.append(f'**{inline(lab)}**')
    for c in n.els():
        if c is lab: continue
        out += block(c)
    return [quote(out)]


def details(d, level):
    sm = d.find('summary')
    out = [f'{level} {inline(sm)}' if level.startswith('#') else f'**{inline(sm)}**']
    for c in d.kids:
        if c is sm: continue
        if isinstance(c, N):
            if c.name == 'div' and not c.find('p') and not c.find('ul') and not c.find('table'):
                t = inline(c)
                if t: out.append(t)
            else:
                out += block(c)
        elif c.strip():
            out.append(ws(c).strip())
    return out


CTX = {}


def block(c):
    sid = CTX.get('sid')
    cls = c.cls()
    name = c.name
    if name == 'p':
        return para(c)
    if name in ('h1', 'h2') and 'screen-title' in cls:
        return [f'### {inline(c)}']
    if name in ('h2', 'h3') and 'section-h' in cls:
        return [f'#### {inline(c)}']
    if name == 'h4':
        return [f'**{inline(c)}**']
    if name in ('ul', 'ol'):
        return ['\n'.join(lst(c))]
    if name == 'table' and 'dtable' in cls:
        return table(c)
    if name == 'blockquote':
        return [quote([inline(c)])]
    if name == 'details':
        if 'table-reveal' in cls or 'exrow' in cls or 'clickdown' in cls:
            return details(c, '#####')
        return [quote(details(c, 'b'))]
    if name == 'div':
        if 'screen-meta' in cls:
            return []
        if 'callout' in cls:
            return labelled_box(c, 'callout-label')
        if 'scenario' in cls:
            return labelled_box(c, 'scenario-label')
        if 'ccr-box' in cls:
            return labelled_box(c, 'ccr-label')
        if 'decision-grid' in cls:
            out = []
            for d in c.find_all('div', 'decision-card'):
                out.append(f"**{inline(d.find('div','dc-num'))}. {inline(d.find('div','dc-title'))}**")
                out += para(d.find('p'))
            return out
        if 'tabs' in cls:
            out = ['*(Tabs; each panel is written out below.)*']
            for b in c.find_all('button', 'tab-btn'):
                p = [x for x in c.find_all('div', 'tab-panel') if x.get('data-tab') == b.get('data-tab')]
                assert len(p) == 1
                out.append(f'##### {inline(b)}')
                out += blocks_of(p[0])
            return out
        if 'layer-cards' in cls:
            out = []
            for d in c.find_all('div', 'layer-card'):
                out.append(f"**{inline(d.find('div','layer-card-h'))}**")
                for x in d.els():
                    if not x.has('layer-card-h'): out += block(x)
            return out
        if 'flip-grid' in cls:
            rows = []
            for d in c.find_all('div', 'flip-card'):
                rows.append([inline(d.find('div', 'flip-eyebrow')), '**' + inline(d.find('h4')) + '**',
                             ' '.join(sum((block(x) for x in d.find('div', 'flip-back').els()), []))])
            return ['*(Flip cards; front and back of each card.)*',
                    mdtable(['*(Front: label)*', '*(Front: title)*', '*(Back)*'], rows)]
        if 'panel' in cls:
            out = [f"**{inline(c.find('div','sub-h'))}**"]
            for x in c.els():
                if not x.has('sub-h'): out += block(x)
            return out
        if 'diagram-quadrant' in cls:
            return quadrant(c)
        if 'recap-item' in cls:
            out = [f"**{inline(c.find('div','rn'))}. {inline(c.find('h4'))}**"]
            for p in c.find_all('p'): out += para(p)
            return out
        if 'glossary-list' in cls:
            out = []
            for d in c.find_all('details', 'gloss-item'):
                ps = d.find_all('p'); assert len(ps) == 1
                out.append(f"- **{inline(d.find('summary'))}**: {inline(ps[0])}")
            return ['\n'.join(out)]
        if 'bucket-pool' in cls:
            return bucket(c)
        if 'bucket-cols3' in cls or 'btn-row' in cls or 'feedback-box' in cls:
            return []
        if 'arch-diagram' in cls:
            return arch(c)
        if 'honor-block' in cls:
            q = inline(c.find('div', 'honor-q'))
            ta = c.find('textarea')
            ph = ta.get('placeholder')
            return [f'**{q}** *(free-text answer box' + (f'; placeholder: "{ph}"' if ph else '') + ')*']
        if 'mcq-group' in cls:
            return mcq(c)
        cid = c.get('id') or ''
        if cid.startswith('S06-set') or cid == 'S25-set1':
            return match(c)
        if cid == 'S20-answer':
            return s20answer(c)
        if (c.get('style') or '').find('white-space:pre-wrap') >= 0:
            return ['```text\n' + c.text().strip('\n') + '\n```']
        if sid == 'S23' and c.find('select') is not None:
            return calc(c)
        if sid == 'CERT':
            return cert(c)
        if not cls or cls[0] in ('ex-body', 'cd-body'):
            return blocks_of(c)
    if name == 'table' and 'assign-table' in cls:
        return assign(c)
    raise SystemExit(f'unhandled {sid} {c.sig()}')


# ---------- interactive components ----------
def skip_msg(sid):
    for b in SEC[sid].find_all('button', 'skip-btn'):
        m = re.search(r"fb\.innerHTML='(.*)';", b.get('onclick') or '')
        if m: return fb(m.group(1))
    return None


def fb_list(items, sid):
    lines = ['*(Feedback)*', '']
    for label, text in items:
        lines.append(f'- *({label})* {text}')
    sk = skip_msg(sid)
    if sk: lines.append(f'- *(Skip for now)* {sk}')
    return '\n'.join(lines)


def bucket(pool):
    sid = CTX['sid']
    cols = [x for x in SEC[sid].find_all('div', 'bucket')]
    names = {b.get('id').split('-bucket-')[1]: inline(b.find('div', 'bucket-h')) for b in cols}
    chips = pool.find_all('div', 'bucket-chip')
    out = ['*(Buckets)* ' + ' · '.join(names.values())]
    out.append(mdtable(['*(Item)*', '*(Correct bucket)*'], [[inline(ch), names[ch.get('data-answer')]] for ch in chips]))
    n = len(chips)
    if sid == 'S04':
        items = [('All correct', fb(S('<strong>All eight in the right layer.'))),
                 ('6–7 correct', fb(S('<strong>${correct} of ${total} correct.</strong> The misses usually sit'), correct='N', total=n)),
                 ('5 or fewer correct', fb(S('<strong>${correct} of ${total} correct.</strong> Start over'), correct='N', total=n))]
    else:
        items = [('All correct', fb(S('<strong>Cleanly decomposed.</strong> Everything'))),
                 ('6–7 correct', fb(S('<strong>${correct} of ${total} correct.</strong> You got most'), correct='N', total=n)),
                 ('5 or fewer correct', fb(S('<strong>${correct} of ${total} correct.</strong> Work one item'), correct='N', total=n))]
    out.append(fb_list(items, sid))
    return out


def match(c):
    sid = CTX['sid']
    out = []
    rows = c.find_all('div', 'match-row')
    for x in c.els():
        if x.has('match-row'): break
        out += block(x)
    opts = None
    trs = []
    for r in rows:
        sel = r.find('select')
        o = [inline(op) for op in sel.find_all('option') if op.get('value') != '']
        if opts is None: opts = o
        assert o == opts
        ans = sel.get('data-answer'); assert ans in o
        item = inline(r.find('span'))
        ex = r.find('div', 's25-exemplar')
        if ex is not None:
            ph = r.find('input').get('placeholder')
            CTX['ph'] = ph
            trs.append([item, ans, inline(ex)])
        else:
            trs.append([item, ans])
    out.append('*(Options in each dropdown)* ' + ' · '.join(opts))
    if sid == 'S25':
        out.append(f'*(Each task also has a text box; placeholder: "{CTX["ph"]}")*')
        out.append(mdtable(['*(Task)*', '*(Correct technique)*', '*(Shown after a correct submit)*'], trs))
    else:
        out.append(mdtable(['*(Item)*', '*(Correct match)*'], trs))
    return out


def match_fb(sid):
    k = {'S06': ('<strong>Foundations are in place.', '<strong>Most of it holds.', '<strong>More than one set is off.'),
         'S25': ('<strong>You matched the technique', '<strong>At least one technique', '<strong>Start from the task')}[sid]
    if sid == 'S06':
        labels = ('All correct', 'Misses in one set', 'Misses in more than one set')
    else:
        labels = ('All correct', 'Any mismatch', None)
    items = [(l, fb(S(p))) for l, p in zip(labels, k) if l]
    # validation messages of submitMatch(): shown instead of feedback while the exercise is incomplete
    val = [('Submitted with an item unanswered', fb(S('Answer every item before submitting.')))]
    if sid == 'S25':
        val.append(('Submitted without a reason typed for every task', fb(S('Type a one-sentence reason for every task before submitting.'))))
    return fb_list(val + items, sid)


def assign(t):
    sid = CTX['sid']
    names = {}
    rows = []
    for tr in t.find_all('tr'):
        tds = [x for x in tr.els() if x.name == 'td']
        for b in tds[1].find_all('button'):
            names[b.get('data-owner')] = inline_btn(b)
        rows.append([inline(tds[0]), names[tr.get('data-answer')]])
    n = len(rows)
    out = ['*(Options for each step)* ' + ' · '.join(names.values())]
    out.append(mdtable(['*(Step)*', '*(Correct owner)*'], rows))
    items = [('All correct', fb(S('<strong>Cleanly decomposed.</strong> Every step'))),
             (f'3–{n-1} correct', fb(S('<strong>${correct} of ${total} correct.</strong> The misses cluster'), correct='N', total=n)),
             ('2 or fewer correct', fb(S('<strong>${correct} of ${total} correct.</strong> Re-read the decomposition'), correct='N', total=n))]
    out.append(fb_list(items, sid))
    return out


def inline_btn(b):
    return ws(b.text()).strip()


def mm(s):
    return '"' + s.replace('"', '#quot;') + '"'


def arch(c):
    sid = CTX['sid']
    flow = c.find('div', 'diagram-flow')
    static = c.has('diagram-static')
    rows = []        # list of lists of node ids, in vertical order
    nodes = []       # (id, label, correct, annot)
    side = []
    arrows_after = []  # number of arrows after each row
    cur_arrows = None
    for x in flow.els():
        if x.has('diagram-row') or x.has('diagram-side'):
            ids = []
            for nd in x.find_all(None, 'diagram-node'):
                num = nd.find('span', 'diagram-node-num')
                label = inline([s for s in nd.find_all('span') if not s.has('diagram-node-num')][0])
                nid = f'n{len(nodes)+1}'
                nodes.append([nid, (num.text().strip() if num else None), label, nd.get('data-correct'), None])
                ids.append(nid)
            if x.has('diagram-side'): side += ids
            else:
                rows.append(ids)
        elif x.has('diagram-arrow'):
            arrows_after.append((len(rows), 1))
        elif x.has('diagram-arrow-row'):
            arrows_after.append((len(rows), len(x.find_all('div', 'diagram-arrow'))))
        elif x.has('diagram-annot'):
            sub = x.find('div')
            x.kids.remove(sub)
            nodes[-1][4] = (inline(x), inline(sub))
        else:
            raise SystemExit('arch? ' + x.sig())
    lines = ['flowchart TD']
    for nid, num, label, corr, annot in nodes:
        lines.append(f'    {nid}[{mm((num + ". " if num else "") + label)}]')
    for after, cnt in arrows_after:
        a, b = rows[after-1], rows[after]
        if len(a) == 1:
            for y in b[:max(cnt, 1)] if len(b) > 1 else b: lines.append(f'    {a[0]} --> {y}')
        elif len(b) == 1:
            for y in a: lines.append(f'    {y} --> {b[0]}')
        else:
            assert len(a) == len(b) == cnt
            for y, z in zip(a, b): lines.append(f'    {y} --> {z}')
    out = ['<!-- diagram from the module -->', '```mermaid\n' + '\n'.join(lines) + '\n```']
    if static:
        out.append(mdtable(['*(Component)*', '*(Annotation)*', '*(Detail)*'], [[n[2], n[4][0], n[4][1]] for n in nodes]))
        return out
    req = sum(1 for n in nodes if n[3] == 'true')
    out.append(mdtable(['*(#)*', '*(Component, with a checkbox)*', '*(Is selecting it correct?)*'],
                       [[n[1], n[2], '*(yes)*' if n[3] == 'true' else '*(no)*'] for n in nodes]))
    if sid == 'S15':
        items = [('Exactly the three correct components selected', fb(S('<strong>You found all three.'))),
                 ('Otherwise', fb(S('<strong>${selectedCorrect} of ${required} correct defects selected; ${selectedWrong} incorrect.</strong> ${cf.p}'),
                                  selectedCorrect='N', required=req, selectedWrong='M', **{'cf.p': S('The defect most often missed')}))]
    else:
        items = [('Exactly the three correct components selected', fb(S('<strong>You read the architecture cleanly.'))),
                 ('No correct selection, or two or more incorrect', fb(S('<strong>${selectedCorrect} of ${required} correct defects selected; ${selectedWrong} incorrect.</strong> Re-read'),
                                                                        selectedCorrect='N', required=req, selectedWrong='M')),
                 ('Otherwise', fb(S('<strong>${selectedCorrect} of ${required} correct defects selected; ${selectedWrong} incorrect.</strong> ${cf.p}'),
                                  selectedCorrect='N', required=req, selectedWrong='M', **{'cf.p': S('The one most learners miss')}))]
    out.append(fb_list(items, sid))
    return out


def quadrant(c):
    texts = [ws(t.text()).strip() for t in c.find_all('text')]
    assert texts == ['HIGH', 'LOW', 'LOW PREDICTABILITY', 'HIGH PREDICTABILITY', 'MODEL AUTONOMY'], texts
    cards = []
    for d in c.find_all('div', 'diagram-quadrant-card'):
        st = d.get('style')
        left = float(re.search(r'left:([\d.]+)%', st).group(1)); top = float(re.search(r'top:([\d.]+)%', st).group(1))
        title = d.find('div', 'qc-title'); d.kids.remove(title)
        cards.append((inline(title), inline(d), left, top))
    lines = ['quadrantChart', '    x-axis "LOW PREDICTABILITY" --> "HIGH PREDICTABILITY"',
             '    y-axis "MODEL AUTONOMY: LOW" --> "HIGH"']
    for t, d, left, top in cards:
        # card corner (left%, top%) -> approximate centre of the card in chart coordinates
        lines.append(f'    {t}: [{min(0.95, left/100 + 0.14):.2f}, {max(0.05, 1 - top/100 - 0.12):.2f}]')
    out = ['<!-- diagram from the module -->', '```mermaid\n' + '\n'.join(lines) + '\n```']
    out.append('\n'.join(f'- **{t}**: {d}' for t, d, _, _ in cards))
    return out


def mcq(c):
    sid = CTX['sid']
    out = []
    q = c.find('div', 'mcq-q')
    if q is not None: out.append(inline(q))
    opts = []
    for l in c.find_all('label', 'mcq-opt'):
        opts.append((l.find('input').get('value'), inline(l.find('span'))))
    out.append('\n'.join(f'- {t}' for _, t in opts))
    cid = c.get('id')
    if sid == 'S23':
        out.append('*(Correct answer: B.)*')
        items = [('Submitted with no answer selected', fb(S('Select an answer before submitting.'))),
                 ('B, correct', fb(S('<strong>Correct.</strong> You named')) + ' ' + fb(S('<strong>Right.</strong>'))),
                 ('A', fb(S('<strong>Review the rationale and try again.</strong> ')) + S('Call volume is a real input')),
                 ('C', fb(S('<strong>Review the rationale and try again.</strong> ')) + S('Once both readouts are green'))]
        out.append(fb_list(items, sid))
    elif sid == 'S30':
        data = S30[cid.replace('-q', 'q')]
        out.append(f"*(Correct answer: {data['ans']}.)*")
        lines = ['*(Rationale for each option, shown once all five scenarios are answered correctly)*', '']
        for letter, text in data['fb'].items():
            lines.append(f"- *({'Correct' if letter == data['ans'] else 'Incorrect'}, {letter})* {text}")
        out.append('\n'.join(lines))
    elif sid == 'S31':
        out.append('*(Correct answer: Option D.)*')
        lines = ['*(Rationale for each option, shown after the correct answer is submitted)*', '']
        for letter in 'ABCD':
            lines.append(f"- *(Option {letter}{', correct' if letter == 'D' else ''})* {fb(S31[letter])}")
        out.append('\n'.join(lines))
        items = [('Submitted with no option selected', fb(S('Select an option before submitting.'))),
                 ('D, correct', fb(S('<strong>Correct, Option D.'))),
                 ('A, B or C', fb(S('<strong>This option fails on one decision.')))]
        out.append(fb_list(items, sid))
    return out


def js_obj(name):
    """evaluate a const object literal from the module script with node"""
    import subprocess
    i = js.index(f'const {name} = {{'); j = js.index('\n};', i) + 3
    code = js[i:j] + f'\nprocess.stdout.write(JSON.stringify({name}));'
    return json.loads(subprocess.run(['node', '-e', code], capture_output=True, text=True, check=True).stdout)


S30 = js_obj('S30_DATA')
S31 = js_obj('S31_FB')
for v in list(S31.values()) + [t for d in S30.values() for t in d['fb'].values()]:
    assert any(v == s for s in JS), v[:40]


def s20answer(c):
    inner = [x for x in c.els()]
    out = ['**Reveal the model answer**']
    out += blocks_of(inner[0])
    out = [quote(out)]
    out.append(f'**{inline(inner[1])}** *(self-assessment buttons)*')
    lines = []
    for b, key in zip(c.find_all('button'), ('<strong>Strong design.', '<strong>Close.', '<strong>Match each choice')):
        lines.append(f'- **{inline_btn(b)}**: {fb(S(key))}')
    sk = skip_msg('S20')
    lines.append(f'- *(Skip for now)* {sk}')
    out.append('\n'.join(lines))
    return out


def calc(c):
    """the calculator box: complete write-up (controls, script logic, formulas, results) from arch_calc, then the
    explanatory paragraph(s) of the box"""
    out = arch_calc.writeup(CA.Source.get(SLUG))
    for p in c.find_all('p'): out += para(p)
    return out


def cert(c):
    if c.find('span') is not None and c.find('span').get('id') == 'certCount':
        return [f'*(Counter: "N of {len(CHECKPOINTS)} checkpoints passed".)*']
    rows = [x for x in c.els() if (x.get('id') or '').startswith('cert-row-')]
    if rows:
        tr = []
        for r in rows:
            ps = r.find_all('p')
            badge = inline(r.els()[0])
            status = [x for x in r.els() if x.name == 'span']
            tr.append([badge, inline(ps[0]), inline(ps[1]), inline(status[0]) if status else ''])
        return [mdtable(['Module', 'Title', 'Covers', 'Status'], tr)]
    return []


CHECKPOINTS = re.search(r"const CHECKPOINTS = \[(.*?)\];", js).group(1).replace("'", '').split(',')

# ---------- sections / screens from the script ----------
SECTIONS = [(m.group(1), m.group(2).split("','")) for m in re.finditer(r"\{id:'\w+',\s*label:'([^']*)',\s*screens:\['([^\]]*)'\]\}", js)]
SCREENS = {m.group(1): m.group(2) for m in re.finditer(r"\{id:'(\w+)',section:\d+,title:'([^']*)'\}", js)}
assert len(SECTIONS) == 12 and len(SCREENS) == 34 and set(SCREENS) == set(SEC), (len(SECTIONS), len(SCREENS))


def slugify(s):
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and'))).strip('-')


def tips(sec):
    seen = {}
    for t in sec.find_all('span', 'term'):
        tip = t.get('data-tip')
        if tip: seen.setdefault(ws(t.text()).strip(), tip)
    if not seen: return []
    return ['*(Hover definitions on highlighted terms in this screen.)*\n\n' + '\n'.join(f'- **{k}**: {v}' for k, v in seen.items())]


def screen(sid):
    sec = SEC[sid]
    CTX['sid'] = sid
    out = [f'## {SCREENS[sid]}']
    metael = sec.find('div', 'screen-meta')
    spans = [ws(s.text()).strip() for s in metael.els()]
    if spans:
        out.append('*' + ' · '.join(x for x in spans if x != '·') + '*')
    else:
        out.append('*' + ws(metael.text()).strip() + '*')
    tp = tips(sec)
    for c in sec.els():
        out += block(c)
        if sid in ('S06', 'S25') and c.has('feedback-box'):
            out.append(match_fb(sid))
        if sid == 'S30' and c.has('feedback-box'):
            out.append(fb_list([('Submitted before all five scenarios are answered', fb(S('Answer all five scenarios before submitting.'))),
                                ('All five correct', fb(S('<strong>All five hold.'))),
                                ('Otherwise', fb(S('<strong>At least one pairing is off.')))], sid))
    out += tp
    return out


def main_():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.md'): os.remove(os.path.join(OUT, f))
    index = []
    for i, (label, sids) in enumerate(SECTIONS, 1):
        fn = f'{i:02d}-{slugify(label)}.md'
        out = [f'# {label}', f'> Source: {URL}']
        for sid in sids:
            if sid == 'CERT':
                out.append('*(Module complete screen: not included.)*')   # certificate / badge page (STYLE: skipped)
                continue
            out += screen(sid)
        text = '\n\n'.join(out) + '\n'
        open(os.path.join(OUT, fn), 'w', encoding='utf8').write(text)
        index.append((label, fn, [SCREENS[s] for s in sids]))
    splash = root.find('div', 'splash-card')
    title = inline(splash.find('h1'))
    readme = [f'# {title}', inline(splash.find('p', 'splash-eyebrow')), inline(splash.find('p', 'splash-sub')),
              inline(splash.find('p', 'splash-meta')),
              f'> Source: {URL}', '*(Partner Academy, Claude Certified Architect – Professional prep)*',
              '\n'.join(f'{n}. [{l}]({fn}) — ' + '; '.join(scr) for n, (l, fn, scr) in enumerate(index, 1))]
    open(os.path.join(OUT, 'README.md'), 'w', encoding='utf8').write('\n\n'.join(readme) + '\n')
    print('wrote', len(index) + 1, 'files to', OUT)


main_()
