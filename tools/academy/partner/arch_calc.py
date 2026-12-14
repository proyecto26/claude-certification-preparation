"""Check (e) of check_arch.py, and the single place where a calculator write-up is defined.

For each calculator this module holds
  * how its controls are read from the DOM (label, kind, values/range, step, default),
  * the script source that is quoted (the rate constants and the whole update function, verbatim),
  * the formulas in plain terms (STATEMENTS) next to the same formulas as Python (formula()),
  * the layout of the results table.
writeup() renders the Markdown block (used by the generators); check() rebuilds every part from the saved page,
runs the module's own function with node on a stub DOM and compares:
  - controls table, formula block (byte-identical script text) and statements present and exact,
  - every cell of the results table against the node run,
  - formula() against the node run for N_RANDOM random configurations (all controls, including volume).
"""
import re, json, random
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR

N_RANDOM = 200


def _c():
    import sys
    return sys.modules.get('check_arch') or sys.modules['__main__']


def half_up(x, places=0):
    q = Decimal(1).scaleb(-places)
    return Decimal(x).quantize(q, rounding=ROUND_HALF_UP)


def js_round(x):
    """Math.round: floor(x + 0.5) on the double"""
    return int((Decimal(x + 0.5)).to_integral_value(rounding=ROUND_FLOOR))


def group(n):
    return format(int(n), ',')


def fixed1(x):
    return '%s' % half_up(x, 1)


