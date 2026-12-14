# minimal DOM on stdlib html.parser (used by gen_/check_ scripts for claude-platform-solution-design)
from html.parser import HTMLParser
VOID={'br','img','input','meta','link','hr','line','rect','circle','path','polygon','polyline','ellipse','use','stop','source','wbr','col','area','base','embed','param','track'}
class N:
    def __init__(s,name,attrs=None,parent=None):
        s.name=name; s.attrs=dict(attrs or {}); s.kids=[]; s.parent=parent
    def cls(s): return (s.attrs.get('class') or '').split()
    def has(s,c): return c in s.cls()
    def get(s,k,d=None): return s.attrs.get(k,d)
    def els(s): return [k for k in s.kids if isinstance(k,N)]
    def walk(s):
        for k in s.kids:
            if isinstance(k,N):
                yield k
                yield from k.walk()
    def find_all(s,name=None,c=None):
        return [e for e in s.walk() if (name is None or e.name==name) and (c is None or e.has(c))]
    def find(s,name=None,c=None):
        for e in s.walk():
            if (name is None or e.name==name) and (c is None or e.has(c)): return e
    def text(s):
        out=[]
        for k in s.kids:
            out.append(k.text() if isinstance(k,N) else k)
        return ''.join(out)
    def sig(s):
        return s.name+('.'+'.'.join(s.cls()) if s.cls() else '')+('#'+s.attrs['id'] if s.attrs.get('id') else '')
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.root=N('root'); s.cur=s.root
    def handle_starttag(s,tag,attrs):
        if tag in ('p','li','tr','td','th','option') :
            # implicit closes
            pass
        n=N(tag,attrs,s.cur); s.cur.kids.append(n)
        if tag not in VOID: s.cur=n
    def handle_startendtag(s,tag,attrs):
        n=N(tag,attrs,s.cur); s.cur.kids.append(n)
    def handle_endtag(s,tag):
        c=s.cur
        while c is not s.root and c.name!=tag: c=c.parent
        if c is not s.root: s.cur=c.parent
    def handle_data(s,d): s.cur.kids.append(d)
def parse(html):
    p=P(); p.feed(html); p.close(); return p.root
