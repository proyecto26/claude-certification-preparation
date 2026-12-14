"""Check (d) of check_arch.py: every exercise / checkpoint of a module, one spec per exercise.

Each spec reads the exercise from the saved page -- options and prompts from the DOM, answer keys and feedback
strings from the inline script (constants evaluated with node, fb(...) calls parsed out of the check function) --
and walks the exercise's region of the Markdown file in order. An item is "attached" when it sits in the same
Markdown unit as its option (list item + its sub-items, table row) or directly under the editor note that names it.
The branch conditions written in editor notes ("when all four are correct") are literals in the spec; each is tied
to the script by a guard snippet that must occur in the check function right before that fb(...) call.
Every verified location is recorded in R.binds so that mutate_arch.py can corrupt exactly those places.
"""
import re, json
import sys
if "check_arch" not in sys.modules and "__main__" in sys.modules and getattr(sys.modules["__main__"], "MC_LINE", None):
    sys.modules["check_arch"] = sys.modules["__main__"]
from check_arch import (md_plain, ws, js_eval, js_function, js_calls, js_const, html_text, node, parse, N, MC_LINE)


class X:
    def __init__(s, src, md, R, sid, name=None):
        s.src, s.md, s.R, s.sid = src, md, R, sid
        s.name = name or ('exercise %s' % sid)
        s.sec = src.screen[sid]
        s.js = src.js
        us = md.units
        heads = [k for k, u in enumerate(us) if u.kind == 'h' and u.raw.startswith('## ')]
        titles = {src.title[sid]}
        st = s.sec.by_class('screen-title')
        if st:
            titles.add(st[0].T())
        s.lo = s.hi = None
        for n, k in enumerate(heads):
            if md_plain(us[k].raw[3:]) in titles:
                s.lo, s.hi = k, heads[n + 1] if n + 1 < len(heads) else len(us)
                break
        if s.lo is None:
            R.err('d', md.name, s.name, 'no "## %s" heading for the exercise screen' % sorted(titles)[0])
            s.lo = s.hi = 0
        s.cur = s.lo
        s.dead = False

    # ---- low level
    def fail(s, item, msg):
        s.R.err('d', s.md.name, '%s: %s' % (s.name, item), msg)

    def plain(s, u):
        if u.kind == 'tr':
            return ' | '.join(md_plain(s.md.strip_notes(c, ' ')) for c in u.cells)
        return md_plain(s.md.strip_notes(s.md.body(u), ' '))

    def ok_notes(s, u, notes='all'):
        raw = ' | '.join(u.cells) if u.kind == 'tr' else u.raw
        s.R.keynotes.setdefault((s.md.name, u.line), []).extend(s.md.notes(raw if notes == 'all' else notes))

    def bind(s, kind, lines, **kw):
        s.R.binds.append(dict(ex=s.name, kind=kind, file=s.md.name, lines=list(lines), **kw))

    def seek(s, pred, what, adjacent=False, notes=None):
        """notes: which editor notes of the matched line the predicate has verified verbatim -- 'all' (the predicate
        compares the whole line) or a string holding them (the predicate compares a prefix)"""
        k = s.cur
        while k < s.hi:
            u = s.md.units[k]
            if u.kind in ('blank', 'qblank'):
                k += 1
                continue
            if pred(u):
                s.cur = k + 1
                if notes is not None:
                    s.ok_notes(u, notes)
                return k
            if adjacent:
                break
            k += 1
        got = s.md.units[k].raw[:70] if adjacent and k < s.hi else None
        s.fail(what, 'missing or not at its place' + (' (found %r)' % got if got else ''))
        return None

    # ---- assertions (each advances the cursor)
    def text(s, expected, what=None, kind=None, adjacent=False, bind=None):
        k = s.seek(lambda u: u.kind not in ('code', 'comment', 'sep') and s.plain(u) == expected and (kind is None or u.kind == kind),
                   what or repr(expected[:70]), adjacent)
        if k is not None and bind:
            s.bind(bind, [s.md.units[k].line])
        return k

    def note(s, expected, what=None, adjacent=False, bind=None, **kw):
        k = s.seek(lambda u: u.kind in ('p', 'q', 'li') and s.md.body(u) == '*(%s)*' % expected, what or 'note *(%s)*' % expected[:70], adjacent, notes='all')
        if k is not None and bind:
            if bind == 'key' and 'alt' not in kw:
                kw['alt'] = default_alt
            s.bind(bind, [s.md.units[k].line], **kw)
        return k

    def items(s, expected, what, bind='option', indent=None):
        """consecutive list items with exactly these texts"""
        first = True
        for e in expected:
            k = s.seek(lambda u: u.kind == 'li' and s.plain(u) == e and (indent is None or u.indent == indent),
                       '%s %r' % (what, e[:60]), adjacent=not first)
            first = False
            if k is not None and bind:
                s.bind(bind, [s.md.units[k].line])

    def sub(s, expected, what, bind='feedback'):
        """the next unit is a sub-item (indented list item) with exactly this text"""
        k = s.seek(lambda u: u.kind == 'li' and u.indent > 0 and s.plain(u) == expected, what, adjacent=True)
        if k is not None and bind:
            s.bind(bind, [s.md.units[k].line])
        return k

    def quote(s, expected, what, bind='feedback'):
        """the next block is a blockquote whose text is exactly `expected`"""
        k = s.cur
        us = s.md.units
        while k < s.hi and us[k].kind == 'blank':
            k += 1
        j, parts, lines = k, [], []
        while j < s.hi and us[j].kind in ('q', 'qblank', 'li') and getattr(us[j], 'quoted', True):
            if us[j].kind != 'qblank':
                parts.append(s.plain(us[j]) if us[j].kind == 'q' else md_plain(s.md.strip_notes(us[j].raw, ' ')))
                lines.append(us[j].line)
            j += 1
        got = ws(' '.join(parts))
        if got != expected:
            s.fail(what, 'text under the note is not the script/DOM text (got %r, expected %r)' % (got[:70], expected[:70]))
            return None
        s.cur = j
        if bind:
            s.bind(bind, lines)
        return k

    def note_quote(s, note, expected, what):
        if s.note(note, 'note for ' + what) is not None:
            s.quote(expected, what)

    # ---- script helpers
    def fbs(s, func, fid=None):
        """fb(...) calls of a check function in source order: (guard source before the call, args)"""
        fsrc = js_function(s.js, func)
        out, last = [], 0
        for m in re.finditer(r'(?<![\w.])fb\(', fsrc):
            args = js_calls(fsrc[m.start():], 'fb')[0]
            out.append((fsrc[last:m.start()], args))
            last = m.start()
        if fid:
            out = [o for o in out if o[1][0] == fid]
        return out

    def branches(s, func, spec, render, fid=None):
        """spec: [(guard snippet, note text)] one per fb call, in script order"""
        calls = s.fbs(func, fid)
        if len(calls) != len(spec):
            s.fail('feedback of %s()' % func, 'script has %d fb() calls, the spec covers %d' % (len(calls), len(spec)))
            return
        for (guard, args), (snip, note) in zip(calls, spec):
            if snip and snip not in guard:
                s.fail('feedback of %s()' % func, 'guard %r not found before the fb() call in the script' % snip)
            render(note, args)


def default_alt(line):
    """a wrong version of an answer-key line (used by mutate_arch.py)"""
    m = re.search(r'(correct(?: answer)?: (?:Option )?)([A-E])\b', line)
    if m:
        return line[:m.start(2)] + ('B' if m.group(2) == 'A' else 'A') + line[m.end(2):]
    m = re.search(r': ([^;:]+); ([^:;]+): ([^;:)]+)', line)
    if m and m.group(1) != m.group(3):
        return line[:m.start(1)] + m.group(3) + '; ' + m.group(2) + ': ' + m.group(1) + line[m.end(3):]
    return line


def fb_plain(msg):
    """feedback HTML -> (text, reveal text or None)"""
    reveal = None
    m = re.search(r'<div class="honor-reveal"[^>]*>(.*?)</div>', msg, re.S)
    if m:
        reveal = html_text(m.group(1))
        msg = msg[:m.start()] + msg[m.end():]
    return html_text(msg), reveal


def opt_values(sel):
    return [(o.a.get('value'), o.T()) for o in sel.by_tag('option') if o.a.get('value', 'x') != '']


