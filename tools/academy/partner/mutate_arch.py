#!/usr/bin/env python3
"""Self-test of check_arch.py: corrupt a temporary copy of each module folder in one specific way and assert that the
strict checker fails. Prints caught / MISSED per mutation; exit 1 if any mutation is missed (or the clean copy fails).

    python3 mutate_arch.py [<slug> [<folder>]] ... [-v]

<slug> is the name of the saved page, <folder> the module folder (absolute path or a name under REPO/Claude_Academy);
either one may be left out (the folder name alone is accepted too). Without arguments all five modules run.
Per module the last line reads `caught N, missed M, not applicable K (kinds: ...)`.

Targets are chosen with a fixed seed; mutations that pick a random place run on several places (suffix #1, #2, ...).
A mutation that does not apply to a module (no calculator, no code, ...) is listed as n/a and not counted.
"""
import sys, os, re, shutil, tempfile, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_arch as C

REPEAT = 3


class Ctx:
    def __init__(s, slug, folder, rnd):
        s.slug, s.folder, s.rnd = slug, folder, rnd
        s.src = C.Source.get(slug)
        s.files = sorted(f for f in os.listdir(folder) if re.match(r'\d\d-.*\.md$', f))
        s.md = {f: C.MD(os.path.join(folder, f), s.src) for f in s.files}

    def write(s, f, lines):
        open(os.path.join(s.folder, f), 'w', encoding='utf8').write('\n'.join(lines))

    def prose(s, minwords=1, kinds=('p', 'q', 'li')):
        """(file, line index, text) of content lines outside notes, code, calculators and headings"""
        out = []
        for f, md in s.md.items():
            in_calc = False
            for u in md.units:
                if u.kind == 'comment':
                    in_calc = (u.raw == C.CALC_OPEN) or (in_calc and u.raw != C.CALC_CLOSE)
                if in_calc or u.kind not in kinds or u.line <= 3:
                    continue
                body = md.strip_notes(md.body(u), ' ')
                if len(C.md_plain(body).split()) >= minwords and not md.lines[u.line - 1].lstrip().startswith('*('):
                    out.append((f, u.line - 1, md.lines[u.line - 1]))
        return out

    def pick(s, items):
        return s.rnd.choice(items) if items else None


def sub_outside_notes(line, rx, repl, md):
    """apply one regex substitution to the part of a line that is not inside an editor note"""
    spans = [m.span() for m in C.NOTE_RX.finditer(line) if md.is_note(m.group(1))]
    for m in re.finditer(rx, line):
        if any(a <= m.start() < b for a, b in spans):
            continue
        new = repl(m) if callable(repl) else repl
        return line[:m.start()] + new + line[m.end():]
    return None


def edit_prose(c, rx, repl, minwords=1, kinds=('p', 'q', 'li')):
    cands = []
    for f, i, line in c.prose(minwords, kinds):
        new = sub_outside_notes(line, rx, repl, c.md[f])
        if new is not None and new != line:
            cands.append((f, i, new))
    t = c.pick(cands)
    if not t:
        return None
    f, i, new = t
    lines = list(c.md[f].lines)
    old = lines[i]
    lines[i] = new
    c.write(f, lines)
    return '%s:%d %r -> %r' % (f, i + 1, diff(old, new)[0], diff(old, new)[1])


