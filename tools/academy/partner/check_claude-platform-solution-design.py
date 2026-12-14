#!/usr/bin/env python3
"""Check the Markdown lesson files of claude-platform-solution-design against the saved module page.

Forward : every sentence (4+ words) of every content screen in the HTML (visible and hidden text, without nav,
          scripts, styles) appears in that section's lesson file, in document order.
          Dropdown <option> texts repeat in every row of a matching exercise, so they are checked for presence only;
          the same goes for attribute text (placeholders, hover definitions) and for the feedback strings that the
          inline script writes into the page (they have no position in the DOM).
Reverse : every prose sentence (6+ words) of the lesson files exists in the page (DOM text, attributes, script strings).
Exit code 0 only if both checks report 0 problems.
"""
import sys, re, os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from m1dom import parse, N

SLUG = 'claude-platform-solution-design'
OUT = './Claude_Academy/architect-professional-01-' + SLUG
html = open(f'{HERE}/{SLUG}.html', encoding='utf8').read()
root = parse(html)
main = root.find('main')
SEC = {s.get('id'): s for s in main.els() if s.name == 'section'}
js = max((s.text() for s in root.find_all('script')), key=len)
SECTIONS = [(m.group(1), m.group(2).split("','")) for m in re.finditer(r"\{id:'\w+',\s*label:'([^']*)',\s*screens:\['([^\]]*)'\]\}", js)]
files = sorted(f for f in glob.glob(OUT + '/[0-9][0-9]-*.md'))
assert len(files) == len(SECTIONS) == 12, (len(files), len(SECTIONS))

BLOCK = {'p', 'div', 'li', 'ul', 'ol', 'h1', 'h2', 'h3', 'h4', 'td', 'th', 'tr', 'table', 'summary', 'details', 'label',
         'blockquote', 'button', 'option', 'select', 'section', 'br', 'textarea', 'thead', 'tbody', 'text', 'svg'}
# navigation / control chrome that the brief says to drop (all shorter than 4 words anyway, listed for clarity)
CHROME = {'submit', 'skip for now', 'flip', 'choose', 'review module', 'start over'}
# placeholder the script overwrites with "N of 11 checkpoints passed" (written as a note in the lesson file)
CHROME.add('0 of 0 checkpoints passed')


def norm(t):
    return ' '.join(re.findall(r'[^\W_]+', t.lower()))


def sentences(t):
    return [s for s in re.split(r'(?<=[.!?…])["”’)*]*\s+', t) if s.strip()]


def dom_blocks(n, out, unordered):
    """text blocks in document order; <option> texts go to `unordered`"""
    buf = []

    def flush():
        t = ' '.join(''.join(buf).split())
        buf.clear()
        if t: out.append(t)

    def walk(e):
        for k in e.kids:
            if not isinstance(k, N):
                buf.append(k); continue
            if k.name in ('script', 'style'): continue
            if k.name == 'option':
                t = ' '.join(k.text().split())
                if t: unordered.append(t)
                continue
            if (k.has('s25-exemplar') or k.name in BLOCK or k.has('lo-num') or k.has('diagram-node-num')
                    or (k.parent is not None and k.parent.has('screen-meta'))):
                flush(); walk(k); flush()
            else:
                walk(k)
    walk(n); flush()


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


def strip_tags(s):
    return re.sub(r'<[^>]+>', ' ', s)


# script strings shown to the learner (feedback); deliberately not required in the lesson files:
JS_SKIP = {
    'validation prompt, not content': [
        'Answer all three groups before submitting.', 'Answer every item before submitting.',
        'Type a one-sentence reason for every task before submitting.', 'Select an answer before submitting.',
        'Answer all five scenarios before submitting.', 'Select an option before submitting.', 'Reset all progress?'],
    'dead code: submitS06/S06_RATIONALE belong to radio groups that are not in the page (S06 is a dropdown match)': [
        s for s in js_strings(js) if s.startswith(('<strong>Correct.</strong> Working memory', '<strong>Incorrect.</strong> Working memory',
                                                   '<strong>Correct.</strong> MCP', '<strong>Incorrect.</strong> MCP is', '<strong>Incorrect.</strong> When the same tool',
                                                   '<strong>All correct.</strong> Working memory', '<strong>At least one pairing missed.'))],
    'unreachable fallback/default text (a specific message always replaces it)': [
        s for s in js_strings(js) if s.startswith(('<strong>${correct} of ${total} correct.</strong> Items highlighted', 'Review the highlighted items',
                                                   '<strong>Some matches are off.', '<strong>Several matches are off.',
                                                   '<strong>Start from the task, not the technique.'))],
}
skip_set = {s for v in JS_SKIP.values() for s in v}


def js_feedback():
    out = []
    for s in js_strings(js):
        if s in skip_set: continue
        if not re.search(r'[A-Za-z]{3,} [a-z]{2,} [a-z]{2,}', s): continue      # prose only
        if re.match(r'^(#|\.|\[|input|flex-shrink|<span class)', s) or 'querySelector' in s: continue
        out.append(s)
    for b in main.find_all('button', 'skip-btn'):
        m = re.search(r"fb\.innerHTML='(.*)';", b.get('onclick') or '')
        if m: out.append(m.group(1))
    return out


def md_plain(md):
    md = re.sub(r'<!--.*?-->', ' ', md, flags=re.S)
    md = re.sub(r'<br\s*/?>', ' ', md)
    return md