# =================================================================== Module 5
def m5(src, f, R):
    js = src.js
    # ---- S03
    x = X(src, f[1], R, 'S03')
    cp = x.sec.by_class('cp-area')[0]
    key = js_eval(js, ['S03_CORRECT'])['S03_CORRECT']
    skip = js_eval(js, ['SKIP_FB'])['SKIP_FB']
    x.text(cp.by_class('cp-intro')[0].T())
    for row in cp.by_class('scenario-select-row'):
        sel = row.by_tag('select')[0]
        ov = opt_values(sel)
        x.text('%s %s' % (row.by_class('snum')[0].T(), row.by_class('sdesc')[0].T()), bind='row')
        x.items([t for _, t in ov], 'option of %s' % sel.a['id'])
        right = [t for v, t in ov if v == key[sel.a['id']]]
        assert len(right) == 1
        wrong = [t for v, t in ov if v != key[sel.a['id']]][0]
        x.note('correct mechanism: ' + right[0], 'answer key of scenario %s' % row.by_class('snum')[0].T(), adjacent=True, bind='key',
               alt=lambda line, a=right[0], b=wrong: line.replace(a, b))

    def r4(note, args):
        x.note_quote(note, '%s %s' % (args[2], html_text(args[3]).replace('${correct}', 'N')), 'feedback %r' % args[2])
    x.branches('checkS03', [('correct === 4', 'feedback on "Check selections" when all four are correct'),
                            ('correct >= 2', 'feedback when two or three are correct; N is the number correct'),
                            ('else', 'feedback when fewer than two are correct')], r4)
    x.note_quote('feedback on "Skip for now"', 'Skipped ' + skip['S03'], 'skip feedback')
    # ---- S05
    x = X(src, f[2], R, 'S05')
    cp = x.sec.by_class('cp-area')[0]
    x.text(cp.by_class('cp-intro')[0].T())
    for hb in cp.by_class('honor-block'):
        k = x.seek(lambda u: u.kind == 'li' and u.raw == '- **%s** *(text box: "%s")*' % (hb.by_class('honor-q')[0].T(), hb.by_tag('textarea')[0].a['placeholder']),
                   'text box %r' % hb.by_class('honor-q')[0].T(), notes='all')
        if k is not None:
            x.bind('option', [x.md.units[k].line])
    x.note_quote('model answer, shown by "Reveal model answer" once all four boxes are filled', cp.by_class('honor-reveal')[0].T(), 'model answer')
    x.branches('passS05', [('', 'feedback on "Mark checklist complete"')], r4)
    x.note_quote('feedback on "Skip for now"', 'Skipped ' + skip['S05'], 'skip feedback')


# =================================================================== Module 4
def m4(src, f, R):
    js = src.js
    skip = js_eval(js, ['SKIP_MESSAGES'])['SKIP_MESSAGES']

    def r3(x):
        def render(note, args):
            text, reveal = fb_plain(args[2])
            if x.note(note, 'note for feedback %r' % text[:40]) is None:
                return
            x.quote(text, 'feedback %r' % text[:40])
            if 'Try again' in args[2]:
                x.note('a "Try again" button under this message resets the checkpoint', adjacent=True)
            if reveal:
                x.note_quote('shown by "Click to reveal"', reveal, 'click-to-reveal text')
        return render

    def do_skip(x, sid):
        if sid in skip:
            x.note_quote('feedback on "Skip"', skip[sid], 'skip feedback')
        else:
            x.note('"Skip" moves on to the next screen with no message')

    def mc(x, box, what):
        letters = []
        ex = []
        for o in box.by_class('mc-opt'):
            letters.append(o.by_class('mc-opt-letter')[0].T())
            ex.append('%s %s' % (letters[-1], o.by_class('mc-opt-label')[0].T()))
        x.items(ex, what)
        return letters

    def two_part(sid, p1_rx, p2_rx, fn, notes):
        x = X(src, f[{'S04': 1, 'S07': 2}[sid]], R, sid)
        cp = x.sec.by_class('cp-area')[0]
        x.text(cp.by_class('cp-intro')[0].T())
        hs = cp.by_class('section-h')
        low = sid.lower()
        fsrc = js_function(js, fn)
        # part 1
        x.text(hs[0].T(), kind='h')
        box = cp.by_id(low + 'Part1')
        L1 = mc(x, box, 'Part 1 option')
        m = re.search(p1_rx, fsrc)
        v = m.group(1)
        k1 = L1[int(v) - 1] if v.isdigit() else v
        assert k1 in L1
        x.note('correct: ' + k1, 'Part 1 answer key', adjacent=True, bind='key')
        x.note('Part 2 appears once %s is chosen in Part 1' % k1)
        # part 2
        x.text(hs[1].T(), kind='h')
        box = cp.by_id(low + 'Part2')
        L2 = mc(x, box, 'Part 2 option')
        v = re.search(p2_rx, fsrc).group(1)
        k2 = v.upper()
        assert k2 in L2
        x.note('correct: ' + k2, 'Part 2 answer key', adjacent=True, bind='key')
        others1 = [l for l in L1 if l != k1]
        others2 = [l for l in L2 if l != k2]

        def lst(ls):
            return ', '.join(ls[:-1]) + ' or ' + ls[-1]
        x.branches(fn, [(p1_rx_src(p1_rx, m), notes[0] % lst(others1)),
                        (re.search(p2_rx, fsrc).group(0), notes[1] % (k1, lst(others2))),
                        ('', notes[2] % (k1, k2))], r3(x))
        do_skip(x, sid)

    def p1_rx_src(rx, m):
        return m.group(0)
    two_part('S04', r's04p1 !== (\d)', r"s04p2 !== '(\w)'", 'checkS04',
             ('feedback on "Check answer" when Part 1 is %s', 'feedback when Part 1 is %s and Part 2 is %s', 'feedback when Part 1 is %s and Part 2 is %s'))
    two_part('S07', r"s07p1 !== '(\w)'", r"s07p2 !== '(\w)'", 'checkS07',
             ('feedback on "Check answer" when Part 1 is %s', 'feedback when Part 1 is %s and Part 2 is %s', 'feedback when Part 1 is %s and Part 2 is %s'))
    # S07 also carries a scenario and a table: covered by the text and table checks
    # ---- S10
    x = X(src, f[3], R, 'S10')
    cp = x.sec.by_class('cp-area')[0]
    key = js_eval(js, ['S10_CORRECT'])['S10_CORRECT']
    x.text(cp.by_class('cp-intro')[0].T())
    chips = {c.a['data-id']: c.T() for c in cp.by_class('chip')}
    x.items(list(chips.values()), 'signal', bind='row')
    labels = {b.a['id'].split('-', 1)[1]: b.by_class('bucket-label')[0].T() for b in cp.by_class('bucket')}
    x.note('the four buckets')
    x.items(list(labels.values()), 'bucket')
    assert set(key) == set(chips) and set(key.values()) <= set(labels)
    x.note('answer key from the page script: ' + '; '.join('%s: %s' % (lab, ', '.join(k for k, v in key.items() if v == b)) for b, lab in labels.items()),
           'answer key', bind='key')
    x.branches('checkS10', [('correct >= 8', 'feedback on "Check placements" when eight or nine are placed correctly'),
                            ('correct >= 5', 'feedback when five to seven are placed correctly'),
                            ('else', 'feedback when fewer than five are placed correctly')], r3(x))
    do_skip(x, 'S10')
    # ---- S13
    x = X(src, f[4], R, 'S13')
    cp = x.sec.by_class('cp-area')[0]
    key = js_eval(js, ['S13_CORRECT'])['S13_CORRECT']
    x.text(cp.by_class('cp-intro')[0].T())
    chips = {c.a['data-id']: c.T() for c in cp.by_class('chip')}
    x.items(list(chips.values()), 'artifact card', bind='row')
    z = {n.a['id'][4:]: n.by_class('plane-zone-label')[0].T() for n in cp.by_class('plane-zone')}
    assert set(key) == set(chips) and set(key.values()) <= set(z)
    x.note('answer key from the page script: ' + '; '.join(
        '%s: %s' % (lab, ', '.join(chips[k] for k, v in key.items() if v == zid) or 'none') for zid, lab in z.items()), 'answer key', bind='key')
    x.branches('checkS13', [('correct >= 5', 'feedback on "Check placements" when five or six are placed correctly'),
                            ('correct === 4', 'feedback when four are placed correctly'),
                            ('else', 'feedback when fewer than four are placed correctly')], r3(x))
    do_skip(x, 'S13')
    # ---- S16 (decision calculator: every combination computed with the script's own s16GetAnswer)
    x = X(src, f[5], R, 'S16')
    cp = x.sec.by_class('cp-area')[0]
    x.text(cp.by_class('cp-intro')[0].T())
    forms = cp.by_class('calc-form')
    names = {}
    for fi, form in enumerate(forms):
        if fi == 1:
            x.note('once all three variables are set, three answer selectors appear')
        for row in form.by_class('calc-row'):
            x.text(row.by_class('calc-label')[0].T(), kind='li')
            ov = opt_values(row.by_tag('select')[0])
            x.items([t for _, t in ov], 'option of %r' % row.by_class('calc-label')[0].T(), indent=2)
            if fi == 0:
                names[row.by_tag('select')[0].a['id']] = ov
    combos = [(a, b, c) for a, _ in names['s16Cloud'] for b, _ in names['s16Reg'] for c, _ in names['s16Perf']]
    code = 'const S16_TABLE = %s;\n%s\nconst out={};for(const [a,b,c] of %s){out[a+"-"+b+"-"+c]=s16GetAnswer(a,b,c);}process.stdout.write(JSON.stringify(out));' % (
        js_const(js, 'S16_TABLE'), js_function(js, 's16GetAnswer'), json.dumps(combos))
    ans = json.loads(node(code))
    table = js_eval(js, ['S16_TABLE'])['S16_TABLE']
    nm = {k: dict(v) for k, v in names.items()}
    tabs = [t for t in x.md.tables if x.md.units[x.lo].line < t[0] < (x.md.units[x.hi].line if x.hi < len(x.md.units) else 10 ** 9)]

    def cellp(c):
        return md_plain(x.md.strip_notes(c, ' '))
    cur = {}
    if len(tabs) != 3:
        x.fail('decision model', 'expected 3 tables (curated rows, by cloud, by obligation), found %d' % len(tabs))
    else:
        res = [r.T().rstrip(':') for r in cp.by_id('s16Result').by_class('calc-result-row') if r.T()]
        labs = [r.by_class('calc-label')[0].T() for r in forms[0].by_class('calc-row')]
        heads = [['*(Variables set)*'] + res + ['*(Rationale)*'], [labs[0], res[0], res[1]], [labs[1], res[2], '*(Rationale)*']]
        counts = [len(table), len(names['s16Cloud']), len(names['s16Reg'])]
        for tb, h, n, what in zip(tabs, heads, counts, ('curated combinations', 'by cloud platform', 'by obligation level')):
            R.claimed.add((x.md.name, tb[0]))
            if tb[1][0] != h:
                x.fail('decision model table (%s)' % what, 'header row is %r, expected %r (form labels and result-panel labels of the page)' % (tb[1][0], h))
            keys = [cellp(r[0]) for r in tb[1][1:]]
            if len(keys) != n or len(set(keys)) != len(keys):
                x.fail('decision model table (%s)' % what, '%d rows (%d different), the page has %d' % (len(keys), len(set(keys)), n))
        for r in tabs[0][1][1:]:
            cur[cellp(r[0])] = [cellp(c) for c in r[1:]]
        bycloud = {cellp(r[0]): [cellp(c) for c in r[1:]] for r in tabs[1][1][1:]}
        byreg = {cellp(r[0]): [cellp(c) for c in r[1:]] for r in tabs[2][1][1:]}
        for k in table:
            a, b, c = k.split('-')
            if '%s %s %s' % (nm['s16Cloud'][a], nm['s16Reg'][b], nm['s16Perf'][c]) not in cur:
                x.fail('decision model row %s' % k, 'curated combination missing from the table')
        if len(cur) != len(table):
            x.fail('decision model', '%d curated rows, the script has %d' % (len(cur), len(table)))
        x.bind('row', [tabs[0][0] + 2 + i for i in range(len(tabs[0][1]) - 1)])
        for t in tabs[1:]:
            for i in range(len(t[1]) - 1):
                x.bind('feedback', [t[0] + 2 + i])
                R.computed.add((x.md.name, t[0] + 2 + i))
        for (a, b, c) in combos:
            want = ans['%s-%s-%s' % (a, b, c)]
            want = [ws(want[k]) for k in ('primary', 'secondary', 'fields', 'rationale')]
            name = '%s %s %s' % (nm['s16Cloud'][a], nm['s16Reg'][b], nm['s16Perf'][c])
            if name in cur:
                got = cur[name]
            else:
                p_ = bycloud.get(nm['s16Cloud'][a])
                q_ = byreg.get(nm['s16Reg'][b])
                got = (p_ + q_) if p_ and q_ else None
            if got != want:
                x.fail('decision model, combination %s' % name, 'Markdown gives %r, s16GetAnswer() gives %r' % (got, want))
    disp = parse(table['aws-strict-compliance']['displayHtml'])
    x.note('for AWS, Strict, Compliance-sensitive the result panel shows this text instead of the row above')
    x.quote(ws(' '.join(r.T() for r in disp.by_class('calc-result-row'))), 'result panel text for AWS, Strict, Compliance-sensitive')
    x.branches('checkS16', [("cloud === 'aws' && reg === 'strict' && perf === 'compliance'", 'feedback on "Check answer" when all three answers are right, for AWS, Strict, Compliance-sensitive'),
                            ('else', 'feedback when all three answers are right, for any other combination'),
                            ("correctCount === 2", 'feedback when two answers are right and the obligation level is Strict'),
                            ('else', 'feedback when two answers are right and the obligation level is not Strict'),
                            ("reg === 'strict' && perf === 'compliance'", 'feedback when fewer than two answers are right, for Strict and Compliance-sensitive'),
                            ('else', 'feedback when fewer than two answers are right, for any other combination')], r3(x))
    do_skip(x, 'S16')
    # ---- S17
    x = X(src, f[6], R, 'S17')
    cp = x.sec.by_class('cp-area')[0]
    x.text(cp.by_class('cp-intro')[0].T())
    for hb in cp.by_class('honor-block'):
        q = hb.by_class('honor-q')[0].T()
        x.text(q, 'decision %r' % q[:30], bind='row')
        x.note('text box: "%s"' % hb.by_tag('textarea')[0].a['placeholder'], adjacent=True)
        x.note('model answer, shown by "Reveal model answer"', adjacent=True)
        x.quote(hb.by_class('honor-reveal')[0].T(), 'model answer of %r' % q[:30])
    x.branches('passS17', [('', 'feedback on "Mark all decisions complete", enabled once all seven boxes are filled')], r3(x))