# ------------------------------------------------------------------ Module 2, S07
class M2:
    slug, sid = 'enterprise-integration-production', 'S07'
    func, consts = 'calcUpdate', ['CALC_RATES']
    tiers = ['haiku', 'sonnet', 'opus']
    STATEMENTS = [
        'calls per month = 50,000 × call-volume multiplier',
        'rates per million tokens (input / output / cache read) and base latency: Haiku 4.3556 / 12.289 / 0.43556, 1.6 s; Sonnet 5.143 / 25.71 / 0.5143, 2.9 s; Opus 34.29 / 171.4 / 3.429, 4.5 s',
        'effective output tokens = 400 + 0.35 × (max_tokens cap − 512) when the cap is 512 or more; below 512 it is the smaller of 400 and the cap',
        'system-prompt cost = 5,000 tokens × the cache-read rate with prompt caching on, × the input rate with it off',
        'user-input cost = 300 tokens × the input rate; output cost = effective output tokens × the output rate',
        'cost per call = (system-prompt cost + user-input cost + output cost) ÷ 1,000,000',
        'Est. monthly cost = calls per month × cost per call, shown rounded to whole dollars',
        'p95 latency = base latency × (effective output tokens ÷ 400) × 0.85 with prompt caching on (× 1 with it off), shown with one decimal',
    ]
    VOLUME_NOTE = ('Volume: calls per month = 50,000 × the multiplier (0.5 to 3 in steps of 0.1), so the unrounded monthly cost is the 1.0× cost '
                   'times the multiplier; p95 latency does not depend on the multiplier. The table shows rounded dollars: multiply before rounding.')
    RESULT_NOTE = 'Readouts for every model tier × prompt caching × max_tokens cap at call volume 1.0×, from a run of the script above; each cell is Est. monthly cost · p95 latency'

    def __init__(s, src):
        C = _c()
        s.src = src
        s.rates = C.js_eval(src.js, ['CALC_RATES'])['CALC_RATES']
        sec = src.screen[s.sid]
        s.box = sec.by_class('calc-controls')[0]

    def controls(s):
        rows = []
        for row in s.box.by_class('calc-row'):
            lab = row.by_tag('label')[0]
            name = _c().ws(''.join(k for k in lab.c if isinstance(k, str)))
            shown = [k.T() for k in lab.kids()]
            sel = row.by_tag('select')
            inp = row.by_tag('input')
            if sel:
                opts = sel[0].by_tag('option')
                rows.append([name, '*(dropdown)*', ', '.join(o.T() for o in opts), '', [o.T() for o in opts if 'selected' in o.a][0]])
            elif inp[0].a.get('type') == 'checkbox':
                on = row.by_class('calc-toggle-label')[0].T()
                assert 'checked' in inp[0].a and on == 'On'
                rows.append([name, '*(checkbox)*', '%s, *(off)*' % on, '', on])
            else:
                a = inp[0].a
                assert a.get('type') == 'range'
                rows.append([name, '*(slider)*', '*(min)* %s, *(max)* %s' % (a['min'], a['max']), a['step'], '%s *(shown as)* %s' % (a['value'], shown[0]) if shown and shown[0] != a['value'] else a['value']])
        return rows

    def readouts(s):
        out = []
        for r in s.src.screen[s.sid].by_class('calc-readout'):
            out.append([r.by_class(c)[0].T() for c in ('calc-readout-label', 'calc-readout-value', 'calc-readout-target')])
        return ['*(Readout)*', '*(Value at the defaults)*', '*(Target)*'], out

    def quoted(s):
        C = _c()
        js = s.src.js
        m = re.search(r'^const CALC_RATES = ', js, re.M)
        const = 'const CALC_RATES = ' + C.js_const(js, 'CALC_RATES') + ';'
        return const + '\n' + C.js_function(js, s.func)

    def caps(s):
        a = [i for i in s.box.by_tag('input') if i.a.get('id') == 'calcMaxTokens'][0].a
        return list(range(int(a['min']), int(a['max']) + 1, int(a['step'])))

    def vols(s):
        a = [i for i in s.box.by_tag('input') if i.a.get('id') == 'calcVolume'][0].a
        n = round((float(a['max']) - float(a['min'])) / float(a['step']))
        return ['%g' % round(float(a['min']) + k * float(a['step']), 1) for k in range(n + 1)]

    def formula(s, cfg):
        tier, cache, cap, vol = cfg
        r = s.rates[tier]
        calls = 50000 * float(vol)
        eff = 400 + max(0, cap - 512) * 0.35 if cap >= 512 else min(400, cap)
        system = 5000 * r['cacheRead'] if cache else 5000 * r['input']
        cost = calls * ((system + 300 * r['input'] + eff * r['output']) / 1e6)
        lat = r['latencyBase'] * (eff / 400) * (0.85 if cache else 1)
        return ['$' + group(js_round(cost)), fixed1(lat) + 's']

    def harness(s, cfgs):
        body = ''.join("els={calcTier:{value:%s},calcCache:{checked:%s},calcMaxTokens:{value:%s},calcVolume:{value:%s}};calcUpdate();out.push([els.calcCost.textContent,els.calcLatency.textContent]);\n"
                       % (json.dumps(t), 'true' if c else 'false', json.dumps(str(cap)), json.dumps(str(v))) for t, c, cap, v in cfgs)
        return "let els={};const document={getElementById:id=>els[id]||(els[id]={})};const out=[];\n" + \
            re.sub(r'\ncalcUpdate\(\);', '', s.quoted()) + '\n' + body + 'process.stdout.write(JSON.stringify(out));'

    def random_cfgs(s, rnd):
        return [(rnd.choice(s.tiers), rnd.choice([True, False]), rnd.choice(s.caps()), rnd.choice(s.vols())) for _ in range(N_RANDOM)]

    def grid(s):
        cols = [(t, c) for t in s.tiers for c in (True, False)]
        head = ['*(Max_tokens cap)*'] + ['*(%s, caching %s)*' % (t.capitalize(), 'on' if c else 'off') for t, c in cols]
        cfgs = [(t, c, cap, '1') for cap in s.caps() for t, c in cols]
        return head, [str(cap) for cap in s.caps()], len(cols), cfgs

    def cell(s, res):
        return '%s · %s' % tuple(res)