def diff(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    return a[max(0, i - 12):len(a) - j + 12], b[max(0, i - 12):len(b) - j + 12]


def del_lines(c, f, idxs):
    lines = [l for k, l in enumerate(c.md[f].lines) if k not in set(idxs)]
    c.write(f, lines)


# ------------------------------------------------------------------ mutations
def m_sentence_deleted(c):
    t = c.pick(c.prose(12, ('p',)))
    if not t:
        return None
    del_lines(c, t[0], [t[1]])
    return '%s:%d paragraph deleted' % (t[0], t[1] + 1)


def m_sentences_swapped(c):
    byf = {}
    for f, i, l in c.prose(12, ('p',)):
        byf.setdefault(f, []).append(i)
    cands = [(f, a, b) for f, v in byf.items() for a, b in zip(v, v[1:]) if c.md[f].lines[a] != c.md[f].lines[b]]
    t = c.pick(cands)
    if not t:
        return None
    f, a, b = t
    lines = list(c.md[f].lines)
    lines[a], lines[b] = lines[b], lines[a]
    c.write(f, lines)
    return '%s:%d and :%d swapped' % (f, a + 1, b + 1)


def m_hyphen_removed(c):
    return edit_prose(c, r'(?<=[a-z])-(?=[a-z])', ' ', 6)


def m_number_changed(c):
    return edit_prose(c, r'\$\d[\d,]*', '$1', 3) or edit_prose(c, r'(?<![\w.])\d+(?![\w.])', lambda m: str(int(m.group(0)) + 1), 6)


def m_digit_changed(c):
    return edit_prose(c, r'(?<![\w.])\d+(?=[ ,%)])', lambda m: str(int(m.group(0)) + 1), 6)


def m_operator_flipped(c):
    cands = []
    for f, md in c.md.items():
        fence = False
        for k, l in enumerate(md.lines):
            if l.startswith('```'):
                fence = not fence
            if not fence and re.search(r'[≤≥]|(?<= )[<>](?=[ \d])', C.NOTE_RX.sub('', l)) and not l.startswith(('>', '<!--')):
                cands.append((f, k))
    t = c.pick(cands)
    if not t:
        return None
    lines = list(c.md[t[0]].lines)
    old = lines[t[1]]
    lines[t[1]] = re.sub(r'[≤≥]|(?<= )[<>](?=[ \d])', lambda m: {'≤': '≥', '≥': '≤', '<': '>', '>': '<'}[m.group(0)], old, count=1)
    c.write(t[0], lines)
    return '%s:%d %r -> %r' % (t[0], t[1] + 1, diff(old, lines[t[1]])[0], diff(old, lines[t[1]])[1])


def m_case_one_word(c):
    return edit_prose(c, r'\bClaude\b', 'claude', 6) or edit_prose(c, r'\b[A-Z][a-z]{4,}\b', lambda m: m.group(0).lower(), 6)


def m_case_whole_file(c):
    cands = [f for f in c.files if len(re.findall(r'\bClaude\b', c.md[f].text)) > 3]
    f = c.pick(cands)
    if not f:
        return None
    c.write(f, [l if l.startswith('> Source:') else l.replace('Claude', 'claude') for l in c.md[f].lines])
    return '%s: every "Claude" -> "claude"' % f


def m_comma_removed(c):
    return edit_prose(c, r', ', ' ', 8)


def m_short_fragment_case(c):
    cands = []
    for f, md in c.md.items():
        for u in md.units:
            if u.kind == 'li' and 1 <= len(C.md_plain(md.strip_notes(md.body(u), ' ')).split()) <= 3 and re.search(r'[A-Z][a-z]', u.raw) and '*(' not in u.raw:
                cands.append((f, u.line - 1))
            if u.kind == 'tr':
                for cell in u.cells:
                    if 1 <= len(C.md_plain(cell).split()) <= 3 and re.search(r'[A-Z][a-z]', cell) and '*(' not in cell:
                        cands.append((f, u.line - 1, cell))
    t = c.pick(cands)
    if not t:
        return None
    lines = list(c.md[t[0]].lines)
    old = lines[t[1]]
    if len(t) == 3:
        lines[t[1]] = old.replace(t[2], t[2].swapcase(), 1)
    else:
        lines[t[1]] = re.sub(r'[A-Za-z].*', lambda m: m.group(0).swapcase(), old, count=1)
    c.write(t[0], lines)
    return '%s:%d %r -> %r' % (t[0], t[1] + 1, old[:50], lines[t[1]][:50])


def m_short_fragment_deleted(c):
    cands = []
    for f, md in c.md.items():
        for u in md.units:
            if u.kind == 'li' and 1 <= len(C.md_plain(md.strip_notes(md.body(u), ' ')).split()) <= 3 and '*(' not in u.raw:
                cands.append((f, u.line - 1))
    t = c.pick(cands)
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    del_lines(c, t[0], [t[1]])
    return '%s:%d short list item %r deleted' % (t[0], t[1] + 1, old[:50])


def _src_tables(c):
    """Markdown tables that render a source table: (file, first line index, rows)"""
    out = []
    for i, f in enumerate(c.files):
        if i >= len(c.src.sections) or c.src.sections[i][1] == ['CERT']:
            continue
        md = c.md[f]
        k = 0
        for sid, rows in C.src_tables(c.src, i):
            for j in range(k, len(md.tables)):
                if [C.md_cell(md, x) for x in md.tables[j][1][0]] == rows[0]:
                    out.append((f, md.tables[j][0] - 1, md.tables[j][1]))
                    k = j + 1
                    break
    return out


def _row_line(first, r):
    return first + r + (1 if r else 0)


def _set_row(c, f, li, cells):
    lines = list(c.md[f].lines)
    lines[li] = '| ' + ' | '.join(cells) + ' |'
    c.write(f, lines)


def m_table_headers_rotated(c):
    t = c.pick([x for x in _src_tables(c) if len(set(x[2][0])) > 1])
    if not t:
        return None
    f, first, rows = t
    _set_row(c, f, first, rows[0][1:] + rows[0][:1])
    return '%s:%d header cells rotated' % (f, first + 1)


def m_table_cell_deleted(c):
    t = c.pick([x for x in _src_tables(c) if len(x[2]) > 1])
    if not t:
        return None
    f, first, rows = t
    r = c.rnd.randrange(1, len(rows))
    k = c.rnd.randrange(len(rows[r]))
    _set_row(c, f, _row_line(first, r), rows[r][:k] + rows[r][k + 1:])
    return '%s:%d cell %d removed from the row' % (f, _row_line(first, r) + 1, k + 1)


def m_table_cell_emptied(c):
    cands = []
    for f, first, rows in _src_tables(c):
        for r in range(1, len(rows)):
            for k, cell in enumerate(rows[r]):
                if 1 <= len(C.md_plain(cell).split()) <= 3:
                    cands.append((f, first, rows, r, k))
    t = c.pick(cands)
    if not t:
        t = c.pick([(f, first, rows, r, k) for f, first, rows in _src_tables(c) for r in range(1, len(rows)) for k in range(len(rows[r])) if rows[r][k]])
    if not t:
        return None
    f, first, rows, r, k = t
    _set_row(c, f, _row_line(first, r), rows[r][:k] + [''] + rows[r][k + 1:])
    return '%s:%d cell %r emptied' % (f, _row_line(first, r) + 1, rows[r][k][:40])


def m_table_cells_swapped(c):
    cands = [(f, first, rows, r) for f, first, rows in _src_tables(c) for r in range(1, len(rows)) if len(rows[r]) > 1 and rows[r][0] != rows[r][1]]
    t = c.pick(cands)
    if not t:
        return None
    f, first, rows, r = t
    _set_row(c, f, _row_line(first, r), [rows[r][1], rows[r][0]] + rows[r][2:])
    return '%s:%d first two cells swapped' % (f, _row_line(first, r) + 1)


def m_table_row_deleted(c):
    t = c.pick([x for x in _src_tables(c) if len(x[2]) > 2])
    if not t:
        return None
    f, first, rows = t
    r = c.rnd.randrange(1, len(rows))
    del_lines(c, f, [_row_line(first, r)])
    return '%s:%d table row deleted' % (f, _row_line(first, r) + 1)


def _binds(c, kind):
    return [b for b in c.binds if b['kind'] == kind]


def m_ex_feedback_swapped(c):
    fb = _binds(c, 'feedback')
    cands = []
    for a in fb:
        for b in fb:
            if a is not b and a['ex'] == b['ex'] and a['file'] == b['file'] and len(a['lines']) == 1 and len(b['lines']) == 1 and a['lines'][0] < b['lines'][0]:
                la, lb = c.md[a['file']].lines[a['lines'][0] - 1], c.md[a['file']].lines[b['lines'][0] - 1]
                if la != lb:
                    cands.append((a, b))
    t = c.pick(cands)
    if not t:
        return None
    a, b = t
    lines = list(c.md[a['file']].lines)
    i, j = a['lines'][0] - 1, b['lines'][0] - 1
    lines[i], lines[j] = lines[j], lines[i]
    c.write(a['file'], lines)
    return '%s: %s feedback lines %d and %d swapped' % (a['file'], a['ex'], i + 1, j + 1)


def m_ex_feedback_deleted(c):
    b = c.pick(_binds(c, 'feedback'))
    if not b:
        return None
    del_lines(c, b['file'], [l - 1 for l in b['lines']])
    return '%s: %s feedback at line %d deleted' % (b['file'], b['ex'], b['lines'][0])


def m_ex_feedback_edited(c):
    cands = [b for b in _binds(c, 'feedback') if re.search(r'\b(not|no|only|every|all|must)\b', c.md[b['file']].lines[b['lines'][0] - 1])]
    b = c.pick(cands)
    if not b:
        return None
    lines = list(c.md[b['file']].lines)
    i = b['lines'][0] - 1
    lines[i] = re.sub(r'\b(not|no|only|every|all|must)\b', lambda m: {'not': 'now', 'no': 'a', 'only': 'also', 'every': 'no', 'all': 'few', 'must': 'may'}[m.group(1)], lines[i], count=1)
    c.write(b['file'], lines)
    return '%s: %s feedback at line %d: one word changed' % (b['file'], b['ex'], i + 1)


def m_ex_key_changed(c):
    b = c.pick([b for b in _binds(c, 'key') if b.get('alt')])
    if not b:
        return None
    lines = list(c.md[b['file']].lines)
    i = b['lines'][0] - 1
    old = lines[i]
    lines[i] = b['alt'](old)
    assert lines[i] != old, (b['ex'], old)
    c.write(b['file'], lines)
    return '%s: %s answer key at line %d: %r -> %r' % (b['file'], b['ex'], i + 1, diff(old, lines[i])[0], diff(old, lines[i])[1])


def m_ex_key_deleted(c):
    b = c.pick(_binds(c, 'key'))
    if not b:
        return None
    lines = list(c.md[b['file']].lines)
    i = b['lines'][0] - 1
    old = lines[i]
    if lines[i].lstrip().startswith('*(') or b.get('whole'):
        del lines[i]
    else:
        lines[i] = b['strip'](old) if b.get('strip') else C.NOTE_RX.sub('', old)
        if lines[i] == old:
            del lines[i]
    c.write(b['file'], lines)
    return '%s: %s answer key at line %d removed' % (b['file'], b['ex'], i + 1)


def m_ex_row_deleted(c):
    b = c.pick(_binds(c, 'row') + _binds(c, 'option'))
    if not b:
        return None
    i = c.pick(b['lines']) - 1
    old = c.md[b['file']].lines[i]
    del_lines(c, b['file'], [i])
    return '%s: %s row/option at line %d deleted (%r)' % (b['file'], b['ex'], i + 1, old[:40])


def _calc(c):
    out = []
    for f, md in c.md.items():
        a = [k for k, l in enumerate(md.lines) if l.strip() == C.CALC_OPEN]
        b = [k for k, l in enumerate(md.lines) if l.strip() == C.CALC_CLOSE]
        out += [(f, x, y) for x, y in zip(a, b)]
    return out


def _calc_tables(c, f, a, b):
    """(first line idx, n lines) of tables inside the calculator write-up"""
    lines = c.md[f].lines
    out, k = [], a
    while k < b:
        if lines[k].startswith('|'):
            j = k
            while j < b and lines[j].startswith('|'):
                j += 1
            out.append((k, j - k))
            k = j
        else:
            k += 1
    return out


def m_calc_controls_deleted(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    k, n = _calc_tables(c, f, a, b)[0]
    del_lines(c, f, range(k, k + n))
    return '%s:%d calculator controls table deleted' % (f, k + 1)


def m_calc_control_range_changed(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    k, n = _calc_tables(c, f, a, b)[0]
    lines = list(c.md[f].lines)
    cands = [i for i in range(k + 2, k + n) if re.search(r'\d', lines[i])]
    i = c.pick(cands)
    old = lines[i]
    lines[i] = re.sub(r'\d+', lambda m: str(int(m.group(0)) + 1), old, count=1)
    c.write(f, lines)
    return '%s:%d control row %r -> %r' % (f, i + 1, diff(old, lines[i])[0], diff(old, lines[i])[1])


def m_calc_formula_deleted(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    lines = c.md[f].lines
    fences = [k for k in range(a, b) if lines[k].startswith('```')]
    del_lines(c, f, range(fences[0], fences[1] + 1))
    return '%s:%d calculator formula block deleted' % (f, fences[0] + 1)


def m_calc_formula_changed(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    lines = list(c.md[f].lines)
    fences = [k for k in range(a, b) if lines[k].startswith('```')]
    cands = [k for k in range(fences[0] + 1, fences[1]) if re.search(r'(?<![\w.\'-])\d+(?:\.\d+)?(?![\w\'])', lines[k])]
    i = c.pick(cands)
    old = lines[i]
    ms = list(re.finditer(r'(?<![\w.\'-])\d+(?:\.\d+)?(?![\w\'])', old))
    m = c.pick(ms)
    lines[i] = old[:m.start()] + ('7' + m.group(0)) + old[m.end():]
    c.write(f, lines)
    return '%s:%d formula block: constant %s -> 7%s' % (f, i + 1, m.group(0), m.group(0))


def m_calc_statement_changed(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    lines = list(c.md[f].lines)
    fences = [k for k in range(a, b) if lines[k].startswith('```')]
    cands = [k for k in range(a + 1, b) if lines[k].startswith('- ') and re.search(r'\d', lines[k]) and not (fences[0] <= k <= fences[1])]
    i = c.pick(cands)
    if i is None:
        return None
    old = lines[i]
    ms = list(re.finditer(r'(?<![\w.,])\d[\d,]*(?:\.\d+)?', old))
    m = c.pick(ms)
    lines[i] = old[:m.start()] + ('9' + m.group(0)) + old[m.end():]
    c.write(f, lines)
    return '%s:%d formula statement: %s -> 9%s' % (f, i + 1, m.group(0), m.group(0))


def m_calc_result_changed(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    k, n = _calc_tables(c, f, a, b)[-1]
    lines = list(c.md[f].lines)
    i = c.rnd.randrange(k + 2, k + n)
    old = lines[i]
    ms = list(re.finditer(r'\d(?=[^|]*\|\s*$)|\d(?=[^|]*\|[^|]*\|\s*$)', old))
    m = c.pick(ms)
    d = str((int(m.group(0)) + 1) % 10)
    lines[i] = old[:m.start()] + d + old[m.end():]
    c.write(f, lines)
    return '%s:%d result row %r -> %r' % (f, i + 1, diff(old, lines[i])[0], diff(old, lines[i])[1])


def m_calc_result_row_deleted(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    k, n = _calc_tables(c, f, a, b)[-1]
    i = c.rnd.randrange(k + 2, k + n)
    del_lines(c, f, [i])
    return '%s:%d result row deleted' % (f, i + 1)


def _mermaid(c):
    out = []
    for f, md in c.md.items():
        for lang, body, line, prev in md.fences:
            if lang == 'mermaid':
                out.append((f, line - 1, len(body.split('\n'))))
    return out


def m_mermaid_deleted(c):
    t = c.pick(_mermaid(c))
    if not t:
        return None
    f, i, n = t
    del_lines(c, f, range(i, i + n + 2))
    return '%s:%d Mermaid block deleted' % (f, i + 1)


def m_mermaid_label_changed(c):
    t = c.pick(_mermaid(c))
    if not t:
        return None
    f, i, n = t
    lines = list(c.md[f].lines)
    cands = [k for k in range(i + 1, i + n + 1) if re.search(r'"[^"]*[A-Za-z]{4,}[^"]*"', lines[k]) or re.match(r'\s+[A-Za-z][^\[]*: \[', lines[k])]
    k = c.pick(cands)
    old = lines[k]
    lines[k] = re.sub(r'([A-Za-z]{4,})', lambda m: m.group(1)[::-1], old, count=1) if '"' not in old else \
        re.sub(r'"([^"]*?)([A-Za-z]{4,})', lambda m: '"' + m.group(1) + m.group(2)[::-1], old, count=1)
    c.write(f, lines)
    return '%s:%d Mermaid label %r -> %r' % (f, k + 1, diff(old, lines[k])[0], diff(old, lines[k])[1])


def m_mermaid_node_deleted(c):
    cands = []
    for f, i, n in _mermaid(c):
        lines = c.md[f].lines
        cands += [(f, k) for k in range(i + 1, i + n + 1) if re.match(r'\s+\w+\["[^"]+"\]\s*$', lines[k]) or re.match(r'\s+quadrant-\d', lines[k]) or re.match(r'\s+[A-Za-z][^\[]*: \[', lines[k])]
    t = c.pick(cands)
    if not t:
        return None
    del_lines(c, t[0], [t[1]])
    return '%s:%d Mermaid node line deleted' % (t[0], t[1] + 1)


def m_mermaid_edge_added(c):
    cands = []
    for f, i, n in _mermaid(c):
        lines = c.md[f].lines
        ids = [m.group(1) for k in range(i + 1, i + n + 1) for m in [re.match(r'\s+(\w+)\["', lines[k])] if m]
        if len(ids) >= 2:
            cands.append((f, i + n, ids))
    t = c.pick(cands)
    if not t:
        return None
    f, last, ids = t
    lines = list(c.md[f].lines)
    lines.insert(last + 1, '    %s --> %s' % (ids[-1], ids[0]))
    c.write(f, lines)
    return '%s:%d invented edge %s --> %s added' % (f, last + 2, ids[-1], ids[0])


def m_mermaid_marker_removed(c):
    t = c.pick(_mermaid(c))
    if not t:
        return None
    f, i, n = t
    k = i - 1
    while not c.md[f].lines[k].strip():
        k -= 1
    del_lines(c, f, [k])
    return '%s:%d diagram marker comment removed' % (f, k + 1)


def m_code_changed(c):
    cands = []
    for f, md in c.md.items():
        in_calc = False
        for k, l in enumerate(md.lines):
            if l.strip() == C.CALC_OPEN:
                in_calc = True
            if l.strip() == C.CALC_CLOSE:
                in_calc = False
            if not in_calc and re.search(r'`[^`]+`', l) and not l.startswith('```'):
                cands.append((f, k))
    t = c.pick(cands)
    if not t:
        return None
    f, k = t
    lines = list(c.md[f].lines)
    old = lines[k]
    lines[k] = re.sub(r'`([^`]+)`', lambda m: '`' + (m.group(1).replace('_', '-', 1) if '_' in m.group(1) else m.group(1).replace(' ', '  ', 1) if ' ' in m.group(1) else m.group(1) + ';') + '`', old, count=1)
    c.write(f, lines)
    return '%s:%d code %r -> %r' % (f, k + 1, diff(old, lines[k])[0], diff(old, lines[k])[1])


def m_code_unmarked(c):
    cands = [(f, k) for f, md in c.md.items() for k, l in enumerate(md.lines) if re.search(r'`[^`]+`', l) and not l.startswith('```')]
    t = c.pick(cands)
    if not t:
        return None
    f, k = t
    lines = list(c.md[f].lines)
    lines[k] = re.sub(r'`([^`]+)`', r'\1', lines[k], count=1)
    c.write(f, lines)
    return '%s:%d code marks removed from one code span' % (f, k + 1)


def _readme(c):
    p = os.path.join(c.folder, 'README.md')
    return p, open(p, encoding='utf8').read().split('\n')


def m_readme_link_broken(c):
    p, lines = _readme(c)
    cands = [k for k, l in enumerate(lines) if re.match(r'\d+\. \[', l)]
    k = c.pick(cands)
    lines[k] = re.sub(r'\]\(([^)]+)\.md\)', r'](\1-x.md)', lines[k])
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d link target broken' % (k + 1)


def m_readme_links_swapped(c):
    p, lines = _readme(c)
    cands = [k for k, l in enumerate(lines) if re.match(r'\d+\. \[', l)]
    k = c.pick(cands[:-1])
    ta = re.search(r'\]\(([^)]+)\)', lines[k]).group(1)
    tb = re.search(r'\]\(([^)]+)\)', lines[k + 1]).group(1)
    lines[k] = lines[k].replace(ta, tb)
    lines[k + 1] = lines[k + 1].replace(tb, ta)
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d targets of two consecutive links swapped' % (k + 1)


def m_readme_link_deleted(c):
    p, lines = _readme(c)
    cands = [k for k, l in enumerate(lines) if re.match(r'\d+\. \[', l)]
    k = c.pick(cands)
    del lines[k]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d link deleted' % (k + 1)


def m_readme_title_changed(c):
    p, lines = _readme(c)
    old = lines[0]
    lines[0] = lines[0].replace(' and ', ' & ') if ' and ' in lines[0] else lines[0].replace(' & ', ' and ') if ' & ' in lines[0] else lines[0] + ' (Architect)'
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:1 %r -> %r' % (old, lines[0])


def m_file_h1_changed(c):
    f = c.pick(c.files)
    lines = list(c.md[f].lines)
    lines[0] = lines[0] + ' (part 1)'
    c.write(f, lines)
    return '%s:1 H1 changed' % f


def m_invented_sentence(c):
    t = c.pick(c.prose(12, ('p',)))
    lines = list(c.md[t[0]].lines)
    lines[t[1] + 1:t[1] + 1] = ['', 'Review this every quarter.']
    c.write(t[0], lines)
    return '%s:%d invented four-word sentence added' % (t[0], t[1] + 3)


def m_invented_sentence_inline(c):
    t = c.pick(c.prose(12, ('p',)))
    lines = list(c.md[t[0]].lines)
    lines[t[1]] = lines[t[1]] + ' Teams usually skip this.'
    c.write(t[0], lines)
    return '%s:%d invented sentence appended to a paragraph' % (t[0], t[1] + 1)


def m_invented_fragment(c):
    cands = [(f, u.line - 1) for f, md in c.md.items() for u in md.units if u.kind == 'li' and u.indent == 0 and not getattr(u, 'quoted', False)]
    t = c.pick(cands)
    if not t:
        return None
    lines = list(c.md[t[0]].lines)
    lines.insert(t[1] + 1, '- Vendor escalation')
    c.write(t[0], lines)
    return '%s:%d invented two-word list item added' % (t[0], t[1] + 2)


def m_invented_cell(c):
    t = c.pick([x for x in _src_tables(c) if len(x[2]) > 1])
    if not t:
        return None
    f, first, rows = t
    r = c.rnd.randrange(1, len(rows))
    k = c.rnd.randrange(len(rows[r]))
    _set_row(c, f, _row_line(first, r), rows[r][:k] + [rows[r][k] + ' (legacy)'] + rows[r][k + 1:])
    return '%s:%d invented word added to a table cell' % (f, _row_line(first, r) + 1)


def m_completion_screen_restored(c):
    cands = [f for f in c.files if 'wrap-up' in f or 'recap' in f] or [c.files[-1]]
    f = cands[0]
    lines = list(c.md[f].lines) + ['## Congratulations! You have successfully completed this module.', '',
                                    '- **M1 · Claude Platform & Solution Design:** Model selection, prompt architecture, tool design, and platform-layer tradeoffs.', '']
    c.write(f, lines)
    return '%s: completion screen and curriculum card appended' % f


def m_placeholder_lines_joined(c):
    for i, f in enumerate(c.files):
        if i >= len(c.src.sections):
            continue
        for sid in c.src.sections[i][1]:
            if sid == 'CERT':
                continue
            for n in c.src.screen[sid].by_tag('textarea'):
                ph = [C.ws(x) for x in (n.a.get('placeholder') or '').split('\n') if C.ws(x)]
                if len(ph) > 1:
                    lines = list(c.md[f].lines)
                    ks = [k for k, l in enumerate(lines) if ph[0] in l]
                    if not ks:
                        continue
                    k = ks[0]
                    joined = lines[k].replace('<br/>', '') + ' / ' + ' / '.join(ph[1:])
                    lines[k:k + len(ph)] = [joined]
                    c.write(f, lines)
                    return '%s:%d the %d placeholder lines joined with slashes' % (f, k + 1, len(ph))
    return None


def m_quiz_line_removed(c):
    for f in c.files:
        if C.QUIZ_LINE in c.md[f].text:
            c.write(f, [l for l in c.md[f].lines if l != C.QUIZ_LINE])
            return '%s: module-quiz line removed' % f
    return None


def m_module_complete_filled(c):
    for f in c.files:
        if C.MC_LINE in c.md[f].text:
            c.write(f, list(c.md[f].lines) + ['Module complete.', ''])
            return '%s: text added to the module-complete file' % f
    return None


RANDOM = [m_sentence_deleted, m_sentences_swapped, m_hyphen_removed, m_number_changed, m_digit_changed, m_operator_flipped,
          m_case_one_word, m_comma_removed, m_short_fragment_case, m_short_fragment_deleted,
          m_table_headers_rotated, m_table_cell_deleted, m_table_cell_emptied, m_table_cells_swapped, m_table_row_deleted,
          m_ex_feedback_swapped, m_ex_feedback_deleted, m_ex_feedback_edited, m_ex_key_changed, m_ex_key_deleted, m_ex_row_deleted,
          m_calc_control_range_changed, m_calc_formula_changed, m_calc_statement_changed, m_calc_result_changed, m_calc_result_row_deleted,
          m_mermaid_deleted, m_mermaid_label_changed, m_mermaid_node_deleted, m_mermaid_edge_added, m_mermaid_marker_removed,
          m_code_changed, m_code_unmarked, m_readme_link_broken, m_readme_links_swapped, m_readme_link_deleted, m_file_h1_changed,
          m_invented_sentence, m_invented_sentence_inline, m_invented_fragment, m_invented_cell]
ONCE = [m_case_whole_file, m_calc_controls_deleted, m_calc_formula_deleted, m_readme_title_changed, m_completion_screen_restored,
        m_placeholder_lines_joined, m_quiz_line_removed, m_module_complete_filled]



# ------------------------------------------------------------------ second review: structure of diagrams, grids,
# calculator regions, tables, links and the README Source line
EDGE_RX = re.compile(r'^(\s+)(\w+) --> (\w+)\s*$')


def _edges(c):
    """(file, [line indexes of the `a --> b` lines of one Mermaid block])"""
    out = []
    for f, i, n in _mermaid(c):
        ks = [k for k in range(i + 1, i + n + 1) if EDGE_RX.match(c.md[f].lines[k])]
        if ks:
            out.append((f, ks))
    return out


def _edit(c, f, k, new, what):
    lines = list(c.md[f].lines)
    old = lines[k]
    if new is None:
        del lines[k]
    else:
        if new == old:
            return None
        lines[k] = new
    c.write(f, lines)
    return '%s:%d %s: %r -> %r' % (f, k + 1, what, old.strip()[:70], None if new is None else new.strip()[:70])


def m_mermaid_edge_reversed(c):
    t = c.pick([(f, k) for f, ks in _edges(c) for k in ks])
    if not t:
        return None
    return _edit(c, t[0], t[1], EDGE_RX.sub(r'\1\3 --> \2', c.md[t[0]].lines[t[1]]), 'edge reversed')


def m_mermaid_all_edges_reversed(c):
    t = c.pick(_edges(c))
    if not t:
        return None
    f, ks = t
    lines = list(c.md[f].lines)
    for k in ks:
        lines[k] = EDGE_RX.sub(r'\1\3 --> \2', lines[k])
    c.write(f, lines)
    return '%s:%d every edge of the block reversed' % (f, ks[0] + 1)


def m_mermaid_edge_duplicated(c):
    cands = [(f, a, b) for f, ks in _edges(c) for a in ks for b in ks if c.md[f].lines[a] != c.md[f].lines[b]]
    t = c.pick(cands)
    if not t:
        return None
    return _edit(c, t[0], t[1], c.md[t[0]].lines[t[2]], 'edge replaced by a duplicate of another edge')


def m_mermaid_edge_deleted(c):
    t = c.pick([(f, k) for f, ks in _edges(c) for k in ks])
    if not t:
        return None
    return _edit(c, t[0], t[1], None, 'edge deleted')


def m_mermaid_edge_commented(c):
    t = c.pick([(f, k) for f, ks in _edges(c) for k in ks])
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    return _edit(c, t[0], t[1], '    %% ' + old.strip(), 'edge commented out (%%)')


def m_mermaid_edge_html_commented(c):
    t = c.pick([(f, k) for f, ks in _edges(c) for k in ks])
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    return _edit(c, t[0], t[1], '    <!-- ' + old.strip() + ' -->', 'edge commented out (HTML comment)')


def _mlines(c, rx):
    return [(f, k) for f, i, n in _mermaid(c) for k in range(i + 1, i + n + 1) if re.match(rx, c.md[f].lines[k])]


AXIS_RX = re.compile(r'^(\s+[xy]-axis) "([^"]*)" --> "([^"]*)"\s*$')


def m_mermaid_axis_label_deleted(c):
    t = c.pick(_mlines(c, AXIS_RX))
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    m = AXIS_RX.match(old)
    new = c.rnd.choice([re.sub(r': [^"]+"', '"', old, count=1) if ': ' in m.group(2) else '%s "%s"' % (m.group(1), m.group(3)),
                        '%s "%s"' % (m.group(1), m.group(2)), None])
    return _edit(c, t[0], t[1], new, 'axis label deleted')


def m_mermaid_axis_reversed(c):
    t = c.pick(_mlines(c, AXIS_RX))
    if not t:
        return None
    return _edit(c, t[0], t[1], AXIS_RX.sub(r'\1 "\3" --> "\2"', c.md[t[0]].lines[t[1]]), 'axis reversed')


def m_mermaid_quadrants_swapped(c):
    qs = _mlines(c, r'\s+quadrant-\d "')
    cands = [(a, b) for a in qs for b in qs if a[0] == b[0] and a[1] < b[1]]
    t = c.pick(cands)
    if not t:
        return None
    (f, a), (_, b) = t
    lines = list(c.md[f].lines)
    la, lb = re.search(r'"[^"]*"', lines[a]).group(0), re.search(r'"[^"]*"', lines[b]).group(0)
    lines[a], lines[b] = lines[a].replace(la, lb), lines[b].replace(lb, la)
    c.write(f, lines)
    return '%s:%d and :%d quadrant labels swapped' % (f, a + 1, b + 1)


POINT_RX = re.compile(r'^(\s+[^\[\]":]+): \[([\d.]+), ([\d.]+)\]\s*$')


def m_mermaid_item_moved(c):
    cands = [t for t in _mlines(c, POINT_RX) if any(abs(float(v) - 0.5) > 0.11 for v in POINT_RX.match(c.md[t[0]].lines[t[1]]).groups()[1:])]
    t = c.pick(cands)
    if not t:
        return None
    m = POINT_RX.match(c.md[t[0]].lines[t[1]])
    return _edit(c, t[0], t[1], '%s: [%.2f, %.2f]' % (m.group(1), 1 - float(m.group(2)), 1 - float(m.group(3))), 'item moved to the opposite quadrant')


def m_mermaid_direction_flipped(c):
    t = c.pick(_mlines(c, r'\s*flowchart (TD|TB)\s*$'))
    if not t:
        return None
    return _edit(c, t[0], t[1], re.sub(r'T[DB]', 'BT', c.md[t[0]].lines[t[1]]), 'flowchart direction flipped')


def m_mermaid_group_direction_flipped(c):
    t = c.pick(_mlines(c, r'\s+direction (LR|TB)\s*$'))
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    return _edit(c, t[0], t[1], old.replace('LR', 'TB') if 'LR' in old else old.replace('TB', 'LR'), 'group direction changed')


def m_mermaid_layout_link_visible(c):
    t = c.pick(_mlines(c, r'.*~~~'))
    if not t:
        return None
    return _edit(c, t[0], t[1], c.md[t[0]].lines[t[1]].replace('~~~', '---', 1), 'invisible layout link made visible')


def m_mermaid_quadrant_flattened(c):
    cands = [(f, i, n) for f, i, n in _mermaid(c) if c.md[f].lines[i + 1].strip() == 'quadrantChart']
    t = c.pick(cands)
    if not t:
        return None
    f, i, n = t
    lines = list(c.md[f].lines)
    labs = [x for k in range(i + 2, i + n + 1) for x in re.findall(r'"([^"]*)"', lines[k])] + \
           [POINT_RX.match(lines[k]).group(1).strip() for k in range(i + 2, i + n + 1) if POINT_RX.match(lines[k])]
    lines[i + 1:i + n + 1] = ['flowchart TD'] + ['    n%d["%s"]' % (k + 1, l) for k, l in enumerate(labs)]
    c.write(f, lines)
    return '%s:%d axes and quadrants replaced by isolated labels' % (f, i + 1)


def m_mermaid_moved_up(c):
    """the diagram (marker + block) moved in front of an earlier screen: before the second heading above it"""
    cands = []
    for f, i, n in _mermaid(c):
        lines = c.md[f].lines
        a = i - 1
        while not lines[a].strip():
            a -= 1
        heads = [k for k in range(4, a) if re.match(r'#{2,3} ', lines[k])]
        prose = lambda x, y: any(len(l.split()) > 12 and not l.startswith(('*(', '|', '#')) for l in lines[x:y])
        heads = [h for h in heads if prose(h, a)]
        if heads:
            cands.append((f, a, i + n + 1, heads[-2] if len(heads) > 1 else heads[-1]))
    t = c.pick(cands)
    if not t:
        return None
    f, a, b, h = t
    lines = list(c.md[f].lines)
    blk = lines[a:b + 1]
    del lines[a:b + 2]
    lines[h:h] = blk + ['']
    c.write(f, lines)
    return '%s: diagram of line %d moved up to line %d (before the heading %r)' % (f, a + 1, h + 1, c.md[f].lines[h][:50])


def _grids(c):
    """(file, first line index, number of lines, source rows) of the written-out drop-zone grids"""
    out = []
    for i, f in enumerate(c.files):
        if i >= len(c.src.sections) or c.src.sections[i][1] == ['CERT']:
            continue
        md = c.md[f]
        for sid, n, rows in C.src_grids(c.src, i):
            for line, mrows in md.tables:
                if [[C.md_cell(md, x) for x in r] for r in mrows] == rows:
                    out.append((f, line - 1, len(mrows) + 1, rows))
    return out


def m_grid_flattened(c):
    t = c.pick(_grids(c))
    if not t:
        return None
    f, a, n, rows = t
    lines = list(c.md[f].lines)
    lines[a:a + n] = [' · '.join([x for x in rows[0] if x] + [r[0] for r in rows[1:]])]
    c.write(f, lines)
    return '%s:%d grid replaced by a plain line of its labels' % (f, a + 1)


def m_grid_row_deleted(c):
    t = c.pick(_grids(c))
    if not t:
        return None
    f, a, n, rows = t
    k = a + c.rnd.randrange(2, n)
    old = c.md[f].lines[k]
    del_lines(c, f, [k])
    return '%s:%d grid row %r deleted' % (f, k + 1, old[:40])


def m_grid_heads_swapped(c):
    t = c.pick(_grids(c))
    if not t:
        return None
    f, a, n, rows = t
    if c.rnd.random() < 0.5:
        h = rows[0]
        _set_row(c, f, a, [h[0], h[2], h[1]] + h[3:])
        return '%s:%d two column heads of the grid swapped' % (f, a + 1)
    lines = list(c.md[f].lines)
    lines[a + 2], lines[a + 3] = lines[a + 3], lines[a + 2]
    c.write(f, lines)
    return '%s:%d two rows of the grid swapped' % (f, a + 3)


def m_grid_zone_removed(c):
    t = c.pick(_grids(c))
    if not t:
        return None
    f, a, n, rows = t
    r = c.rnd.randrange(1, len(rows))
    _set_row(c, f, a + r + 1, rows[r][:-1])
    return '%s:%d one zone removed from a grid row' % (f, a + r + 2)


def m_calc_sentence_after_controls_note(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    lines = list(c.md[f].lines)
    k = [i for i in range(a, b) if lines[i].startswith('*(Controls')][0]
    lines[k + 1:k + 1] = ['', 'Calculator certainty is guaranteed for all future workloads.']
    c.write(f, lines)
    return '%s:%d unmarked sentence inserted after the controls note' % (f, k + 3)


def m_calc_sentence_inserted(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    lines = list(c.md[f].lines)
    fences = [k for k in range(a, b) if lines[k].startswith('```')]
    k = c.pick([i for i in range(a + 1, b) if not lines[i].strip() and not (fences[0] < i < fences[1])])
    text = c.rnd.choice(['Calculator certainty is guaranteed for all future workloads.', '- Latency never exceeds the target.',
                         'These numbers hold for every deployment.'])
    lines[k:k] = ['', text]
    c.write(f, lines)
    return '%s:%d unmarked line %r inserted in the calculator write-up' % (f, k + 2, text)


def m_calc_statement_unmarked(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    k = c.pick([i for i in range(a, b) if c.md[f].lines[i].startswith('- *(')])
    if k is None:
        return None
    old = c.md[f].lines[k]
    return _edit(c, f, k, '- ' + old[4:-2], 'formula explanation taken out of its editor note')


def m_table_separator_deleted(c):
    cands = [(f, u.line - 1) for f, md in c.md.items() for u in md.units if u.kind == 'sep']
    t = c.pick(cands)
    if not t:
        return None
    del_lines(c, t[0], [t[1]])
    return '%s:%d table separator row deleted' % (t[0], t[1] + 1)


def m_table_malformed(c):
    cands = [(f, u.line - 1) for f, md in c.md.items() for u in md.units if u.kind == 'tr']
    t = c.pick(cands)
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    new = c.rnd.choice([old.rstrip()[:-1].rstrip(), old + ' extra |', old + '\n' + '|---|' ])
    return _edit(c, t[0], t[1], new, 'table row malformed')


def m_paragraph_duplicated(c):
    t = c.pick(c.prose(12, ('p',)))
    if not t:
        return None
    lines = list(c.md[t[0]].lines)
    lines[t[1] + 1:t[1] + 1] = ['', lines[t[1]]]
    c.write(t[0], lines)
    return '%s:%d paragraph duplicated right below itself' % (t[0], t[1] + 1)


def m_paragraph_duplicated_at_end(c):
    t = c.pick(c.prose(12, ('p', 'li', 'q')))
    if not t:
        return None
    lines = list(c.md[t[0]].lines)
    lines += [lines[t[1]], '']
    c.write(t[0], lines)
    return '%s:%d line duplicated at the end of the file' % (t[0], t[1] + 1)


def m_link_targets_swapped(c):
    cands = []
    for f, md in c.md.items():
        L = [(m.group(1), m.group(2), k) for k, l in enumerate(md.lines) for m in C.LINK_RX.finditer(l)]
        cands += [(f, x, y) for x in L for y in L if x[2] <= y[2] and x[1] != y[1] and x[0] != y[0]]
    t = c.pick(cands)
    if not t:
        return None
    f, (ta, ha, ka), (tb, hb, kb) = t
    lines = list(c.md[f].lines)
    lines[ka] = lines[ka].replace('[%s](%s)' % (ta, ha), '[%s](%s)' % (ta, hb), 1)
    lines[kb] = lines[kb].replace('[%s](%s)' % (tb, hb), '[%s](%s)' % (tb, ha), 1)
    c.write(f, lines)
    return '%s:%d/%d targets of the links %r and %r swapped' % (f, ka + 1, kb + 1, ta, tb)


def m_link_text_changed(c):
    cands = [(f, k) for f, md in c.md.items() for k, l in enumerate(md.lines) if C.LINK_RX.search(l)]
    t = c.pick(cands)
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    return _edit(c, t[0], t[1], C.LINK_RX.sub(lambda m: '[%s](%s)' % (m.group(1), m.group(2).rstrip('/') + '/overview'), old, count=1), 'link target changed')


def m_readme_source_descriptor(c):
    p, lines = _readme(c)
    k = [i for i, l in enumerate(lines) if l.startswith('> Source: ')][0]
    lines[k] += c.rnd.choice([' (Partner Academy, Claude Certified Architect – Professional prep)', ' — Partner Academy', ' *(Partner Academy)*'])
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d descriptor added after the URL on the Source line' % (k + 1)


def m_readme_source_removed(c):
    p, lines = _readme(c)
    k = [i for i, l in enumerate(lines) if l.startswith('> Source: ')][0]
    del lines[k]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d Source line removed' % (k + 1)


def m_readme_unmarked_descriptor(c):
    p, lines = _readme(c)
    k = [i for i, l in enumerate(lines) if l.startswith('*(Partner Academy')][0]
    lines[k] = lines[k][2:-2]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d descriptor taken out of its editor note' % (k + 1)


def m_file_source_descriptor(c):
    f = c.pick(c.files)
    lines = list(c.md[f].lines)
    k = [i for i, l in enumerate(lines) if l.startswith('> Source: ')][0]
    lines[k] += ' (Partner Academy)'
    c.write(f, lines)
    return '%s:%d descriptor added after the URL on the Source line' % (f, k + 1)


RANDOM += [m_mermaid_edge_reversed, m_mermaid_edge_duplicated, m_mermaid_edge_deleted, m_mermaid_edge_commented, m_mermaid_edge_html_commented,
           m_mermaid_all_edges_reversed, m_mermaid_axis_label_deleted, m_mermaid_axis_reversed, m_mermaid_quadrants_swapped, m_mermaid_item_moved,
           m_mermaid_direction_flipped, m_mermaid_group_direction_flipped, m_mermaid_layout_link_visible, m_mermaid_quadrant_flattened,
           m_mermaid_moved_up, m_grid_row_deleted, m_grid_heads_swapped, m_grid_zone_removed, m_calc_sentence_inserted, m_calc_statement_unmarked,
           m_table_separator_deleted, m_table_malformed, m_paragraph_duplicated, m_paragraph_duplicated_at_end, m_link_targets_swapped,
           m_link_text_changed, m_readme_source_descriptor, m_file_source_descriptor]
ONCE += [m_grid_flattened, m_calc_sentence_after_controls_note, m_readme_source_removed, m_readme_unmarked_descriptor]
REPEATS = {m_mermaid_edge_reversed: 6, m_mermaid_edge_duplicated: 6, m_mermaid_edge_deleted: 6, m_mermaid_edge_commented: 6,
           m_mermaid_axis_label_deleted: 6, m_mermaid_axis_reversed: 4, m_mermaid_quadrants_swapped: 6, m_mermaid_item_moved: 3,
           m_mermaid_direction_flipped: 6, m_mermaid_moved_up: 6, m_mermaid_layout_link_visible: 6, m_paragraph_duplicated: 8,
           m_paragraph_duplicated_at_end: 8, m_table_separator_deleted: 6, m_link_targets_swapped: 6, m_calc_sentence_inserted: 6}



# ------------------------------------------------------------------ third review: script strings, hover definitions,
# hidden content, tables as code, README overview, extra answer keys, calculator control kinds
def m_validation_message_deleted(c):
    cands = [(f, k) for f, md in c.md.items() for k, l in enumerate(md.lines) if l.startswith('- *(Submitted ')]
    t = c.pick(cands)
    if not t:
        return None
    return _edit(c, t[0], t[1], None, 'validation message deleted')


def m_script_string_deleted(c):
    """every line that holds one string the page script can display is deleted from the file of its screen"""
    import arch_exercises as E
    secof = {sid: i for i, (label, ids) in enumerate(c.src.sections) for sid in ids}
    cands = []
    for pos, fn, cn, sid, display, segs, st in E.display_literals(c.src):
        for seg in segs:
            if len(seg.split()) < 4:
                continue
            files = [c.files[secof[sid]]] if sid and secof.get(sid, 99) < len(c.files) else c.files
            hits = [(f, k) for f in files for k, l in enumerate(c.md[f].lines) if seg in C.md_plain(c.md[f].strip_notes(l, ' '))]
            if hits:
                cands.append((seg, hits))
    t = c.pick(cands)
    if not t:
        return None
    seg, hits = t
    for f in {f for f, _ in hits}:
        del_lines(c, f, [k for g, k in hits if g == f])
    return '%s:%d the %d line(s) holding the script string %r deleted' % (hits[0][0], hits[0][1] + 1, len(hits), seg[:60])


def m_hover_definition_deleted(c):
    cands = []
    for i, f in enumerate(c.files):
        if i >= len(c.src.sections):
            continue
        for sid in c.src.sections[i][1]:
            if sid == 'CERT' or sid in c.src.quiz:
                continue
            for n in c.src.screen[sid].walk():
                tip = C.md_plain(C.ws(n.a.get('data-tip') or ''))
                if tip:
                    ks = [k for k, l in enumerate(c.md[f].lines) if tip in C.md_plain(l)]
                    cands += [(len(ks) < 2, f, k, sid) for k in ks]
    cands.sort(key=lambda x: x[0])
    rep_ = [x for x in cands if not x[0]]
    t = c.pick(rep_) if rep_ and c.rnd.random() < 0.7 else c.pick(cands)
    if not t:
        return None
    return _edit(c, t[1], t[2], None, 'hover definition deleted (%s)' % ('the same text stays elsewhere in the file' if not t[0] else 'only occurrence'))


def m_html_comment_wrap(c):
    t = c.pick(c.prose(8, ('p', 'li', 'q')))
    if not t:
        return None
    f, k, line = t
    lines = list(c.md[f].lines)
    v = c.rnd.randrange(4)
    if v == 0:
        lines[k] = '<!-- ' + line + ' -->'
    elif v == 1:
        lines[k] = '**<!--**' + line + '**-->**'
    elif v == 2:
        lines[k:k + 1] = ['<!--', line, '-->']
    else:
        m = re.search(r'(?<=[.!?]) (?=[A-Z])', line)
        cut = m.start() if m else len(line) // 2
        lines[k] = line[:cut] + ' <!--' + line[cut:] + '-->'
    c.write(f, lines)
    return '%s:%d paragraph (or its second half) wrapped in an HTML comment, variant %d' % (f, k + 1, v)


def m_html_hidden(c):
    t = c.pick(c.prose(8, ('p',)))
    if not t:
        return None
    f, k, line = t
    new = c.rnd.choice(['<span hidden>%s</span>', '<div style="display:none">%s</div>', '<details><summary></summary>%s</details>', '[//]: # (%s)']) % line
    return _edit(c, f, k, new, 'paragraph hidden with raw HTML / a reference definition')


def _tables(c):
    return [(f, line - 1, len(rows) + 1, rows) for f, md in c.md.items() for line, rows in md.tables]


def m_table_indented(c):
    t = c.pick(_tables(c))
    if not t:
        return None
    f, a, n, rows = t
    lines = list(c.md[f].lines)
    for k in range(a, a + n):
        lines[k] = '    ' + lines[k]
    c.write(f, lines)
    return '%s:%d every line of the table indented by four spaces (renders as code)' % (f, a + 1)


def m_paragraph_indented(c):
    t = c.pick(c.prose(8, ('p',)))
    if not t:
        return None
    f, k, line = t
    if k == 0 or c.md[f].lines[k - 1].strip() or line.startswith(' '):
        return m_paragraph_indented(c) if c.rnd.random() < 0.9 else None
    return _edit(c, f, k, '    ' + line, 'paragraph indented by four spaces (renders as code)')


def m_table_row_duplicated(c):
    t = c.pick([x for x in _tables(c) if len(x[3]) > 1])
    if not t:
        return None
    f, a, n, rows = t
    k = a + c.rnd.randrange(2, n)
    lines = list(c.md[f].lines)
    lines.insert(k + 1, lines[k])
    c.write(f, lines)
    return '%s:%d table row duplicated' % (f, k + 1)


def m_table_header_erased(c):
    t = c.pick(_tables(c))
    if not t:
        return None
    f, a, n, rows = t
    _set_row(c, f, a, [''] * len(rows[0]))
    return '%s:%d every header cell of the table erased' % (f, a + 1)


def m_table_header_cell_erased(c):
    t = c.pick([x for x in _tables(c) if any(x[3][0])])
    if not t:
        return None
    f, a, n, rows = t
    k = c.pick([i for i, x in enumerate(rows[0]) if x])
    _set_row(c, f, a, rows[0][:k] + [''] + rows[0][k + 1:])
    return '%s:%d header cell %r erased' % (f, a + 1, rows[0][k][:40])


def m_table_headers_swapped(c):
    cands = [(x, i, j) for x in _tables(c) for i in range(len(x[3][0])) for j in range(i + 1, len(x[3][0])) if x[3][0][i] != x[3][0][j]]
    t = c.pick(cands)
    if not t:
        return None
    (f, a, n, rows), i, j = t
    h = list(rows[0])
    h[i], h[j] = h[j], h[i]
    _set_row(c, f, a, h)
    return '%s:%d header cells %d and %d swapped' % (f, a + 1, i + 1, j + 1)


def _readme_overview(lines):
    end = [i for i, l in enumerate(lines) if l.startswith('> Source: ')][0]
    return [i for i in range(1, end) if lines[i].strip()]


def m_readme_overview_line_deleted(c):
    p, lines = _readme(c)
    k = c.pick(_readme_overview(lines))
    old = lines[k]
    del lines[k]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d overview line %r deleted' % (k + 1, old[:50])


def m_readme_overview_deleted(c):
    p, lines = _readme(c)
    ks = set(_readme_overview(lines))
    open(p, 'w', encoding='utf8').write('\n'.join(l for i, l in enumerate(lines) if i not in ks))
    return 'README.md: all %d overview lines deleted' % len(ks)


def m_readme_overview_truncated(c):
    p, lines = _readme(c)
    ks = [k for k in _readme_overview(lines) if len(lines[k].split()) > 14]
    k = c.pick(ks)
    if k is None:
        return None
    m = re.search(r'(?<=[.:,]) ', lines[k][20:])
    if not m:
        return None
    lines[k] = lines[k][:20 + m.start()]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d overview paragraph cut short' % (k + 1)


def m_readme_fence_added(c):
    p, lines = _readme(c)
    lang = c.rnd.choice(['text', '', 'mermaid'])
    body = 'flowchart TD\n    a["Completely invented"] --> b["course material"]' if lang == 'mermaid' else 'Completely invented course material.'
    lines += ['```' + lang, body, '```', '']
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md: invented fenced block (%s) appended' % (lang or 'no language')


def m_key_note_added(c):
    """a second, contradictory answer-key annotation right under (or next to) the verified one"""
    b = c.pick([b for b in _binds(c, 'key') if b.get('alt')])
    if not b:
        return None
    lines = list(c.md[b['file']].lines)
    i = b['lines'][0] - 1
    alt = b['alt'](lines[i])
    notes = [m.group(0) for m in C.NOTE_RX.finditer(alt) if m.group(0) not in lines[i]]
    if alt == lines[i]:
        return None
    if lines[i].lstrip().startswith('|') or not notes:
        lines.insert(i + 1, alt)
        what = 'second line with another key'
    elif c.rnd.random() < 0.5:
        lines.insert(i + 1, notes[0])
        what = 'contradictory note %s on the next line' % notes[0][:50]
    else:
        lines[i] = lines[i] + ' ' + notes[0]
        what = 'contradictory note %s appended to the line' % notes[0][:50]
    c.write(b['file'], lines)
    return '%s:%d %s: %s' % (b['file'], i + 1, b['ex'], what)


def m_key_note_on_option(c):
    b = c.pick(_binds(c, 'option') + _binds(c, 'row'))
    if not b:
        return None
    i = c.pick(b['lines']) - 1
    old = c.md[b['file']].lines[i]
    note = c.rnd.choice(['*(correct)*', '*(correct answer)*', '*(incorrect)*', '*(answer key: this one)*'])
    new = (old.rstrip()[:-1].rstrip() + ' ' + note + ' |') if old.lstrip().startswith('|') else old + ' ' + note
    return _edit(c, b['file'], i, new, '%s: unverified annotation %s added to an item' % (b['ex'], note))


def m_calc_kind_unmarked(c):
    t = c.pick(_calc(c))
    if not t:
        return None
    f, a, b = t
    rx = r'\*\((dropdown|slider|checkbox|number field|off|min|max|shown as|\w+, caching (?:on|off))\)\*'
    k = c.pick([i for i in range(a, b) if c.md[f].lines[i].startswith('|') and re.search(rx, c.md[f].lines[i])])
    if k is None:
        return None
    ms = list(re.finditer(rx, c.md[f].lines[k]))
    m = c.pick(ms)
    old = c.md[f].lines[k]
    return _edit(c, f, k, old[:m.start()] + m.group(1) + old[m.end():], 'calculator table: editorial word %r taken out of its note' % m.group(1))


def m_heading_deleted(c):
    cands = [(f, u.line - 1) for f, md in c.md.items() for u in md.units if u.kind == 'h' and u.line > 1]
    t = c.pick(cands)
    if not t:
        return None
    return _edit(c, t[0], t[1], None, 'heading deleted')


def m_heading_changed(c):
    cands = [(f, u.line - 1) for f, md in c.md.items() for u in md.units if u.kind == 'h' and u.line > 1 and re.search(r'[A-Za-z]{5,}', u.raw)]
    t = c.pick(cands)
    if not t:
        return None
    old = c.md[t[0]].lines[t[1]]
    return _edit(c, t[0], t[1], re.sub(r'([A-Za-z]{5,})', lambda m: m.group(1)[::-1].capitalize(), old, count=1), 'heading changed')


def m_readme_index_text_changed(c):
    p, lines = _readme(c)
    ks = [k for k, l in enumerate(lines) if re.match(r'\d+\. \[', l)]
    k = c.pick(ks)
    lines[k] = (lines[k].rsplit('; ', 1)[0] if '; ' in lines[k] else lines[k].split(' — ')[0] + ' — Overview') if c.rnd.random() < 0.5 or ' — ' not in lines[k] else lines[k].split(' — ')[0]
    open(p, 'w', encoding='utf8').write('\n'.join(lines))
    return 'README.md:%d text after the index link changed' % (k + 1)


RANDOM += [m_heading_deleted, m_heading_changed, m_readme_index_text_changed]
REPEATS = dict(REPEATS)
REPEATS.update({m_heading_deleted: 10, m_heading_changed: 6})
RANDOM += [m_validation_message_deleted, m_script_string_deleted, m_hover_definition_deleted, m_html_comment_wrap, m_html_hidden,
           m_table_indented, m_paragraph_indented, m_table_row_duplicated, m_table_header_erased, m_table_header_cell_erased,
           m_table_headers_swapped, m_readme_overview_line_deleted, m_readme_overview_truncated, m_readme_fence_added,
           m_key_note_added, m_key_note_on_option, m_calc_kind_unmarked]
ONCE += [m_readme_overview_deleted]
REPEATS.update({m_validation_message_deleted: 6, m_script_string_deleted: 12, m_hover_definition_deleted: 8, m_html_comment_wrap: 8,
                m_table_indented: 8, m_table_row_duplicated: 10, m_table_header_erased: 10, m_table_header_cell_erased: 8,
                m_table_headers_swapped: 10, m_readme_overview_line_deleted: 4, m_key_note_added: 8, m_key_note_on_option: 8,
                m_calc_kind_unmarked: 6, m_html_hidden: 4, m_paragraph_indented: 4})


# ------------------------------------------------------------------ the corruptions named in the review findings
# (file prefix, operation, argument[, argument]); operations: sub = replace first occurrence, suball = replace all,
# delline = delete the first line containing the text, delall = delete every line matching the regex,
# swaplines = swap the first lines containing each text, delblock = delete the first ```mermaid block(s)
REVIEW = {
    'claude-platform-solution-design': [
        ('exercise row deleted (SDKs)', '03-', 'delline', '| SDKs | Build-time Interfaces |'),
        ('correct answer A -> B (scenario 2)', '10-', 'sub', '*(Correct answer: A.)*', '*(Correct answer: B.)*'),
        ('two rationales swapped', '10-', 'swaplines', '- *(Correct, A)* The AWS enterprise', '- *(Incorrect, B)* Governance is a real'),
        ('both Mermaid diagrams of section 05 deleted', '05-', 'delblock', 'all'),
        ('pattern-table headers rotated', '05-', 'sub', '| Factor | The question to answer | Augmented LLM | Workflow | Agent |', '| The question to answer | Augmented LLM | Workflow | Agent | Factor |'),
        ('"fine-tuning" -> "fine tuning"', '05-', 'sub', 'reach for fine-tuning.', 'reach for fine tuning.'),
        ('$49,500/mo -> $1/mo', '08-', 'sub', '$49,500/mo', '$1/mo'),
        ('README link -> missing.md', 'README', 'sub', '(03-platform-map-and-primitives.md)', '(missing.md)'),
        ('2nd review: n1 --> n2 reversed', '05-', 'sub', '    n1 --> n2', '    n2 --> n1'),
        ('2nd review: n2 --> n3 replaced by a duplicate n1 --> n2', '05-', 'sub', '    n2 --> n3', '    n1 --> n2'),
        ('2nd review: autonomy LOW label deleted', '05-', 'sub', '"MODEL AUTONOMY: LOW"', '"MODEL AUTONOMY"'),
        ('2nd review: Agent moved to the opposite region', '05-', 'sub', 'Agent: [0.28, 0.83]', 'Agent: [0.72, 0.17]'),
        ('3rd review: "Answer every item before submitting." deleted (S06)', '03-', 'delnth', 'Answer every item before submitting.', 1),
        ('3rd review: "Type a one-sentence reason ..." deleted (S25)', '09-', 'delnth', 'Type a one-sentence reason for every task before submitting.', 1),
        ('3rd review: "Answer every item before submitting." deleted (S25)', '09-', 'delnth', 'Answer every item before submitting.', 1),
        ('3rd review: "Select an answer before submitting." deleted (S23)', '08-', 'delnth', 'Select an answer before submitting.', 1),
        ('3rd review: "Answer all five scenarios ..." deleted (S30)', '10-', 'delnth', 'Answer all five scenarios before submitting.', 1),
        ('3rd review: "Select an option before submitting." deleted (S31)', '11-', 'delnth', 'Select an option before submitting.', 1),
        ('3rd review: S17 RAG hover definition deleted (S16 keeps the same text)', '06-', 'delnth', '- **RAG**: ', 2),
    ],
    'enterprise-integration-production': [
        ('Mermaid diagram deleted', '05-', 'delblock', 'all'),
        ('Evals item 1 answer -> model-based', '02-', 'sub', '- **1** *(correct bucket: Code-based eval)*', '- **1** *(correct bucket: Model-based eval)*'),
        ('calculator control/readout tables deleted', '03-', 'delall', r'^\| (\*\(Control|Model tier|Prompt caching|Max_tokens|Call-volume|\*\(Readout|Est\. monthly|p95 latency)'),
        ('latency threshold ≤3s -> ≥3s', '03-', 'sub', '≤3s', '≥3s'),
        ('first README link broken', 'README', 'sub', '(01-module-introduction.md)', '(01-module-intro.md)'),
        ('two feedback cues swapped', '02-', 'swaplines', '- **1** *(correct bucket', '- **2** *(correct bucket'),
        ('calculator reduced: one results row deleted', '03-', 'delline', '| 2048 | '),
        ('2nd review: n6 --> n4 replaced by a duplicate n5 --> n1', '05-', 'sub', '    n6 --> n4', '    n5 --> n1'),
        ('2nd review: every arrow reversed', '05-', 'subreall', r'(?m)^    (n\d) --> (n\d)$', r'    \2 --> \1'),
        ('2nd review: flowchart TD -> BT', '05-', 'sub', 'flowchart TD', 'flowchart BT'),
        ('3rd review: paragraph at 04-sizing.md:9 wrapped as **<!--**...**-->**', '04-', 'wrapline', 9),
        ('3rd review: control kind "dropdown" taken out of its note', '03-', 'sub', '| *(dropdown)* |', '| dropdown |'),
        ('3rd review: control kind "slider" taken out of its note', '03-', 'sub', '| *(slider)* |', '| slider |'),
        ('2nd review: unmarked sentence after the controls note', '03-', 'sub', '*(Controls: every input of the calculator)*', '*(Controls: every input of the calculator)*\n\nCalculator certainty is guaranteed for all future workloads.'),
        ('completion screen and teaser restored', '08-', 'append', 'Module 3 covers responsible AI, safety, and risk for Architects: guardrail design, regulated-industry considerations, and human-in-the-loop validation strategies.'),
    ],
    'responsible-ai-safety-risk-for-architects': [
        ('Fairness Mermaid diagram deleted', '04-', 'delblock', 'all'),
        ('compliance table cell "Security lead" deleted', '06-', 'subre', r'\| Security lead[^|]*\|', '|'),
        ('routing option B "Correct." -> "Not quite."', '05-', 'sub', '  - **Correct.** Both targets met.', '  - **Not quite.** Both targets met.'),
        ('README Guardrails link broken', 'README', 'sub', '(03-guardrails.md)', '(03-guardrail.md)'),
        ('stop_reason code punctuation changed', '03-', 'sub', '`stop_reason: "refusal"`', '`stop_reason = "refusal"`'),
        ('placeholder lines joined with slashes', '03-', 'subre', r'(Risk 1: [^\n]*)<br/>\n(Risk 2: [^\n]*)<br/>\n(Risk 3: [^\n]*)', r'\1 / \2 / \3'),
        ('"What comes next" teaser restored', '07-', 'append', '### What comes next'),
        ('3rd review: README overview (lines 3, 5, 7, 9) deleted', 'README', 'dellines', [3, 5, 7, 9]),
        ('2nd review: n3 --> n5 commented out', '04-', 'sub', '    n3 --> n5', '    %% n3 --> n5'),
        ('2nd review: n1 --> n2 reversed', '04-', 'sub', '    n1 --> n2', '    n2 --> n1'),
        ('2nd review: control grid replaced by a line of its five labels', '03-', 'subre', r'\|  \| Model-based \| Deterministic \|\n\|---\|---\|---\|\n\| Input Screening \|  \|  \|\n\| Output Screening \|  \|  \|\n\| Action Authorization \|  \|  \|', 'Model-based · Deterministic · Input Screening · Output Screening · Action Authorization'),
    ],
    'stakeholder-engagement-lifecycle-gtm': [
        ('all three S04 feedback messages deleted', '02-', 'delall', r'^> (Items 1 through 3|Item 4 is the assumption)'),
        ('S10 answer key deleted', '04-', 'delall', r'^\*\(answer key from the page script'),
        ('S04 Mermaid diagram deleted', '02-', 'delblock', 'all'),
        ('S13 Mermaid diagram deleted', '05-', 'delblock', 'all'),
        ('"AWS Bedrock" table cell erased', '06-', 'sub', '| AWS Bedrock | Region-configurable', '|  | Region-configurable'),
        ('"Claude" -> "claude" throughout Discovery', '02-', 'suball', 'Claude', 'claude'),
        ('README Discovery link broken', 'README', 'sub', '(02-discovery.md)', '(02-discover.md)'),
        ('3rd review: the five header cells of the decision table erased', '06-', 'sub', '| *(Variables set)* | Recommended primary platform | Secondary platform | Required outcome fields for reuse | *(Rationale)* |', '|  |  |  |  |  |'),
        ('3rd review: primary/secondary headings swapped', '06-', 'sub', '| *(Variables set)* | Recommended primary platform | Secondary platform |', '| *(Variables set)* | Secondary platform | Recommended primary platform |'),
        ('3rd review: AWS/Strict/Compliance-sensitive row duplicated', '06-', 'dupafter', '| AWS<br/>Strict<br/>Compliance-sensitive |'),
        ('3rd review: by-cloud table headings swapped', '06-', 'sub', '| Primary cloud platform | Recommended primary platform | Secondary platform |', '| Primary cloud platform | Secondary platform | Recommended primary platform |'),
        ('3rd review: by-obligation row duplicated', '06-', 'dupafter', '| Strict | Control in place'),
        ('3rd review: invented text fence appended to the README', 'README', 'append', '```text\nCompletely invented course material.\n```'),
        ('2nd review: Documentation x-axis reversed', '05-', 'sub', 'x-axis "Handoff recipient" --> "Compliance reviewer"', 'x-axis "Compliance reviewer" --> "Handoff recipient"'),
        ('2nd review: upper quadrants swapped', '05-', 'subre', r'quadrant-1 "Compliance · Intention"\n    quadrant-2 "Handoff · Intention"', 'quadrant-1 "Handoff · Intention"\n    quadrant-2 "Compliance · Intention"'),
        ('2nd review: axes and quadrants replaced by isolated labels', '05-', 'subre', r'quadrantChart\n(.|\n)*?\n```', 'flowchart TD\n    a["Handoff recipient"]\n    b["Compliance reviewer"]\n    c["Documents evidence"]\n    d["Documents intention"]\n    e["Compliance · Intention"]\n    f["Handoff · Intention"]\n    g["Handoff · Evidence"]\n    h["Compliance · Evidence"]\n```'),
        ('2nd review: checkpoint diagram moved before the teaching screen', '05-', 'movediagram', 6),
        ('2nd review: Discovery layout link made a visible connection', '02-', 'sub', 'g1 ~~~ g2', 'g1 --- g2'),
        ('S16 fallback outputs deleted', '06-', 'delall', r'^\| (AWS|GCP|Microsoft Foundry|Direct \(no cloud\)) \| (AWS Bedrock|GCP Vertex AI|Microsoft Foundry route|Direct Anthropic API) \|'),
    ],
    'developer-productivity-enablement': [
        ('all S03 feedback deleted', '02-', 'delall', r'^> \*\*(Correct|Partial|Incorrect)\.\*\*'),
        ('all S05 feedback deleted', '03-', 'delall', r'^> \*\*Correct\.\*\* This checklist'),
        ('every answer annotation deleted', '02-', 'delall', r'^\*\(correct mechanism: '),
        ('scenario A answer plugin -> API', '02-', 'sub', '*(correct mechanism: Plugin distributed org-wide (or to all relevant groups))*', '*(correct mechanism: API Skill (Messages API container))*'),
        ("scenario C option 'Org-provisioned Skill' deleted", '02-', 'delall', r'^- Org-provisioned Skill$'),
        ("'Latency spiked' cell deleted", '04-', 'sub', '| Latency spiked |', '|'),
        ('a table column separator removed', '04-', 'sub', '| Latency spiked | Context size grew', '| Latency spiked Context size grew'),
        ('CLAUDE.md capitalization changed', '02-', 'sub', 'CLAUDE.md', 'Claude.md'),
        ('unmarked invented four-word sentence', '02-', 'append', 'Teams often skip this.'),
        ('README link broken', 'README', 'sub', '(04-ops-support.md)', '(04-ops.md)'),
        ('README title "and" -> "&"', 'README', 'sub', '# Team Enablement and Operational Productivity', '# Team Enablement & Operational Productivity'),
        ('3rd review: every table line of 04-ops-support.md indented four spaces', '04-', 'subreall', r'(?m)^\|', '    |'),
        ('3rd review: contradictory key after scenario A', '02-', 'sub', '*(correct mechanism: Plugin distributed org-wide (or to all relevant groups))*', '*(correct mechanism: Plugin distributed org-wide (or to all relevant groups))*\n*(correct mechanism: API Skill (Messages API container))*'),
        ('2nd review: table separator at 04-ops-support.md:22 deleted', '04-', 'delline', '|---|---|---|'),
        ('2nd review: settings and skills link targets swapped', '05-', 'swaptargets', 0, 1),
        ('2nd review: paragraph at 04-ops-support.md:17 duplicated at the end', '04-', 'dupline', 17),
        ('2nd review: descriptor after the URL on the README Source line', 'README', 'subre', r'(?m)^(> Source: \S+)$', r'\1 (Partner Academy, Claude Certified Architect – Professional prep)'),
    ],
}


def apply_review(folder, spec):
    name, prefix, op = spec[0], spec[1], spec[2]
    fn = [f for f in sorted(os.listdir(folder)) if f.startswith(prefix)][0]
    p = os.path.join(folder, fn)
    t = open(p, encoding='utf8').read()
    old = t
    if op == 'sub':
        t = t.replace(spec[3], spec[4], 1)
    elif op == 'suball':
        t = '\n'.join(l if l.startswith('> Source:') else l.replace(spec[3], spec[4]) for l in t.split('\n'))
    elif op == 'subre':
        t = re.sub(spec[3], spec[4], t, count=1)
    elif op == 'delline':
        ls = t.split('\n')
        k = [i for i, l in enumerate(ls) if spec[3] in l]
        if k:
            del ls[k[0]]
        t = '\n'.join(ls)
    elif op == 'delall':
        t = '\n'.join(l for l in t.split('\n') if not re.search(spec[3], l))
    elif op == 'swaplines':
        ls = t.split('\n')
        a = [i for i, l in enumerate(ls) if l.startswith(spec[3])]
        b = [i for i, l in enumerate(ls) if l.startswith(spec[4])]
        if a and b:
            ls[a[0]], ls[b[0]] = ls[b[0]], ls[a[0]]
        t = '\n'.join(ls)
    elif op == 'delblock':
        t = re.sub(r'<!-- diagram from the module -->\n\n```mermaid\n.*?\n```\n', '', t, flags=re.S)
    elif op == 'delnth':
        ls = t.split('\n')
        k = [i for i, l in enumerate(ls) if spec[3] in l]
        if len(k) >= spec[4]:
            del ls[k[spec[4] - 1]]
        t = '\n'.join(ls)
    elif op == 'wrapline':
        ls = t.split('\n')
        ls[spec[3] - 1] = '**<!--**' + ls[spec[3] - 1] + '**-->**'
        t = '\n'.join(ls)
    elif op == 'dellines':
        t = '\n'.join(l for i, l in enumerate(t.split('\n')) if i + 1 not in spec[3])
    elif op == 'dupafter':
        ls = t.split('\n')
        k = [i for i, l in enumerate(ls) if l.startswith(spec[3])]
        if k:
            ls.insert(k[0] + 1, ls[k[0]])
        t = '\n'.join(ls)
    elif op == 'subreall':
        t = re.sub(spec[3], spec[4], t)
    elif op == 'movediagram':            # the first diagram (marker + block) moved up to line spec[3]
        m = re.search(r'<!-- diagram from the module -->\n\n```mermaid\n.*?\n```\n\n', t, flags=re.S)
        ls = (t[:m.start()] + t[m.end():]).split('\n')
        ls[spec[3] - 1:spec[3] - 1] = m.group(0).rstrip('\n').split('\n') + ['']
        t = '\n'.join(ls)
    elif op == 'swaptargets':
        L = list(C.LINK_RX.finditer(t))
        a, b = L[spec[3]], L[spec[4]]
        t = t[:a.start(2)] + b.group(2) + t[a.end(2):b.start(2)] + a.group(2) + t[b.end(2):]
    elif op == 'dupline':
        ls = t.split('\n')
        t = t.rstrip('\n') + '\n\n' + ls[spec[3] - 1] + '\n'
    elif op == 'append':
        t = t + '\n' + spec[3] + '\n'
    if t == old:
        return False
    open(p, 'w', encoding='utf8').write(t)
    return True


def run(slug, folder=None, verbose=False):
    folder = folder or C.SLUGS[slug]
    if not os.path.isabs(folder):
        folder = os.path.join(C.REPO, 'Claude_Academy', folder)
    base = C.check(slug, folder)
    print('== %s  (%s)' % (slug, folder))
    if base.errors:
        print('  clean folder FAILS the strict check (%d failures): fix that first' % len(base.errors))
        return 0, 1, 0
    caught = missed = 0
    na = []
    tmp = tempfile.mkdtemp(prefix='mutate_arch_')
    try:
        for mut in RANDOM + ONCE:
            reps = REPEATS.get(mut, REPEAT) if mut in RANDOM else 1
            for rep in range(reps):
                work = os.path.join(tmp, 'w')
                if os.path.exists(work):
                    shutil.rmtree(work)
                shutil.copytree(folder, work)
                c = Ctx(slug, work, random.Random('%s/%s/%d' % (slug, mut.__name__, rep)))
                c.binds = base.binds
                desc = mut(c)
                name = mut.__name__[2:] + ('#%d' % (rep + 1) if reps > 1 else '')
                if desc is None:
                    if rep == 0:
                        na.append(mut.__name__[2:])
                    if verbose:
                        print('  n/a     %-30s' % name)
                    break
                r = C.check(slug, work)
                if r.errors:
                    caught += 1
                    if verbose:
                        print('  caught  %-30s %s\n            -> %s' % (name, desc[:150], r.errors[0][:170]))
                else:
                    missed += 1
                    print('  MISSED  %-30s %s' % (name, desc))
        for spec in REVIEW.get(slug, []):
            work = os.path.join(tmp, 'w')
            if os.path.exists(work):
                shutil.rmtree(work)
            shutil.copytree(folder, work)
            name = 'review: ' + spec[0]
            if not apply_review(work, spec):
                missed += 1
                print('  STALE   %s (the text it corrupts is no longer in the folder: update REVIEW)' % name)
                continue
            r = C.check(slug, work)
            if r.errors:
                caught += 1
                if verbose:
                    print('  caught  %s\n            -> %s' % (name, r.errors[0][:170]))
            else:
                missed += 1
                print('  MISSED  %s' % name)
        # probes of the coverage guard: the checker itself is weakened and must notice
        import arch_exercises as E
        orig = E.SPECS[slug]

        def drop_one(src, f, R):
            n0 = len(R.binds)
            orig(src, f, R)
            first = [b['ex'] for b in R.binds[n0:] if b['ex'].startswith('exercise ')][0]
            R.binds[n0:] = [b for b in R.binds[n0:] if b['ex'] != first]
        for name, spec in (('probe: exercise spec replaced by a no-op', lambda *a: None), ('probe: one exercise left unverified', drop_one)):
            E.SPECS[slug] = spec
            try:
                r = C.check(slug, folder)
            finally:
                E.SPECS[slug] = orig
            if r.errors:
                caught += 1
                if verbose:
                    print('  caught  %s\n            -> %s' % (name, r.errors[0][:170]))
            else:
                missed += 1
                print('  MISSED  %s' % name)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('  %s: caught %d, missed %d, not applicable %d (kinds: %s)' % (slug, caught, missed, len(na), ', '.join(na) or 'none'))
    return caught, missed, len(na)


def targets(args):
    """[(slug, folder or None)] from `<slug>`, `<slug> <folder>` or `<folder>` arguments"""
    byfolder = {v: k for k, v in C.SLUGS.items()}
    out = []
    for a in args:
        base = os.path.basename(a.rstrip('/'))
        if a in C.SLUGS:
            out.append([a, None])
        elif out and out[-1][1] is None and (byfolder.get(base) in (None, out[-1][0])):
            out[-1][1] = a
        elif base in byfolder:
            out.append([byfolder[base], a])
        else:
            sys.exit('unknown module %r: give a slug (%s) and/or its folder' % (a, ', '.join(C.SLUGS)))
    return out or [[s, None] for s in C.SLUGS]


def main():
    tot = [0, 0, 0]
    for slug, folder in targets([a for a in sys.argv[1:] if not a.startswith('-')]):
        r = run(slug, folder, '-v' in sys.argv)
        tot = [x + y for x, y in zip(tot, r)]
    print('TOTAL: caught %d, missed %d, not applicable %d' % tuple(tot))
    sys.exit(1 if tot[1] else 0)


if __name__ == '__main__':
    main()