# =================================================================== Modules 2 and 3 (same page template)
class X23(X):
    """helpers for the Markdown layout written by work23/build.py"""

    def entry(s, head, expected, what, bind='feedback', **kw):
        """a list item `- <head><text>` (head = exact raw prefix incl. bold label and editor note); text may continue
        on indented lines; its plain text must equal `expected`"""
        us = s.md.units
        k = s.seek(lambda u: u.kind == 'li' and u.indent == 0 and s.md.body(u).startswith(head), what, notes=head)
        if k is None:
            return None
        parts, lines, j = [md_plain(s.md.body(us[k])[len(head):])], [us[k].line], k + 1
        while j < s.hi and us[j].kind in ('p', 'blank') and (us[j].kind == 'blank' or us[j].indent > 0):
            if us[j].kind == 'p':
                parts.append(md_plain(us[j].raw))
                lines.append(us[j].line)
            j += 1
        got = ws(' '.join(parts))
        if got != expected:
            s.fail(what, 'text is not the script text (got %r, expected %r)' % (got[:70], expected[:70]))
            return None
        s.cur = j
        if bind:
            s.bind(bind, lines[:1], **kw)
        return k

    def pool(s, box):
        s.note('Items to place')
        chips = {c.a['data-id']: c.T() for c in box.by_class('bucket-chip')}
        s.items([t if t.startswith(i + '. ') else '%s. %s' % (i, t) for i, t in chips.items()], 'item to place', bind='row')
        return chips

    def fblist(s, func, fid, spec, expls=False):
        s.note('Feedback')

        def render(note, args):
            msg = args[3]
            if expls:
                msg = re.sub(r'<p>\$\{\w+\}</p>', '', msg)
            s.entry('**%s** *(%s)*: ' % (args[2], note), html_text(msg), 'feedback %r' % args[2])
        s.branches(func, spec, render, fid)

    def skip(s, func):
        calls = s.fbs(func)
        assert len(calls) == 1 and calls[0][1][2] == 'Skipped'
        s.note_quote('Feedback on "Skip for now"', 'Skipped ' + html_text(calls[0][1][3]), 'skip feedback')

    def options(s, box, feedback, what):
        """decision options, each followed by its feedback as a sub-item"""
        for o in box.kids():
            if not o.has('decision-opt'):
                continue
            letter = re.search(r"'([A-D])'\)", o.a['onclick']).group(1)
            tmp = N('x')
            tmp.c = [k for k in o.c if not (isinstance(k, N) and k.has('opt-rationale'))]
            s.text(tmp.T(), '%s option %s' % (what, letter), kind='li', bind='option')
            s.sub(feedback(letter), '%s feedback of option %s' % (what, letter))

    def honor(s, hint_note='answer box hint'):
        for hb in s.sec.by_class('honor-block'):
            q = hb.by_class('honor-q')[0].T()
            s.text(q, 'prompt %r' % q[:40], bind='row')
            ph = [ws(l) for l in hb.by_tag('textarea')[0].a.get('placeholder', '').split('\n') if ws(l)]
            if len(ph) == 1:
                s.seek(lambda u: u.raw == '*(%s)* %s' % (hint_note, ph[0]), 'answer box hint of %r' % q[:40], adjacent=True, notes='all')
            else:
                s.note('%s, %d lines' % (hint_note, len(ph)), adjacent=True)
                for l in ph:
                    s.seek(lambda u: re.sub(r'<br/>$', '', u.raw) == l, 'hint line %r' % l[:40], adjacent=True)

    def diagram_key(s, box, explain, flagged, note):
        s.note(note)
        for it in box.by_class('signal-item'):
            i = it.a['data-id']
            d = [k for k in it.kids() if not k.has('box')][0]
            verdict = d.by_class('sig-label')[0].T()
            lab = N('x')
            lab.c = [k for k in d.c if not (isinstance(k, N) and k.has('sig-label'))]
            s.text(lab.T(), 'component %s' % i, kind='li', bind='row')
            k = s.seek(lambda u: u.kind == 'li' and u.indent > 0 and s.md.body(u) == '**%s** *(verdict)*: %s' % (verdict, explain[i]),
                       'verdict and explanation of component %s' % i, adjacent=True, notes='all')
            if k is not None:
                s.bind('feedback', [s.md.units[k].line])
        verdicts = {it.a['data-id']: [k for k in it.kids() if not k.has('box')][0].by_class('sig-label')[0].T() for it in box.by_class('signal-item')}
        bad = {v for i, v in verdicts.items() if i in flagged}
        good = {v for i, v in verdicts.items() if i not in flagged}
        if len(bad) != 1 or len(good) != 1 or bad == good:
            s.fail('verdict labels', 'DOM verdict labels %r do not split along the script set %r' % (verdicts, sorted(flagged)))


