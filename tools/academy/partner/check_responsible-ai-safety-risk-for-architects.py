#!/usr/bin/env python3
"""Validate the Markdown conversion of the Partner Academy module `responsible-ai-safety-risk-for-architects`.

Forward : every sentence (4+ words) of every content screen in the saved HTML appears, in order,
          in the lesson file of its menu section.
Scripts : every answer/feedback string held in the inline scripts appears in the lesson files.
Reverse : every prose sentence (6+ words) of the lesson files and README exists in the HTML
          (element text, placeholder/tooltip attributes or inline script strings).
Run: python3 check_responsible-ai-safety-risk-for-architects.py   (exit 0 = all counts are 0)
"""
import re, sys, os, json, glob, html as htmllib
from html.parser import HTMLParser
A = os.path.dirname(os.path.abspath(__file__))
SLUG = 'responsible-ai-safety-risk-for-architects'
FOLDER = './Claude_Academy/architect-professional-03-responsible-ai-safety-risk-for-architects'
# Deliberately skipped text (not written to the lesson files), with the reason:
SKIP = {
    'of 0 checkpoints passed': 'progress counter on the completion screen (navigation chrome)',
}
SKIP_SCRIPT_LABELS = {'Skipped'}  # feedback of the "Skip for now" button (navigation chrome)
BLOCK_EXCLUDE = {'script', 'style', 'button', 'textarea', 'select', 'option', 'nav', 'aside', 'footer'}
INLINE = {'strong', 'em', 'span', 'code', 'a', 'b', 'i', 'sup', 'sub', 'u', 'label'}

def toks(s): return re.findall(r'\w+', s.lower())
def norm(s): return ' '.join(toks(s))

