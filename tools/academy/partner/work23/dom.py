import re
from html.parser import HTMLParser
VOID={'br','img','input','hr','meta','link','option_'}
class N:
    def __init__(s,tag,attrs,parent=None):
        s.tag=tag; s.a=dict(attrs); s.ch=[]; s.parent=parent
    @property
    def cls(s): return (s.a.get('class') or '').split()
    def has(s,c): return c in s.cls
    def text(s):
        out=[]
        for c in s.ch:
            if isinstance(c,str): out.append(c)
            elif c.tag=='br': out.append('\n')
            elif c.tag in('script','style'): pass
            else: out.append(c.text())
        return ''.join(out)
    def find(s,pred):
        r=[]
        for c in s.ch:
            if isinstance(c,N):
                if pred(c): r.append(c)
                r+=c.find(pred)
        return r
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.root=N('root',[]); s.cur=s.root
    def handle_starttag(s,tag,attrs):
        n=N(tag,attrs,s.cur); s.cur.ch.append(n)
        if tag not in ('br','img','input','hr','meta','link'): s.cur=n
    def handle_endtag(s,tag):
        c=s.cur
        while c is not s.root and c.tag!=tag: c=c.parent
        if c is not s.root: s.cur=c.parent
    def handle_data(s,d): s.cur.ch.append(d)
def parse(html):
    p=P(); p.feed(html); return p.root
def main_of(path):
    h=open(path,encoding='utf-8').read()
    r=parse(h)
    return h,r