def keyed(x, note, ids, fmt):
    """answer-key list: `- **<id>** *(<key note>)*: <explanation>`"""
    x.note(note)
    allnotes = [fmt(i)[0] for i in ids]
    for i in ids:
        keynote, expl = fmt(i)
        k = x.seek(lambda u: u.kind == 'li' and x.md.body(u) == '**%s** *(%s)*: %s' % (i, keynote, expl), 'answer key of item %s' % i, notes='all')
        if k is not None:
            other = [n for n in allnotes if n != keynote][0]
            x.bind('key', [x.md.units[k].line], alt=lambda line, a=keynote, b=other: line.replace('*(%s)*' % a, '*(%s)*' % b))
            x.bind('feedback', [x.md.units[k].line])


def m2(src, f, R):
    js = src.js
    K = js_eval(js, ['S04_CORRECT', 'S04_CUES', 'S07_RATIONALE', 'S10_CORRECT', 'S10_FB', 'S13_PROBLEMS', 'S13_EXPLAIN', 'S16_ZONES', 'S16_EXPLAIN'])
    # ---- S04 sort the eval types
    x = X23(src, f[1], R, 'S04')
    x.pool(x.sec.by_class('bucket-pool')[0])
    x.note('Buckets')
    buckets = {'code': x.sec.by_id('s04BucketCode').by_class('bucket-h')[0].T(), 'model': x.sec.by_id('s04BucketModel').by_class('bucket-h')[0].T()}
    x.items(list(buckets.values()), 'bucket')
    keyed(x, 'Answer key, with the cue shown under each correctly placed item after passing', sorted(K['S04_CORRECT']),
          lambda i: ('correct bucket: ' + buckets[K['S04_CORRECT'][i]], K['S04_CUES'][i]))
    x.fblist('s04Submit', 'fbS04', [('correct >= 7', '7 or 8 of 8 placed correctly'), ('correct >= 5', '5 or 6 placed correctly'), ('else', 'fewer than 5 placed correctly')])
    x.skip('s04Skip')
    # ---- S07 decision under the calculator
    x = X23(src, f[2], R, 'S07')
    fsrc = js_function(js, 's07Submit')
    key = re.search(r"const pass = s07Answer === '(\w)'", fsrc).group(1)
    if not K['S07_RATIONALE']['s07Rat' + key].startswith('Correct') or any(v.startswith('Correct') for k, v in K['S07_RATIONALE'].items() if k != 's07Rat' + key):
        x.fail('answer key', 'script rationale texts do not mark %s as the only correct option' % key)
    x.options(x.sec.by_id('s07Opts'), lambda L: K['S07_RATIONALE']['s07Rat' + L], 'decision')
    x.fblist('s07Submit', 'fbS07', [('if(pass)', '%s submitted' % key), ("s07CalcPassing() && s07Answer === 'A'", 'A submitted while the calculator shows both targets met'),
                                    ('else', 'any other wrong submission')])
    x.skip('s07Skip')
    # ---- S10 three scenarios
    x = X23(src, f[3], R, 'S10')
    for n in '123':
        if not K['S10_FB'][n][K['S10_CORRECT'][n]]['verdict'].startswith('Correct') or \
                any(v['verdict'].startswith('Correct') for k, v in K['S10_FB'][n].items() if k != K['S10_CORRECT'][n]):
            x.fail('scenario %s answer key' % n, 'S10_FB verdicts do not mark S10_CORRECT as the only correct option')
        x.options(x.sec.by_id('s10Opts' + n), lambda L: '%s %s' % (K['S10_FB'][n][L]['verdict'], K['S10_FB'][n][L]['msg']), 'scenario %s' % n)
    x.skip('s10Skip')
    # ---- S13 critique the integration diagram
    x = X23(src, f[4], R, 'S13')
    x.diagram_key(x.sec.by_id('s13Items'), K['S13_EXPLAIN'], set(K['S13_PROBLEMS']), 'Answer key: each component, its verdict, and the explanation')
    x.fblist('s13Submit', 'fbS13', [('if(correct)', 'exactly the five problems selected'),
                                    ('foundProblems >= 3 || (foundProblems >= 2 && soundFlagged)', '3 or more problems found, or 2 found plus a sound component flagged'),
                                    ('else', 'otherwise')])
    x.skip('s13Skip')
    # ---- S16 experiment-design plane
    x = X23(src, f[5], R, 'S16')
    x.pool(x.sec.by_class('bucket-pool')[0])
    zones = {b.a['id'][3:]: b.by_class('bucket-h')[0].T() for b in x.sec.by_class('b-zone') if b.a.get('id')}
    keyed(x, 'Answer key', sorted(K['S16_ZONES']), lambda i: ('correct zone: ' + zones[K['S16_ZONES'][i]], K['S16_EXPLAIN'][i]))
    x.fblist('s16Submit', 'fbS16', [('numCorrect === 5', 'all 5 right'), ('numCorrect >= 3', '3 or 4 right'), ('else', 'fewer than 3 right')], expls=True)
    x.skip('s16Skip')
    # ---- S17, S18 written exercises (prompts and hints; the model answers are DOM text, checked by a/b)
    for sid, fi in (('S17', 6), ('S18', 7)):
        x = X23(src, f[fi], R, sid)
        x.honor()


def m3(src, f, R):
    js = src.js
    K = js_eval(js, ['S04_CORRECT', 'S04_EXPLAIN', 'S09_CORRECT', 'S09_EXPLAIN', 'S12_GAPS', 'S12_EXPLAIN'])
    # ---- S04
    x = X23(src, f[1], R, 'S04')
    x.pool(x.sec.by_class('bucket-pool')[0])
    x.note('Buckets')
    buckets = {'claude': x.sec.by_id('s04BucketClaude').by_class('bucket-h')[0].T(), 'app': x.sec.by_id('s04BucketApp').by_class('bucket-h')[0].T()}
    x.items(list(buckets.values()), 'bucket')
    keyed(x, 'Answer key', sorted(K['S04_CORRECT']), lambda i: ('correct bucket: ' + buckets[K['S04_CORRECT'][i]], K['S04_EXPLAIN'][i]))
    x.fblist('s04Submit', 'fbS04', [('if(allCorrect)', 'all five placed correctly'), ('if(isPartialPattern)', 'A and C right, exactly one of B, D, E filed under trained behavior'),
                                    ('else', 'any other wrong combination')], expls=True)
    x.skip('s04Skip')
    # ---- S06
    x = X23(src, f[2], R, 'S06')
    x.honor()
    x.skip('s06Skip')
    # ---- S09
    x = X23(src, f[2], R, 'S09')
    x.pool(x.sec.by_class('bucket-pool')[0])
    grid = x.sec.by_class('ctrl-grid')[0].kids()
    cols = [g.T() for g in grid[1:3]]
    zones = {}
    for r in range(3, len(grid), 3):
        for c in (1, 2):
            zones[grid[r + c].a['id'][len('s09z_'):]] = '%s × %s' % (grid[r].T(), cols[c - 1])
    keyed(x, 'Answer key', sorted(K['S09_CORRECT']), lambda i: ('correct zone: ' + zones[K['S09_CORRECT'][i]], K['S09_EXPLAIN'][i]))
    x.fblist('s09Submit', 'fbS09', [('if(allCorrect)', 'all four right'), ('if(isPartialPattern)', 'every wrong control at the right point on the path but with the wrong check type'),
                                    ('else', 'any control at the wrong point on the path')], expls=True)
    x.skip('s09Skip')
    # ---- S12
    x = X23(src, f[3], R, 'S12')
    x.diagram_key(x.sec.by_id('s12Items'), K['S12_EXPLAIN'], set(K['S12_GAPS']), 'Answer key: each component, its verdict, and what the click reveals')
    x.fblist('s12Submit', 'fbS12', [('if(correct)', 'exactly the four gaps selected'), ('if(isPartialPattern)', 'the first three gaps selected, the dashboard missed, nothing else flagged'),
                                    ('else', 'otherwise')])
    x.skip('s12Skip')
    # ---- S15
    x = X23(src, f[4], R, 'S15')
    fsrc = js_function(js, 's15Pick')
    key = re.search(r"if\(choice==='(\w)'\)", fsrc).group(1)
    msgs = json.loads(node('const msgs = %s; process.stdout.write(JSON.stringify(msgs));' % re.search(r'const msgs = (\{.*?\});', fsrc, re.S).group(1)))
    calls = x.fbs('s15Pick')
    assert len(calls) == 2 and calls[1][1][3].startswith('\x00msgs[choice]+')
    tail = json.loads(re.sub(r"^'(.*)'$", lambda m: json.dumps(m.group(1)), calls[1][1][3][len('\x00msgs[choice]+'):]))
    assert key not in msgs

    def fb15(L):
        if L == key:
            return '%s %s' % (calls[0][1][2], html_text(calls[0][1][3]))
        return '%s %s%s' % (calls[1][1][2], msgs[L], tail)
    x.options(x.sec.by_id('s15Opts'), fb15, 'routing rule')
    x.honor()
    x.skip('s15Skip')
    # ---- S18
    x = X23(src, f[5], R, 'S18')
    calls = x.fbs('s18Submit')
    fsrc = js_function(js, 's18Submit')
    k1 = re.search(r"if\(s18Choice==='(\w)'\)", fsrc).group(1)
    k2 = re.search(r"else if\(s18Choice==='(\w)'\)", fsrc).group(1)
    assert len(calls) == 3 and calls[0][1][2].startswith('Correct')

    def fb18(L):
        c = calls[0] if L == k1 else calls[1] if L == k2 else calls[2]
        return '%s %s' % (c[1][2], html_text(c[1][3]))
    x.options(x.sec.by_id('s18Opts'), fb18, 'control choice')
    x.skip('s18Skip')
    # ---- S19
    x = X23(src, f[6], R, 'S19')
    x.honor()
    x.skip('s19Skip')


