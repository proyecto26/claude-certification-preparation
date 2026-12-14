#!/usr/bin/env python3
"""Check the Markdown lesson files of one Architect - Professional module against the saved module page.
The module slug comes from this file's name (check_<slug>.py). Run: python3 -I check_<slug>.py
1. forward: every sentence of 4+ words in each content screen of the HTML (nav, scripts, styles, buttons,
   empty select placeholders, the checkpoint counter and the module quiz excluded) is in the lesson file
   of its menu section, in order;
2. reverse: every sentence of 6+ words in the lesson files and README is in the HTML (DOM text or inline
   scripts, where the feedback texts live). Editor notes written as *( ... )* and the Source lines are skipped.
Exit code 0 only if both counts are 0."""
import re, os, sys, glob, html
from html.parser import HTMLParser

A = 'tools/academy'
REPO = '.'
SLUG = os.path.basename(__file__)[len('check_'):-3]
INLINE = {'strong', 'b', 'em', 'i', 'u', 'a'}
DROP = {'script', 'style', 'button', 'textarea', 'nav', 'aside', 'footer'}
DROP_IDS = {'certCount', 'certCountLabel', 'splash'}
DROP_CLASSES = {'topbar'}
VOID = {'br', 'meta', 'input', 'img', 'hr', 'link'}


def norm(t):
    t = html.unescape(t).replace('\xa0', ' ').lower()
    t = re.sub(r'[*#>|_`]', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def words(t):
    return len([w for w in t.split() if re.search(r'[a-z0-9]', w)])


def sentences(t):
    return [x for x in re.split(r'(?<=[.!?])\s+', t) if x]


class Ex(HTMLParser):
    """text fragments per screen; a fragment ends at every non-inline element boundary"""
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack, s.drop, s.screen, s.buf = [], 0, None, ''
        s.frags = {}     # screen id -> [fragment]
        s.alltext = []

    def flush(s):
        t = norm(s.buf)
        s.buf = ''
        if t:
            s.alltext.append(t)
            if s.screen and not s.drop:
                s.frags.setdefault(s.screen, []).append(t)

    def handle_starttag(s, t, a):
        a = dict(a)
        if t not in INLINE:
            s.flush()
        if t in VOID:
            return
        dropped = (t in DROP or a.get('id') in DROP_IDS or bool(DROP_CLASSES & set((a.get('class') or '').split()))
                   or (t == 'option' and a.get('value') == ''))
        if t == 'section':
            s.screen = a.get('id')
        s.stack.append((t, dropped))
        s.drop += dropped

    def handle_startendtag(s, t, a):
        if t not in INLINE:
            s.flush()

    def handle_endtag(s, t):
        if t not in INLINE:
            s.flush()
        if t in VOID:
            return
        while s.stack:
            tt, d = s.stack.pop()
            s.drop -= d
            if tt == t:
                break
        if t == 'section':
            s.screen = None

    def handle_data(s, d):
        if s.stack and s.stack[-1][0] in ('script', 'style'):
            return
        s.buf += d


def md_norm(text):
    text = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'\1', text)
    text = re.sub(r'^\|?[\s:|-]*---[\s:|-]*\|?$', '', text, flags=re.M)
    text = text.replace('<br/>', ' ').replace('\\|', '|')
    return norm(text)


def main():
    src = open('%s/partner/%s.html' % (A, SLUG)).read()
    folder = glob.glob('%s/Claude_Academy/architect-professional-*-%s' % (REPO, SLUG))[0]
    js = '\n'.join(re.findall(r'<script[^>]*>(.*?)</script>', src, flags=re.S))
    labels = re.findall(r"label: '([^']+)'", re.search(r'const SECTIONS = \[(.*?)\];', js, re.S).group(1))
    screens = re.findall(r"\{ id:'(\w+)', section:(\d+), title:(['\"])(.*?)\3", js)
    files = sorted(f for f in os.listdir(folder) if re.match(r'\d\d-', f))
    assert len(files) == len(labels), (files, labels)
    ex = Ex()
    ex.feed(src)
    ex.flush()
    quiz = [sid for sid, _, _, title in screens if title.lower().startswith('module quiz')]
    bad = 0
    print('== %s -> %s' % (SLUG, os.path.basename(folder)))
    print('module quiz screens skipped:', quiz or 'none in this module')
    for i, fn in enumerate(files):
        ids = [sid for sid, si, _, _ in screens if int(si) == i and sid != 'CERT' and sid not in quiz]
        if labels[i] == 'Module Complete':
            ids = ['CERT']
        md = md_norm(open(os.path.join(folder, fn)).read())
        pos, missing, disorder, n = 0, [], [], 0
        for sid in ids:
            for frag in ex.frags.get(sid, []):
                for sent in sentences(frag):
                    if words(sent) < 4:
                        continue
                    n += 1
                    j = md.find(sent, pos)
                    if j >= 0:
                        pos = j + len(sent)
                    elif sent in md:
                        disorder.append((sid, sent))
                    else:
                        missing.append((sid, sent))
        print('%-28s screens %-22s sentences %3d  missing %d  out-of-order %d' % (fn, ','.join(ids), n, len(missing), len(disorder)))
        for sid, sent in missing:
            print('   MISSING [%s] %s' % (sid, sent[:160]))
        for sid, sent in disorder:
            print('   ORDER   [%s] %s' % (sid, sent[:160]))
        bad += len(missing) + len(disorder)
    unplaced = [sid for sid in ex.frags if sid not in [s[0] for s in screens]]
    if unplaced:
        print('screens in the DOM but not in SCREENS:', unplaced)
        bad += len(unplaced)
    # reverse
    jstext = re.sub(r'<[^>]+>', ' ', js.replace("\\'", "'"))
    corpus = ' '.join(ex.alltext) + ' ' + norm(jstext)
    invented, n = [], 0
    for fn in files + ['README.md']:
        text = open(os.path.join(folder, fn)).read()
        text = re.sub(r'\*\(.*?\)\*', '', text)
        for line in text.split('\n'):
            if line.startswith('> Source:') or line.startswith('Source:'):
                continue
            if fn == 'README.md' and re.match(r'\d+\. \[', line):
                continue
            line = re.sub(r'^\s*(>\s*)*(\d+\.|-)\s+', '', line)
            for unit in re.split(r'\||<br/>|·', line.replace('\\|', '\x00')):
                for sent in sentences(md_norm(unit.replace('\x00', '|'))):
                    if words(sent) < 6:
                        continue
                    n += 1
                    if sent not in corpus:
                        invented.append((fn, sent))
    print('reverse: %d sentences of 6+ words checked, not in the HTML: %d' % (n, len(invented)))
    for fn, sent in invented:
        print('   INVENTED [%s] %s' % (fn, sent[:200]))
    bad += len(invented)
    sys.exit(1 if bad else 0)


main()