problems = 0
print('== forward: HTML sentences (4+ words) present, in order, in the section file ==')
for (label, sids), f in zip(SECTIONS, files):
    md = open(f, encoding='utf8').read()
    nmd = norm(md_plain(md))
    missing, ooo, total, pos = [], [], 0, 0
    unordered = []
    for sid in sids:
        blocks = []
        dom_blocks(SEC[sid], blocks, unordered)
        for e in SEC[sid].walk():
            for a in ('placeholder', 'data-tip'):
                if e.get(a): unordered.append(e.get(a))
        for b in blocks:
            for s in sentences(b):
                ns = norm(s)
                if len(ns.split()) < 4 or ns in CHROME: continue
                total += 1
                i = nmd.find(ns, pos)
                if i >= 0: pos = i + len(ns)
                elif ns in nmd: ooo.append(s)
                else: missing.append(s)
    um = [u for u in unordered if len(norm(u).split()) >= 4 and norm(u) not in nmd]
    problems += len(missing) + len(ooo) + len(um)
    print(f'{os.path.basename(f):42s} sentences {total:4d}  missing {len(missing)}  out-of-order {len(ooo)}  '
          f'options/attributes checked {len(unordered):3d} missing {len(um)}')
    for s in missing: print('   MISSING:', s[:160])
    for s in ooo: print('   OUT-OF-ORDER:', s[:160])
    for s in um: print('   ATTR/OPTION MISSING:', s[:160])

allmd = '\n'.join(open(f, encoding='utf8').read() for f in files)
nall = norm(md_plain(allmd))
fbs = js_feedback()
miss = []
for s in fbs:
    for piece in re.split(r'\$\{[^}]*\}', strip_tags(s)):
        for sent in sentences(piece):
            ns = norm(sent)
            if len(ns.split()) >= 4 and ns not in nall: miss.append(sent)
problems += len(miss)
print(f'script feedback strings checked {len(fbs)}  missing sentences {len(miss)}')
for s in miss: print('   MISSING (script):', s[:160])
for why, v in JS_SKIP.items():
    print(f'   skipped on purpose ({len(v)}): {why}')

print('== reverse: lesson-file prose sentences (6+ words) that are not in the page ==')
corpus = []
blocks = []
dom_blocks(root.find('body'), blocks, blocks)
corpus += blocks
for e in root.find('body').walk():
    for a in ('placeholder', 'data-tip'):
        if e.get(a): corpus.append(e.get(a))
for s in js_strings(js) + js_feedback():
    s = strip_tags(s)
    for tot in ('8', '5'):
        t = s.replace('${correct}', 'N').replace('${total}', tot).replace('${selectedCorrect}', 'N').replace('${required}', '3') \
             .replace('${selectedWrong}', 'M').replace('${cf.p}', '')
        corpus.append(re.sub(r'\$\{[^}]*\}', ' ', t))
ncorpus = ' ' + ' '.join(norm(c) for c in corpus) + ' '

LABELS = [r'^- \*\*[^*]+\*\*: ', r'^- \*[^*]+:\* ', r'^- \*[^*]+\* → ', r'^- Option [A-D](?: \(correct\))?: ', r'^- \*\*(?:Correct|Incorrect) \([A-D]\)\.\*\* ',
          r'^\*\*Options[^*]*:\*\* ', r'^\*\*Buckets:\*\* ', r'^\*\*Readouts:\*\* ', r'^\*\*Correct answer:[^*]*\*\*$', r'^> Source: \S+$',
          r'^\*\*Rationale for each option\*\*']
invented, checked, notes = [], 0, 0
for f in files + [OUT + '/README.md']:
    md = open(f, encoding='utf8').read()
    md = re.sub(r'```mermaid.*?```', ' ', md, flags=re.S)
    md = md_plain(md)
    for line in md.split('\n'):
        line = line.strip()
        if line.startswith('>'): line = line.lstrip('> ').strip() if not line.startswith('> Source:') else line
        if not line or line.startswith('```') or re.match(r'^\|[-|]+\|$', line): continue
        notes += len(re.findall(r'\*\([^*]*\)\*', line))
        line = re.sub(r'\*\([^*]*\)\*', ' ', line)            # generator notes in *( … )*: structure, not course text
        for pat in LABELS: line = re.sub(pat, '', line)
        if f.endswith('README.md'):
            line = re.sub(r'^Source: \S+ \(Partner Academy, Claude Certified Architect – Professional prep\)$', '', line)
            line = re.sub(r'^\d+\. \[[^\]]*\]\([^)]*\) — ', '', line)
            parts = line.split('; ')
        elif line.startswith('|'):
            parts = [c for c in re.split(r'(?<!\\)\|', line)]
        else:
            parts = [line]
        for p in parts:
            for s in sentences(p):
                ns = norm(s)
                if len(ns.split()) < 6: continue
                checked += 1
                if ' ' + ns + ' ' not in ncorpus and ns not in ncorpus: invented.append((os.path.basename(f), s))
problems += len(invented)
print(f'sentences checked {checked}  not in page {len(invented)}  (generator notes in *( … )* skipped: {notes})')
for f, s in invented: print('   INVENTED?', f, '|', s[:160])
print('RESULT:', 'OK' if not problems else f'{problems} problem(s)')
sys.exit(1 if problems else 0)