# =================================================================== Module 1
class X1(X):
    """helpers for the Markdown layout written by gen_claude-platform-solution-design.py; answer keys are DOM
    data attributes (data-answer, data-correct), feedback strings are literals / constants of the script"""

    def cellp(s, c):
        return md_plain(s.md.strip_notes(c, ' '))

    def table(s, header, rows, what, key_col=None):
        us = s.md.units
        k = s.seek(lambda u: u.kind == 'tr' and u.cells == header, '%s table (header %s)' % (what, ' | '.join(header)), notes='all')
        if k is None:
            return
        s.R.claimed.add((s.md.name, us[k].line))
        j = k + 1
        if j < s.hi and us[j].kind == 'sep':
            j += 1
        got = []
        while j < s.hi and us[j].kind == 'tr':
            got.append(us[j])
            j += 1
        s.cur = j
        if len(got) != len(rows):
            s.fail('%s table' % what, '%d rows, the exercise has %d items' % (len(got), len(rows)))
        keys = sorted({r[key_col] for r in rows}) if key_col is not None else []
        for u, r in zip(got, rows):
            cells = [c if '*(' in c else s.cellp(c) for c in u.cells]
            if cells != r:
                s.fail('%s row %r' % (what, r[0][:50]), 'row is %r, DOM gives %r' % (cells, r))
                continue
            s.ok_notes(u)
            s.bind('row', [u.line])
            if key_col is not None and len(keys) > 1:
                other = [x for x in keys if x != r[key_col]][0]
                s.bind('key', [u.line], whole=True, alt=lambda line, a=r[key_col], b=other, n=key_col, hd=len(r): swap_cell(line, n, b))
            if len(r) > 2 and key_col is not None:
                s.bind('feedback', [u.line])

    def feedback(s, entries, title='Feedback'):
        """entries: [(label note, expected plain text)]"""
        s.note(title)
        for label, text in entries:
            head = '*(%s)* ' % label
            k = s.seek(lambda u: u.kind == 'li' and s.md.body(u).startswith(head), 'feedback %r' % label, adjacent=True, notes=head)
            if k is None:
                continue
            got = md_plain(s.md.body(s.md.units[k])[len(head):])
            if got != text:
                s.fail('feedback %r' % label, 'text is not the script text (got %r, expected %r)' % (got[:70], text[:70]))
                continue
            s.bind('feedback', [s.md.units[k].line])

    def skip_text(s):
        for b in s.sec.by_class('skip-btn'):
            m = re.search(r"fb\.innerHTML='(.*)';", b.a.get('onclick') or '')
            if m:
                return html_text(m.group(1))
        return None

    def with_skip(s, entries):
        sk = s.skip_text()
        return entries + ([('Skip for now', sk)] if sk else [])


def swap_cell(line, n, value):
    cells = re.split(r'(?<!\\)\|', line.strip())[1:-1]
    cells = [c.strip() for c in cells]
    cells[n] = value
    return '| ' + ' | '.join(cells) + ' |'


def js_lits(src):
    """decoded string literals of a piece of script, in order"""
    out, i = [], 0
    while i < len(src):
        c = src[i]
        if src.startswith('//', i) and (i == 0 or src[i - 1] != ':'):
            i = src.find('\n', i)
            if i < 0:
                break
            continue
        if src.startswith('/*', i):
            i = src.find('*/', i) + 2
            continue
        if c in '\'"`':
            j, buf = i + 1, []
            while src[j] != c:
                if src[j] == '\\':
                    if src[j + 1] == 'u' and re.fullmatch(r'[0-9a-fA-F]{4}', src[j + 2:j + 6]):
                        buf.append(chr(int(src[j + 2:j + 6], 16)))
                        j += 6
                        continue
                    buf.append({'n': '\n', 't': '\t'}.get(src[j + 1], src[j + 1]))
                    j += 2
                else:
                    buf.append(src[j])
                    j += 1
            out.append((i, ''.join(buf)))
            i = j + 1
            continue
        i += 1
    return out