# ------------------------------------------------------------------ Module 1, S23
class M1:
    slug, sid = 'claude-platform-solution-design', 'S23'
    func = 'calcS23'
    STATEMENTS = [
        'price per million tokens (input / output): Opus $15 / $75, Sonnet $3 / $15, Haiku $1 / $5',
        'input tokens per call = 8,000 with the monolithic context strategy, 2,500 with the progressive one',
        'output tokens per call = 600, plus 2,000 with extended thinking on',
        'cost per call = input tokens ÷ 1,000,000 × input price + output tokens ÷ 1,000,000 × output price',
        'Estimated monthly cost = cost per call × calls per day × 30, shown rounded to whole dollars',
        'Median latency = base latency (Opus 1,900 ms, Sonnet 1,100 ms, Haiku 600 ms) + 300 ms with the monolithic strategy + 1,500 ms with extended thinking on, shown in seconds with one decimal',
    ]
    VOLUME_NOTE = ('Volume: the monthly cost is proportional to calls per day (a number field, 0 or more, step 1,000; default 10,000), so for another volume '
                   'multiply the cost below by calls per day ÷ 10,000; median latency does not depend on the volume.')
    RESULT_NOTE = 'Readouts for every model tier × context strategy × extended thinking setting at the default 10,000 calls per day, from a run of the script above'

    def __init__(s, src):
        s.src = src
        sec = src.screen[s.sid]
        s.box = [d for d in sec.by_tag('div') if d.by_tag('select') and not any(k.tag == 'div' and k.by_tag('select') for k in d.kids())][0]
        s.labels = s.box.by_tag('label')
        f = s.quoted()
        m = re.search(r"const price=\{opus:\{i:(\d+),o:(\d+)\},sonnet:\{i:(\d+),o:(\d+)\},haiku:\{i:(\d+),o:(\d+)\}\};", f)
        p = [int(x) for x in m.groups()]
        s.price = {'opus': p[0:2], 'sonnet': p[2:4], 'haiku': p[4:6]}
        m = re.search(r"const base=\{opus:(\d+),sonnet:(\d+),haiku:(\d+)\};", f)
        s.base = dict(zip(['opus', 'sonnet', 'haiku'], map(int, m.groups())))

    def _opts(s, sid):
        sel = [x for x in s.box.by_tag('select') if x.a['id'] == sid][0]
        return [(o.a['value'], o.T()) for o in sel.by_tag('option')]

    def controls(s):
        rows = []
        for lab in s.labels:
            name = _c().ws(''.join(k for k in lab.c if isinstance(k, str)))
            sel, inp = lab.by_tag('select'), lab.by_tag('input')
            if sel:
                opts = sel[0].by_tag('option')
                rows.append([name, '*(dropdown)*', ', '.join(o.T() for o in opts), '', [o.T() for o in opts if 'selected' in o.a][0]])
            else:
                a = inp[0].a
                assert a.get('type') == 'number'
                rows.append([name, '*(number field)*', '*(min)* %s' % a['min'], a['step'], a['value']])
        return rows

    def readouts(s):
        outs = s.box.p.kids()[s.box.p.kids().index(s.box) + 1]
        labs = [d.kids()[0].T() for d in outs.kids()]
        dflt = s.run([s.default()])[0]
        return ['*(Readout)*', '*(Value at the defaults)*'], [[l, v] for l, v in zip(labs, dflt)]

    def default(s):
        d = {}
        for sid in ('s23-model', 's23-ctx', 's23-think'):
            sel = [x for x in s.box.by_tag('select') if x.a['id'] == sid][0]
            d[sid] = [o.a['value'] for o in sel.by_tag('option') if 'selected' in o.a][0]
        vol = [x for x in s.box.by_tag('input')][0].a['value']
        return (d['s23-model'], d['s23-ctx'], d['s23-think'], vol)

    def quoted(s):
        return _c().js_function(s.src.js, s.func)

    def formula(s, cfg):
        m, ctx, think, vol = cfg
        try:
            v = max(0.0, float(vol))
        except ValueError:
            v = 0.0
        intok = 8000 if ctx == 'mono' else 2500
        outtok = 600 + (2000 if think == 'on' else 0)
        per_call = intok / 1e6 * s.price[m][0] + outtok / 1e6 * s.price[m][1]
        monthly = per_call * v * 30
        lat = s.base[m] + (300 if ctx == 'mono' else 0) + (1500 if think == 'on' else 0)
        return ['$' + group(half_up(monthly)) + '/mo', fixed1(lat / 1000) + 's']

    def harness(s, cfgs):
        body = ''.join("els={'s23-model':{value:%s},'s23-ctx':{value:%s},'s23-think':{value:%s},'s23-vol':{value:%s}};calcS23();out.push([els['s23-cost'].textContent,els['s23-lat'].textContent]);\n"
                       % tuple(json.dumps(str(x)) for x in c) for c in cfgs)
        return "let els={};const document={getElementById:id=>els[id]||(els[id]={})};const out=[];\n" + s.quoted() + '\n' + body + 'process.stdout.write(JSON.stringify(out));'

    def run(s, cfgs):
        return json.loads(_c().node(s.harness(cfgs)))

    def random_cfgs(s, rnd):
        out = []
        for k in range(N_RANDOM):
            vol = rnd.choice([str(rnd.randrange(0, 300) * 1000), str(rnd.randrange(0, 500000)), '%.2f' % rnd.uniform(0, 90000), '0', ''])
            out.append((rnd.choice(['opus', 'sonnet', 'haiku']), rnd.choice(['mono', 'prog']), rnd.choice(['off', 'on']), vol))
        return out

    def grid(s):
        names = {}
        for sid in ('s23-model', 's23-ctx', 's23-think'):
            names.update(dict(s._opts(sid)))
        rows, cfgs = [], []
        for m, _ in s._opts('s23-model'):
            for ctx, _ in s._opts('s23-ctx'):
                for th, _ in s._opts('s23-think'):
                    rows.append([names[m], names[ctx], names[th]])
                    cfgs.append((m, ctx, th, s.default()[3]))
        labs = [l for l, _ in s.readouts()[1]]
        return ['*(Model tier)*', '*(Context strategy)*', '*(Extended thinking)*'] + labs, rows, 2, cfgs

    def cell(s, res):
        return res