class Units(HTMLParser):
    """Collect text units (one per block element) for each <section class="screen">."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.screens = {}; self.cur = None; self.buf = []; self.skip = 0; self.stack = []
    def flush(self):
        t = re.sub(r'\s+', ' ', ''.join(self.buf)).strip(); self.buf = []
        if t and self.cur is not None: self.screens[self.cur].append(t)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('br', 'img', 'input', 'hr'):
            if tag == 'br': self.flush()
            return
        self.stack.append(tag)
        if tag == 'section' and 'screen' in (a.get('class') or '').split():
            self.cur = a.get('id'); self.screens[self.cur] = []
        if tag in BLOCK_EXCLUDE: self.skip += 1
        if tag not in INLINE: self.flush()
        elif tag == 'span': self.buf.append(' ')
    def handle_endtag(self, tag):
        if tag in ('br', 'img', 'input', 'hr'): return
        while self.stack:
            t = self.stack.pop()
            if t in BLOCK_EXCLUDE: self.skip -= 1
            if t not in INLINE: self.flush()
            elif t == 'span': self.buf.append(' ')
            if t == 'section': self.cur = None
            if t == tag: break
    def handle_data(self, d):
        if not self.skip and self.cur is not None: self.buf.append(d)

def sentences(t): return [s for s in re.split(r'(?<=[.!?:;])\s+', t) if s.strip()]

def md_plain(md, drop_notes):
    md = re.sub(r'```mermaid\n.*?```', ' ', md, flags=re.S)
    md = re.sub(r'<!--.*?-->', ' ', md, flags=re.S)
    if drop_notes: md = re.sub(r'\*\((?:[^()]|\([^()]*\))*\)\*', ' ', md)
    md = re.sub(r'\]\(https?://[^)\s]*\)', ']', md)
    return md.replace('\\*', '*')

def main():
    raw = open(os.path.join(A, SLUG + '.html'), encoding='utf-8').read()
    scripts = re.findall(r'<script[^>]*>(.*?)</script>', raw, flags=re.S)
    js = '\n'.join(scripts)
    def const(name):
        m = re.search(r'const %s = (\[.*?\n\];)' % name, js, flags=re.S)
        return m.group(1)
    sections = re.findall(r"label:\s*'((?:[^'\\]|\\.)*)'", const('SECTIONS'))
    scr = re.findall(r"id:'(\w+)',\s*section:(\d+)", const('SCREENS'))
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S)
    p = Units(); p.feed(body[body.find('<main'):body.find('</main>')])
    files = sorted(f for f in glob.glob(os.path.join(FOLDER, '[0-9][0-9]-*.md')))
    used = sorted({int(s) for _, s in scr})
    assert len(files) == len(used), (len(files), used)
    bad = 0
    print('== forward: HTML sentences (4+ words) present and in order ==')
    allmd = ''
    for f, si in zip(files, used):
        md = open(f, encoding='utf-8').read(); allmd += '\n' + md
        hay = norm(md_plain(md, False)); pos = 0; n = miss = ooo = skipped = 0
        for sid, s in scr:
            if int(s) != si: continue
            for unit in p.screens[sid]:
                for sent in sentences(unit):
                    k = norm(sent)
                    if len(k.split()) < 4: continue
                    if any(norm(x) in k for x in SKIP): skipped += 1; continue
                    n += 1
                    i = hay.find(k, pos)
                    if i >= 0: pos = i + len(k); continue
                    if k in hay: ooo += 1; print('   OUT OF ORDER [%s] %s' % (sid, sent[:110]))
                    else: miss += 1; print('   MISSING [%s] %s' % (sid, sent[:110]))
        bad += miss + ooo
        print('%-34s section %-26s sentences %4d  missing %d  out-of-order %d  skipped %d' % (os.path.basename(f), sections[si], n, miss, ooo, skipped))
    for k, v in SKIP.items(): print('   deliberately skipped: "%s" -> %s' % (k, v))

    print('== scripts: answer/feedback strings from the inline scripts present ==')
    hay = norm(md_plain(allmd, False)); n = miss = 0
    strs = []
    # data constants of the checkpoints (S04_CUES, S10_FB, S13_EXPLAIN, msgs, ...)
    for m in re.finditer(r"const (S\d+_(?:CUES|EXPLAIN|FB|RATIONALE)|msgs) = \{(.*?)\n\s*\};", js, flags=re.S):
        strs += [x for x in re.findall(r"'((?:[^'\\]|\\.)*)'", m.group(2))]
    # fb(id, cls, label, message) calls
    for m in re.finditer(r"fb\('fb\w+',\s*'\w*',\s*'((?:[^'\\]|\\.)*)',\s*(?:'((?:[^'\\]|\\.)*)'|`([^`]*)`|msgs\[choice\]\+'((?:[^'\\]|\\.)*)')\)", js):
        if m.group(1) in SKIP_SCRIPT_LABELS: continue
        strs.append(m.group(2) or m.group(3) or m.group(4))
    for s in strs:
        s = re.sub(r'\$\{[^}]*\}', ' . ', s.replace("\\'", "'")); s = re.sub(r'<[^>]+>', ' . ', s)
        for sent in sentences(s):
            k = norm(sent)
            if len(k.split()) < 4: continue
            n += 1
            if k not in hay: miss += 1; print('   MISSING script string: %s' % sent[:110])
    bad += miss
    print('script sentences %d  missing %d  (labels skipped: %s = feedback of the Skip button)' % (n, miss, ', '.join(SKIP_SCRIPT_LABELS)))

    print('== reverse: lesson-file prose sentences (6+ words) exist in the HTML ==')
    attrs = ' . '.join(htmllib.unescape(x) for x in re.findall(r'(?:placeholder|data-tip)="([^"]*)"', raw))
    src = re.sub(r'<[^>]+>', ' ', body); src = htmllib.unescape(src)
    jsn = re.sub(r'</?(?:p|strong)>', ' ', js.replace("\\'", "'"))
    H = norm(src) + ' | ' + norm(attrs) + ' | ' + norm(jsn)
    n = inv = 0
    for f in files + [os.path.join(FOLDER, 'README.md')]:
        md = md_plain(open(f, encoding='utf-8').read(), True)
        for line in md.split('\n'):
            line = line.strip()
            if not line or line.startswith('> Source:') or line.startswith('Source:') or re.match(r'^\|[-| ]+\|$', line): continue
            # README: skip the lesson index and the H1 (course title as shown on the course page, not in the module file)
            if os.path.basename(f) == 'README.md' and (re.match(r'^\d+\. \[', line) or line.startswith('# ')): continue
            cells = [c for c in line.strip('|').split(' | ')] if line.startswith('|') else [line]
            for cell in cells:
                for part in re.split(r'<br/>', cell):
                    part = re.sub(r'^[>\s]*(?:[-*]\s|\d+\.\s)?\s*', '', part)
                    # a leading bold run-in label is its own unit
                    m = re.match(r'\*\*(.+?)\*\*[:.]?\s*(.*)$', part)
                    units = [m.group(1), m.group(2)] if m else [part]
                    for u in units:
                        u = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', u)
                        for sent in sentences(u):
                            k = norm(sent)
                            if len(k.split()) < 6: continue
                            n += 1
                            if k not in H: inv += 1; print('   NOT IN HTML [%s] %s' % (os.path.basename(f), sent[:120]))
    bad += inv
    print('prose sentences %d  invented %d' % (n, inv))
    print('RESULT:', 'OK' if not bad else 'FAIL (%d)' % bad)
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