def m1(src, f, R):
    js = src.js
    K = js_eval(js, ['MATCH_FB', 'S20_FB', 'S23_WRONG_FB', 'S30_DATA', 'S31_FB'])
    CL = js_eval(js_function(js, 'submitChecklist'), ['CL_FB'])['CL_FB']

    def lit(x, func, guard, prefix, **sub):
        """the '<strong>...' literal of `func` that starts with `prefix`, reached under `guard`; -> plain text"""
        fsrc = js_function(js, func)
        hits = [(i, t) for i, t in js_lits(fsrc) if t.startswith(prefix)]
        if len(hits) != 1:
            x.fail('feedback %r' % prefix[:40], '%d literals with this start in %s()' % (len(hits), func))
            return ''
        i, t = hits[0]
        g = fsrc.find(guard)
        if g < 0 or g > i or any(g < j < i and u.startswith('<strong>') for j, u in js_lits(fsrc)):
            x.fail('feedback %r' % prefix[:40], 'guard %r does not directly precede it in %s()' % (guard, func))
        for k, v in sub.items():
            t = t.replace('${' + k.replace('_', '.') + '}', str(v))
        if '${' in t:
            x.fail('feedback %r' % prefix[:40], 'unresolved placeholder in %r' % t[:60])
        return html_text(t)

    def val(x, func, guard):
        """the message `func` shows (and returns) when it is submitted incomplete: `if(<guard>){ ... fb.textContent='<message>'; return; }`"""
        m = re.search(r"if\(%s\)\{[^{}]*?fb\.textContent='([^']*)';\s*return;\s*\}" % re.escape(guard), js_function(js, func))
        if not m:
            x.fail('validation message of %s()' % func, 'no `if(%s){ ... fb.textContent=...; return; }` in the script' % guard)
            return ''
        return m.group(1)

    # ---- derived tables of non-exercise screens (flip cards, annotated diagram)
    x = X1(src, f[2], R, 'S05', name='table S05')
    x.table(['*(Front: label)*', '*(Front: title)*', '*(Back)*'],
            [[c.by_class('flip-eyebrow')[0].T(), c.by_tag('h4')[0].T(), c.by_class('flip-back')[0].T()] for c in x.sec.by_class('flip-inner')], 'flip card')
    x = X1(src, f[9], R, 'S29', name='table S29')
    rows = []
    for k in x.sec.by_class('diagram-flow')[0].kids():
        if k.has('diagram-row'):
            rows.append([k.by_class('diagram-node')[0].T()])
        elif k.has('diagram-annot'):
            own = N('x')
            own.c = [c for c in k.c if not (isinstance(c, N) and c.tag == 'div')]
            rows[-1] += [own.T(), ' '.join(c.T() for c in k.kids() if c.tag == 'div')]
    x.table(['*(Component)*', '*(Annotation)*', '*(Detail)*'], rows, 'diagram annotation')

    # ---- S04, S09 bucket sorts
    def bucket(sid, fi, entries):
        x = X1(src, f[fi], R, sid)
        names = {b.a['id'].split('-bucket-')[1]: b.by_class('bucket-h')[0].T() for b in x.sec.by_class('bucket')}
        chips = x.sec.by_class('bucket-pool')[0].by_class('bucket-chip')
        k = x.seek(lambda u: x.md.body(u) == '*(Buckets)* ' + ' · '.join(names.values()), 'bucket names', notes='all')
        x.table(['*(Item)*', '*(Correct bucket)*'], [[c.T(), names[c.a['data-answer']]] for c in chips], 'placement', key_col=1)
        n = len(chips)
        x.feedback(x.with_skip([(lab, lit(x, 'submitBucket', g, p, correct='N', total=n)) for lab, g, p in entries]))
    bucket('S04', 2, [('All correct', "if(sid==='S04') fb.innerHTML='", '<strong>All eight in the right layer.'),
                      ('6–7 correct', "if(sid==='S04') fb.innerHTML=`", '<strong>${correct} of ${total} correct.</strong> The misses usually sit'),
                      ('5 or fewer correct', "if(sid==='S04' && correct<=5){", '<strong>${correct} of ${total} correct.</strong> Start over')])
    bucket('S09', 3, [('All correct', "if(sid==='S09') fb.innerHTML='", '<strong>Cleanly decomposed.</strong> Everything'),
                      ('6–7 correct', "else if(sid==='S09') fb.innerHTML=`", '<strong>${correct} of ${total} correct.</strong> You got most'),
                      ('5 or fewer correct', "else if(sid==='S09' && correct<=5){", '<strong>${correct} of ${total} correct.</strong> Work one item')])

    # ---- S06, S25 dropdown matching
    def match(sid, fi, entries):
        x = X1(src, f[fi], R, sid)
        fsrc = js_function(js, 'submitMatch')
        assert 's.value===s.dataset.answer' in fsrc and 'fb.innerHTML = setsOff>1 ? fbm.incorrect : fbm.partial' in fsrc and 'fb.innerHTML=fbm.correct' in fsrc
        sets = [d for d in x.sec.by_tag('div') if (d.a.get('id') or '').startswith(sid + '-set')]
        for d in sets:
            rows, opts = [], None
            for r in d.by_class('match-row'):
                sel = r.by_tag('select')[0]
                o = [t for v, t in opt_values(sel)]
                opts = opts or o
                assert o == opts and sel.a['data-answer'] in o
                item = r.by_tag('span')[0].T()
                ex = r.by_class('s25-exemplar')
                rows.append([item, sel.a['data-answer']] + ([ex[0].T()] if ex else []))
            x.seek(lambda u: x.md.body(u) == '*(Options in each dropdown)* ' + ' · '.join(opts), 'dropdown options of %s' % d.a['id'], notes='all')
            if sid == 'S25':
                x.table(['*(Task)*', '*(Correct technique)*', '*(Shown after a correct submit)*'], rows, 'technique', key_col=1)
            else:
                x.table(['*(Item)*', '*(Correct match)*'], rows, 'match', key_col=1)
        nsets = len({s_.a.get('data-set', '1') for s_ in x.sec.by_class('match-select')})
        if sid == 'S25' and nsets != 1:
            x.fail('feedback', 'S25 has %d sets; the "incorrect" message would be reachable' % nsets)
        vals = [('Submitted with an item unanswered', val(x, 'submitMatch', '![...selects].every(s=>s.value)'))]
        if sid == 'S25':
            vals.append(('Submitted without a reason typed for every task', val(x, 'submitMatch', '![...reasons].every(r=>r.value.trim())')))
        x.feedback(x.with_skip(vals + [(lab, html_text(K['MATCH_FB'][sid][key])) for lab, key in entries]))
    match('S06', 2, [('All correct', 'correct'), ('Misses in one set', 'partial'), ('Misses in more than one set', 'incorrect')])
    match('S25', 8, [('All correct', 'correct'), ('Any mismatch', 'partial')])

    # ---- S10 owner assignment
    x = X1(src, f[3], R, 'S10')
    t = [t_ for t_ in x.sec.by_tag('table') if t_.has('assign-table')][0]
    names, rows = {}, []
    for tr in t.by_tag('tr'):
        tds = [c for c in tr.kids() if c.tag == 'td']
        for b in tds[1].by_tag('button'):
            names[b.a['data-owner']] = b.T()
        rows.append([tds[0].T(), names[tr.a['data-answer']]])
    x.seek(lambda u: x.md.body(u) == '*(Options for each step)* ' + ' · '.join(names.values()), 'owner options', notes='all')
    x.table(['*(Step)*', '*(Correct owner)*'], rows, 'owner', key_col=1)
    n = len(rows)
    x.feedback(x.with_skip([('All correct', lit(x, 'submitAssign', 'if(pass){', '<strong>Cleanly decomposed.</strong> Every step')),
                            ('3–%d correct' % (n - 1), lit(x, 'submitAssign', '} else {', '<strong>${correct} of ${total} correct.</strong> The misses cluster', correct='N', total=n)),
                            ('2 or fewer correct', lit(x, 'submitAssign', "else if(sid==='S10' && correct<=2){", '<strong>${correct} of ${total} correct.</strong> Re-read the decomposition', correct='N', total=n))]))

    # ---- S15, S18 select-the-defects diagrams
    def arch(sid, fi, entries):
        x = X1(src, f[fi], R, sid)
        nodes = x.sec.by_class('check-item')
        req = int(re.search(r"submitChecklist\('%s',\s*(\d)\)" % sid, x.sec.by_id(sid + '-submit').a['onclick'] if x.sec.by_id(sid + '-submit') else
                            ' '.join(b.a.get('onclick', '') for b in x.sec.by_tag('button'))).group(1))
        rows = []
        for nd in nodes:
            lab = [sp for sp in nd.by_tag('span') if not sp.has('diagram-node-num')][0].T()
            rows.append([nd.by_class('diagram-node-num')[0].T(), lab, '*(yes)*' if nd.a['data-correct'] == 'true' else '*(no)*'])
        if sum(1 for r in rows if r[2] == '*(yes)*') != req:
            x.fail('answer key', 'DOM marks %d components correct, the script requires %d' % (sum(1 for r in rows if r[2] == '*(yes)*'), req))
        x.table(['*(#)*', '*(Component, with a checkbox)*', '*(Is selecting it correct?)*'], rows, 'component', key_col=2)
        fsrc = js_function(js, 'submitChecklist')
        assert 'fb.innerHTML=cf.c;' in fsrc and "if(selectedCorrect===required && selectedWrong===0){" in fsrc
        ent = []
        for e in entries:
            if e[1] == 'c':
                ent.append((e[0], html_text(CL[sid]['c'])))
            else:
                ent.append((e[0], lit(x, 'submitChecklist', e[1], e[2], selectedCorrect='N', required=req, selectedWrong='M', cf_p=CL[sid]['p'])))
        x.feedback(x.with_skip(ent))
    tmpl = '<strong>${selectedCorrect} of ${required} correct defects selected; ${selectedWrong} incorrect.</strong> '
    arch('S15', 4, [('Exactly the three correct components selected', 'c'), ('Otherwise', '} else {', tmpl + '${cf.p}')])
    arch('S18', 5, [('Exactly the three correct components selected', 'c'),
                    ('No correct selection, or two or more incorrect', "else if(sid==='S18' && (selectedCorrect===0 || selectedWrong>=2)){", tmpl + 'Re-read'),
                    ('Otherwise', '} else {', tmpl + '${cf.p}')])

    # ---- S20 type-then-reveal self-assessment
    x = X1(src, f[6], R, 'S20')
    ans = x.sec.by_id('S20-answer')
    fsrc = js_function(js, 's20SelfAssess')
    for b in ans.by_tag('button'):
        band = re.search(r"s20SelfAssess\('(\w+)'\)", b.a['onclick']).group(1)
        assert 'fb.innerHTML=S20_FB.%s;' % band in fsrc
        head = '**%s**: ' % b.T()
        k = x.seek(lambda u: u.kind == 'li' and x.md.body(u).startswith(head), 'self-assessment button %r' % b.T())
        if k is not None:
            got = md_plain(x.md.body(x.md.units[k])[len(head):])
            if got != html_text(K['S20_FB'][band]):
                x.fail('self-assessment %r' % b.T(), 'feedback is not S20_FB.%s' % band)
            else:
                x.bind('feedback', [x.md.units[k].line])
                x.bind('option', [x.md.units[k].line])
    head = '*(Skip for now)* '
    k = x.seek(lambda u: u.kind == 'li' and x.md.body(u).startswith(head) and md_plain(x.md.body(u)[len(head):]) == x.skip_text(), 'skip feedback', adjacent=True, notes=head)
    if k is not None:
        x.bind('feedback', [x.md.units[k].line])

    # ---- multiple choice
    def options(x, group):
        out = []
        for l in group.by_class('mcq-opt'):
            out.append((l.by_tag('input')[0].a['value'], l.by_tag('span')[0].T()))
        x.items([t for _, t in out], 'option')
        return out

    # S23
    x = X1(src, f[7], R, 'S23')
    fsrc = js_function(js, 'submitS23')
    key = re.search(r"const pass = sel\.value==='(\w)'", fsrc).group(1)
    opts = options(x, x.sec.by_id('S23-q'))
    x.note('Correct answer: %s.' % key, 'answer key', adjacent=True, bind='key')
    ok = lit(x, 'submitS23', "fb.className='feedback-box fb-correct'; fb.style.display='block'; fb.innerHTML='", '<strong>Correct.</strong> You named') + ' ' + lit(x, 'submitS23', 'if(pass){', '<strong>Right.</strong>')
    wrong = lit(x, 'submitS23', '} else {', '<strong>Review the rationale and try again.</strong> ')
    assert "+(S23_WRONG_FB[sel.value]||'')" in fsrc and set(K['S23_WRONG_FB']) == {v for v, _ in opts} - {key}
    x.feedback(x.with_skip([('Submitted with no answer selected', val(x, 'submitS23', '!sel')), ('%s, correct' % key, ok)] + [(v, ws(wrong + ' ' + K['S23_WRONG_FB'][v])) for v, _ in opts if v != key]))

    # S30
    x = X1(src, f[9], R, 'S30')
    fsrc = js_function(js, 'submitS30')
    assert "const ok = sel.value===d.ans;" in fsrc and "${letter===d.ans?'Correct':'Incorrect'} (${letter})." in fsrc
    for q, d in K['S30_DATA'].items():
        grp = x.sec.by_id(q.replace('q', '-q'))
        opts = options(x, grp)
        assert [v for v, _ in opts] == list(d['fb']) and d['ans'] in d['fb']
        x.note('Correct answer: %s.' % d['ans'], 'answer key of %s' % q, adjacent=True, bind='key')
        x.feedback([('%s, %s' % ('Correct' if L == d['ans'] else 'Incorrect', L), html_text(t)) for L, t in d['fb'].items()],
                   title='Rationale for each option, shown once all five scenarios are answered correctly')
    x.feedback(x.with_skip([('Submitted before all five scenarios are answered', val(x, 'submitS30', '!qs.every(q=>document.querySelector(`input[name="${q}"]:checked`))')),
                            ('All five correct', lit(x, 'submitS30', 'if(allCorrect){', '<strong>All five hold.')),
                            ('Otherwise', lit(x, 'submitS30', '} else {', '<strong>At least one pairing is off.'))]))

    # S31
    x = X1(src, f[10], R, 'S31')
    fsrc = js_function(js, 'submitS31')
    key = re.search(r"const pass = sel\.value==='(\w)'", fsrc).group(1)
    assert "Option ${letter}${letter==='%s'?' (correct)':''}: ${S31_FB[letter]}" % key in fsrc
    opts = options(x, x.sec.by_id('S31-q'))
    assert [v for v, _ in opts] == list(K['S31_FB'])
    x.note('Correct answer: Option %s.' % key, 'answer key', adjacent=True, bind='key')
    x.feedback([('Option %s%s' % (L, ', correct' if L == key else ''), html_text(t)) for L, t in K['S31_FB'].items()],
               title='Rationale for each option, shown after the correct answer is submitted')
    others = [v for v, _ in opts if v != key]
    x.feedback(x.with_skip([('Submitted with no option selected', val(x, 'submitS31', '!sel')),
                            ('%s, correct' % key, lit(x, 'submitS31', 'if(pass){', '<strong>Correct, Option D.')),
                            (', '.join(others[:-1]) + ' or ' + others[-1], lit(x, 'submitS31', '} else {', '<strong>This option fails on one decision.'))]))