M2.run = M1.run
CALCS = {M1.slug: M1, M2.slug: M2}


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows])


def parts(calc):
    """[(item name, Markdown block)] of the write-up, in order"""
    C = _c()
    out = [('opening marker', C.CALC_OPEN),
           ('controls note', '*(Controls: every input of the calculator)*'),
           ('controls table', table(['*(Control)*', '*(Kind)*', '*(Values)*', '*(Step)*', '*(Default)*'], calc.controls())),
           ('readouts table', table(*calc.readouts())),
           ('formula note', '*(Script logic, quoted from the module page: the constants and the function that fills the readouts)*'),
           ('formula block', '```js\n' + calc.quoted() + '\n```'),
           ('formula statements note', '*(The same formulas in plain terms; this wording is not on the page, the script block above is)*'),
           ('formula statements', '\n'.join('- *(%s)*' % x for x in calc.STATEMENTS)),
           ('results note', '*(%s)*' % calc.RESULT_NOTE)]
    head, rowheads, per, cfgs = calc.grid()
    res = calc.run(cfgs)
    rows = []
    for k, rh in enumerate(rowheads):
        chunk = res[k * (len(cfgs) // len(rowheads)):(k + 1) * (len(cfgs) // len(rowheads))]
        cells = []
        for r in chunk:
            c = calc.cell(r)
            cells += c if isinstance(c, list) else [c]
        rows.append((rh if isinstance(rh, list) else [rh]) + cells)
    out += [('results table', table(head, rows)), ('volume note', '*(%s)*' % calc.VOLUME_NOTE), ('closing marker', C.CALC_CLOSE)]
    return out


def writeup(src):
    """Markdown blocks of the calculator write-up for the module (for the generators)"""
    return [b for _, b in parts(CALCS[src.slug](src))]


_cache = {}
VALUE_RX = re.compile(r'\$?[\d.,]+(?:/mo|s|×)?(?: · [\d.]+s)?')
NOTE_LINE = re.compile(r'(?:- )?\*\((?:(?!\)\*).)+\)\*')


def check(src, idx, md, R):
    C = _c()
    cls = CALCS.get(src.slug)
    has = [k for k, l in enumerate(md.lines) if l.strip() == C.CALC_OPEN]
    if cls is None or cls.sid not in src.sections[idx][1]:
        if has:
            R.err('e', '%s:%d' % (md.name, has[0] + 1), 'calculator write-up', 'this section has no calculator in the source')
        return
    where = md.name
    if src.slug not in _cache:
        calc = cls(src)
        problems = []
        cfgs = calc.random_cfgs(random.Random(20261211))
        got = calc.run(cfgs)
        for cfg, g in zip(cfgs, got):
            if calc.formula(cfg) != g:
                problems.append('documented formula gives %r, the script gives %r for configuration %r' % (calc.formula(cfg), g, cfg))
        _cache[src.slug] = (calc, parts(calc), problems, len(cfgs))
    calc, want, problems, n = _cache[src.slug]
    for p in problems[:5]:
        R.err('e', where, 'calculator %s formula' % cls.sid, p)
    if len(has) != 1 or sum(1 for l in md.lines if l.strip() == C.CALC_CLOSE) != 1:
        R.err('e', where, 'calculator %s write-up' % cls.sid, 'missing (no single block between the calculator markers)')
        return
    a = has[0]
    b = [k for k, l in enumerate(md.lines) if l.strip() == C.CALC_CLOSE][0]
    blocks, cur, start, fence = [], [], a, False
    for k in range(a, b + 1):
        l = md.lines[k]
        if l.startswith('```'):
            fence = not fence
        if not l.strip() and not fence:
            if cur:
                blocks.append((start, '\n'.join(cur)))
            cur = []
            continue
        if not cur:
            start = k
        cur.append(l)
    if cur:
        blocks.append((start, '\n'.join(cur)))
    got = {}
    used = set()
    pos = 0
    for name, block in want:
        hit = next((k for k in range(pos, len(blocks)) if blocks[k][1] == block), None)
        if hit is not None:
            pos = hit + 1
            used.add(hit)
            if block.startswith('|'):
                R.claimed.add((md.name, blocks[hit][0] + 1))
            continue
        # not found verbatim: report as precisely as possible
        cand = blocks[pos] if pos < len(blocks) else None
        if name.endswith('table') and cand and cand[1].startswith('|') and cand[1].split('\n')[0] == block.split('\n')[0]:
            wl, gl = block.split('\n'), cand[1].split('\n')
            if len(wl) != len(gl):
                R.err('e', '%s:%d' % (where, cand[0] + 1), 'calculator %s %s' % (cls.sid, name), '%d rows, expected %d' % (len(gl) - 2, len(wl) - 2))
            for i, (x, y) in enumerate(zip(wl, gl)):
                if x != y:
                    R.err('e', '%s:%d' % (where, cand[0] + 1 + i), 'calculator %s %s' % (cls.sid, name), 'row is %r, the source/script gives %r' % (y[:90], x[:90]))
            pos += 1
        elif name == 'formula block' and cand and cand[1].startswith('```'):
            R.err('e', '%s:%d' % (where, cand[0] + 1), 'calculator %s formula block' % cls.sid, 'not the verbatim script text (constants + %s())' % cls.func)
            pos += 1
        elif name == 'formula statements' and cand and cand[1].startswith('- '):
            for x, y in zip(block.split('\n'), cand[1].split('\n') + [''] * 20):
                if x != y:
                    R.err('e', '%s:%d' % (where, cand[0] + 1), 'calculator %s formula statement' % cls.sid, 'is %r, expected %r' % (y[:80], x[:80]))
            pos += 1
        else:
            R.err('e', where, 'calculator %s %s' % (cls.sid, name), 'missing from the write-up')
    # the words of the generated tables: outside editor notes a cell holds page text or a value (a number, an amount,
    # a duration) -- kinds of controls and other descriptions of the form are editor notes
    corpus = src.section_corpus(idx)
    for name, block in want:
        if not name.endswith('table'):
            continue
        for row in block.split('\n'):
            if set(row) <= set('|-'):
                continue
            for cell in C.split_row(row):
                for piece in md.strip_notes(cell, '\x02').split('\x02'):
                    for x in piece.split(', '):
                        x = C.md_plain(x)
                        if x and not VALUE_RX.fullmatch(x) and not C.reverse_ok(src, corpus, x):
                            R.err('e', where, 'calculator %s %s' % (cls.sid, name), 'cell text %r is neither page text nor a value: descriptions of the form belong in an *( ... )* note' % x[:60])
    # every other line of the region must be an editor note: nothing unmarked may sit between the expected parts
    expected = set()
    for k in used:
        expected.update(range(blocks[k][0], blocks[k][0] + blocks[k][1].count('\n') + 1))
    for name, block in want:
        if name == 'formula statements':            # each statement is an authored paraphrase: it must be a note
            for x in block.split('\n'):
                if not NOTE_LINE.fullmatch(x):
                    R.err('e', where, 'calculator %s formula statement' % cls.sid, '%r is not written as an editor note' % x[:60])
    fence = False
    for k in range(a + 1, b):
        l = md.lines[k]
        if k in expected or not l.strip():
            continue
        if not NOTE_LINE.fullmatch(l.strip()):
            R.err('e', '%s:%d' % (where, k + 1), 'calculator %s write-up' % cls.sid,
                  'line %r is neither an expected part of the write-up (controls table, readouts table, script block, formula lines, results table, notes) nor an *( ... )* editor note' % l[:70])
    R.note('%s: calculator %s: formula reproduced the script on %d random configurations; %d write-up parts compared' % (md.name, cls.sid, n, len(want)))