SPECS = {
    'claude-platform-solution-design': m1,
    'enterprise-integration-production': m2,
    'responsible-ai-safety-risk-for-architects': m3,
    'developer-productivity-enablement': m5,
    'stakeholder-engagement-lifecycle-gtm': m4,
}


def source_exercises(src):
    """checkpoint screens of the module, found twice: in the DOM (a lesson screen with a Skip or Check button) and
    in the script (the CHECKPOINTS list, or the SCREENS entries flagged checkpoint)"""
    skipped = set(src.quiz) | {'CERT'}
    dom = [sid for sid, sec in src.screen.items() if sid not in skipped and (sec.by_class('skip-btn') or sec.by_class('check-btn'))]
    try:
        script = js_eval(src.js, ['CHECKPOINTS'])['CHECKPOINTS']
    except KeyError:
        script = [x['id'] for x in src.SCREENS if x.get('checkpoint')]
    return dom, [s for s in script if s not in skipped]


def check(src, secfile, R):
    spec = SPECS.get(src.slug)
    if spec is None:
        R.err('d', src.slug, 'exercises', 'no exercise spec for this module')
        return
    n0 = len(R.binds)
    spec(src, secfile, R)
    # every checkpoint of the source (DOM and script) must have verified items
    done = {}
    for b in R.binds[n0:]:
        if b['ex'].startswith('exercise '):
            done[b['ex'].split()[1]] = done.get(b['ex'].split()[1], 0) + 1
    dom, script = source_exercises(src)
    if sorted(dom) != sorted(script):
        R.err('d', src.slug, 'exercises', 'the page markup has checkpoints %s, its script lists %s' % (sorted(dom), sorted(script)))
    want = sorted(set(dom) | set(script))
    if not want or not done:
        R.err('d', src.slug, 'exercises', '%d checkpoints found in the source, %d verified: nothing was checked' % (len(want), len(done)))
    for sid in want:
        if sid not in done:
            R.err('d', src.slug, 'exercise %s' % sid, 'checkpoint screen has no verified exercise items')
    for sid in sorted(set(done) - set(want)):
        R.err('d', src.slug, 'exercise %s' % sid, 'verified as an exercise but the source has no checkpoint on this screen')
    if len(set(done) & set(want)) != len(want):
        R.err('d', src.slug, 'exercises', '%d of the %d checkpoints of the source verified' % (len(set(done) & set(want)), len(want)))
    R.note('exercises: %d verified locations in %d exercises; the source has %d checkpoints (markup %d, script %d)'
           % (sum(done.values()), len(done), len(want), len(dom), len(script)))


KEY_RX = re.compile(r'\bcorrect\b|\bincorrect\b|\banswer key\b|\bverdict\b|^(yes|no)$|\bright\b|\bwrong\b', re.I)


def check_keynotes(src, secfile, R):
    """every editor note that reads like an answer key / verdict must be one that an exercise spec verified verbatim on
    that very line -- a second (contradictory) annotation next to an item is on no such list"""
    for i, md in secfile.items():
        for u in md.units:
            if u.kind in ('code', 'comment', 'blank', 'sep'):
                continue
            raw = ' | '.join(u.cells) if u.kind == 'tr' else u.raw
            allowed = list(R.keynotes.get((md.name, u.line), []))
            for n in md.notes(raw):
                if n in allowed:
                    allowed.remove(n)
                elif KEY_RX.search(n):
                    R.err('d', '%s:%d' % (md.name, u.line), 'annotation *(%s)*' % n[:70],
                          'reads like an answer key or verdict but is not the annotation verified for this line (exactly one per item, equal to the key of the script)')


# ---------------------------------------------------------------- display audit
SELECTOR_CALL = re.compile(r'(?:querySelector(?:All)?|getElementById|closest|matches|classList\.\w+|createElement|setAttribute|getAttribute|removeAttribute|addEventListener|getItem|setItem|removeItem|includes|startsWith|replace|split|join|indexOf|toLocaleString|toFixed)\($')
NONDISPLAY_ASSIGN = re.compile(r'\.(?:className|id|cssText|href|type|name|value|draggable|style\.\w+|dataset\.\w+)\s*\+?=(?!=)')


# selectors, class lists and style strings are not text: `#id .class`, `input[name=..]`, `a-b c-d`, `x:y;`, `var(--x)`
CODEISH = re.compile(r'(?:^| )[.#\[][\w-]|\[[\w-]+[\^$*]?=|var\(--|^[\w-]+:[^ ]|^(?=.*-)[a-z][\w-]*(?: [a-z][\w-]*)*$')


def _spans(js):
    funcs, consts = [], []
    for m in re.finditer(r'\bfunction (\w+)\s*\(', js):
        if any(a <= m.start() < b for _, a, b in funcs):
            continue
        try:
            funcs.append((m.group(1), m.start(), m.start() + len(js_function(js[m.start():], m.group(1)))))
        except (ValueError, KeyError):
            pass
    for m in re.finditer(r'(?m)^[ \t]*const (\w+)\s*=\s*', js):
        if any(a <= m.start() < b for _, a, b in funcs):
            continue
        try:
            consts.append((m.group(1), m.start(), m.end() + len(js_const(js[m.start():], m.group(1)))))
        except KeyError:
            pass
    return funcs, consts


def _statement(js, i, lo):
    """source text from the start of the statement that holds position i up to i"""
    j = max(js.rfind(';', lo, i), js.rfind('{', lo, i), js.rfind('}', lo, i), lo)
    while True:                      # `${...}` braces and literals may hold these characters: step back over template parts
        seg = js[j:i]
        if seg.count('`') % 2 == 0 or j <= lo:
            return seg
        j = max(js.rfind(';', lo, j), js.rfind('{', lo, j), js.rfind('}', lo, j), lo)


def _segments(lit):
    import html as _h
    t = re.sub(r'\$\{[^}]*\}', '\x00', lit)
    t = re.sub(r'<button.*?</button>', '\x00', t, flags=re.S)
    t = re.sub(r'<(?:br|/?p|/?div|/?li|/?ul|/?ol|/?h\d)\b[^>]*>', '\x00', t)
    out = []
    for x in t.split('\x00'):
        x = ws(_h.unescape(html_text(x)))
        x = x.strip(' :+')
        if re.search(r'[A-Za-z]{2,}', x):
            out.append(x)
    return out


def display_literals(src):
    """every string literal of the page script that can end up on screen: [(position, function, const, screen id,
    is it in a display statement, [text segments])]. A literal counts when it is written by a display statement
    (an fb(...) call, an assignment to innerHTML / textContent, a confirm/alert) or when it reads like prose (three
    words or more) and is not a selector, class name, style or other attribute value."""
    js = src.js
    funcs, consts = _spans(js)
    out = []
    for i, lit in js_lits(js):
        fn = next(((n, a, b) for n, a, b in funcs if a <= i < b), None)
        cn = None if fn else next(((n, a, b) for n, a, b in consts if a <= i < b), None)
        lo = (fn or cn or (None, max(0, i - 2000), 0))[1]
        st = _statement(js, i, lo)
        depth_tail = re.findall(r'[\w.]+\($', re.sub(r'\([^()]*\)', '', re.sub(r'\([^()]*\)', '', st)))
        call = st
        while True:                     # innermost unclosed call before the literal
            new = re.sub(r'\([^()]*\)', '', call)
            if new == call:
                break
            call = new
        opened = re.findall(r'([\w.]+)\(', call)
        callee = opened[-1] if opened else ''
        if SELECTOR_CALL.search(callee + '(') or NONDISPLAY_ASSIGN.search(call) and not re.search(r'\.(?:innerHTML|textContent)\s*\+?=', call):
            continue
        display = bool(re.search(r'\.(?:innerHTML|textContent)\s*\+?=(?!=)', call)) or callee in ('fb', 'confirm', 'alert')
        if callee == 'fb':
            tail = call[call.rfind('fb(') + 3:]
            if re.sub(r'`[^`]*`|\'[^\']*\'|"[^"]*"', '', tail).count(',') < 2:
                continue                # fb(element id, CSS class, ...): the first two arguments are not text
        segs = _segments(lit)
        if not display:
            segs = [s for s in segs if len(re.findall(r'[A-Za-z]{2,}', s)) >= 3 and ' ' in s and not CODEISH.search(s)]
        if not segs:
            continue
        # which screen: nearest `sid==='Sxx'` test or `Sxx...:` key before the literal, else the function / const name
        sid = None
        ms = list(re.finditer(r"sid\s*===?\s*'(S\d\d)'|\b(S\d\d)\w*['\"]?\s*:", js[lo:i]))
        if ms and (cn or i - (lo + ms[-1].end()) < 700):
            sid = ms[-1].group(1) or ms[-1].group(2)
        if sid is None:
            m = re.search(r'[sS](\d\d)', (fn or cn or ('',))[0])
            sid = 'S' + m.group(1) if m else None
        if sid not in src.screen:
            sid = None
        out.append((i, fn[0] if fn else None, cn[0] if cn else None, sid, display, segs, st))
    return out


def _calls(src, func):
    """screen ids passed to `func('Sxx'...)` anywhere in the page"""
    return set(re.findall(r"\b%s\('(S\d\d)'" % func, src.html))


def exempt(src, fn, cn, sid, seg, st):
    """reason why a script string never shows on a lesson screen (each reason is re-proved against the page), or None"""
    js, html = src.js, src.html
    if cn in ('SECTIONS', 'SCREENS'):
        return 'navigation menu label (sections and screen titles are checked as README index and headings)'
    if sid in src.quiz or re.search(r'quiz', (fn or cn or ''), re.I):
        return 'module quiz (not included: %s)' % ', '.join(src.quiz)
    name = fn or cn
    if fn and len(re.findall(r'\b%s\b' % re.escape(fn), html)) == 1:
        return 'unreachable: function %s() is defined but never called or wired to a control' % fn
    if cn and fn is None:
        uses = [m.start() for m in re.finditer(r'\b%s\b' % re.escape(cn), js)]
        funcs, _ = _spans(js)
        holders = {n for u in uses[1:] for n, a, b in funcs if a <= u < b}
        if uses[1:] and holders and all(len(re.findall(r'\b%s\b' % re.escape(h), html)) == 1 for h in holders) and all(any(a <= u < b for _, a, b in funcs) for u in uses[1:]):
            return 'unreachable: constant %s is only read by %s(), which is never called' % (cn, '(), '.join(sorted(holders)))
    # generic fallbacks `X[sid] || {...}` / final `else` branches for screens that never call the function
    if fn in ('submitBucket', 'submitChecklist', 'submitMatch'):
        callers = _calls(src, fn)
        f = js_function(js, fn)
        if fn == 'submitBucket' and seg.startswith('correct. Items highlighted') and callers and \
                re.search(r"if\(sid==='S04'\) fb\.innerHTML=`[^`]*`;\s*else if\(sid==='S09'\) fb\.innerHTML=`[^`]*`;\s*else fb\.innerHTML=`[^`]*Items highlighted", f) and callers <= {'S04', 'S09'}:
            return 'unreachable: final else of submitBucket() for screens other than S04/S09; only %s call it' % ', '.join(sorted(callers))
        for const, pat in (('CL_FB', r"const cf = CL_FB\[sid\] \|\| \{[^}]*%s"), ('MATCH_FB', r"const fbm = MATCH_FB\[sid\] \|\| \{[^}]*%s")):
            if re.search(pat % re.escape(seg[:14]), f):
                keys = set(re.findall(r'(?m)^\s*(S\d\d):\{', js_const(f if const == 'CL_FB' else js, const)))
                if callers and callers <= keys:
                    return 'unreachable: fallback used when %s has no entry for the screen; every caller (%s) has one' % (const, ', '.join(sorted(callers)))
    if cn == 'MATCH_FB' and sid:
        sets = {s_.a.get('data-set', '1') for s_ in src.screen[sid].by_class('match-select')}
        blk = re.search(r"%s:\{.*?\n  \}" % sid, js_const(js, 'MATCH_FB'), re.S)
        inc = re.search(r"incorrect:'((?:[^'\\]|\\.)*)'", blk.group(0)) if blk else None
        if inc and seg[:25] in html_text(inc.group(1).replace("\\'", "'")) and len(sets) == 1 and 'setsOff>1 ? fbm.incorrect : fbm.partial' in js:
            return 'unreachable: MATCH_FB.%s.incorrect needs misses in more than one set, %s has a single set' % (sid, sid)
    # overwritten in the same block before the browser can paint it
    m = re.search(r"getElementById\('(\w+)'\)\.innerHTML\s*=\s*$", st.rstrip('`\'" \n'))
    if m and fn:
        f = js_function(js, fn)
        k = f.find(seg[:20])
        nxt = re.match(r"[^;]*;\s*fb\('%s'," % m.group(1), f[f.find('`', k):] if k >= 0 else '')
        if k >= 0 and re.search(r"`;\s*fb\('%s'," % m.group(1), f[k:k + 400]):
            return 'never visible: written to #%s and replaced by the fb(\'%s\', ...) call that follows in the same block' % (m.group(1), m.group(1))
    # chrome: the function only touches elements outside the lesson screens / is wired only to controls outside them
    lesson_ids, lesson_handlers, other_handlers = _lesson(src)
    if fn:
        f = js_function(js, fn)
        fids = set(re.findall(r"getElementById\('([\w-]+)'\)", f))
        if fids and not (fids & lesson_ids) and fn not in lesson_handlers:
            return 'page chrome: %s() only touches elements outside the lesson screens (#%s)' % (fn, ', #'.join(sorted(fids)[:4]))
        if fn in other_handlers and fn not in lesson_handlers:
            return 'page chrome: %s() is wired only to a control outside the lesson screens' % fn
    # chrome: the statement writes to an element outside the lesson screens
    ids = re.findall(r"getElementById\('([\w-]+)'\)", st)
    var = re.match(r'\s*(?:if\s*\([^)]*\)\s*)?(\w+)\.(?:innerHTML|textContent)', st.strip().split('\n')[-1])
    if not ids and var and fn:
        f = js_function(js, fn)
        ids = re.findall(r"(?:const|let|var)\s+%s\s*=\s*document\.getElementById\('([\w-]+)'\)" % var.group(1), f) or \
            re.findall(r"\b%s\s*=\s*document\.getElementById\('([\w-]+)'\)" % var.group(1), f)
    if ids:
        lesson = {n.a['id'] for s_, sec in src.screen.items() if s_ != 'CERT' and s_ not in src.quiz for n in sec.walk() if n.a.get('id')}
        if not any(x in lesson for x in ids):
            return 'page chrome: written to #%s, which is outside the lesson screens (navigation, progress, completion screen)' % ids[-1]
    return src.cfg.get('display_exempt', lambda *a: None)(src, fn, cn, sid, seg, st)


_lesson_cache = {}


def _lesson(src):
    """(ids of elements inside lesson screens, function names used by handlers inside them, names used by handlers elsewhere)"""
    if src.slug not in _lesson_cache:
        inside = set()
        ids, h_in = set(), set()
        for s_, sec in src.screen.items():
            if s_ == 'CERT' or s_ in src.quiz:
                continue
            for n in sec.walk():
                inside.add(id(n))
                if n.a.get('id'):
                    ids.add(n.a['id'])
                for a, v in n.a.items():
                    if a.startswith('on') and v:
                        h_in |= set(re.findall(r'\b([A-Za-z_]\w*)\(', v))
        h_out = set()
        for n in src.dom.walk():
            if id(n) not in inside:
                for a, v in n.a.items():
                    if a.startswith('on') and v:
                        h_out |= set(re.findall(r'\b([A-Za-z_]\w*)\(', v))
        _lesson_cache[src.slug] = (ids, h_in, h_out)
    return _lesson_cache[src.slug]


def check_display(src, secfile, R):
    hay = {i: md.stream(calc=True) for i, md in secfile.items()}
    allhay = ' \n '.join(hay.values())
    secof = {sid: i for i, (label, ids) in enumerate(src.sections) for sid in ids}
    n = 0
    seen = set()
    for pos, fn, cn, sid, display, segs, st in display_literals(src):
        for seg in segs:
            n += 1
            where = hay.get(secof.get(sid)) if sid else None
            if (seg in where) if where is not None else (seg in allhay):
                continue
            why = exempt(src, fn, cn, sid, seg, st)
            line = src.html.count('\n', 0, src.html.find(seg[:30])) + 1 if seg[:30] in src.html else 0
            if why:
                if (seg, why) not in seen:
                    seen.add((seg, why))
                    R.note('script string not written out (page line %d, %s): %r -- %s' % (line, fn or cn, seg[:60], why))
                continue
            f = secfile[secof[sid]].name if sid and secof.get(sid) in secfile else src.slug
            R.err('d', f, 'script string %r (page line %d, in %s%s)' % (seg[:80], line, fn or cn or 'top-level code', ', screen %s' % sid if sid else ''),
                  'a string the page can display is not written out verbatim%s' % (' in the file of its screen' if sid else ''))
    R.note('display audit: %d text segments of script strings checked' % n)
