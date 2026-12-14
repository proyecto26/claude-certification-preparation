import sys,re
sys.path.insert(0,'work23')
from dom import *
def dump(n,d=0,out=None):
    for c in n.ch:
        if isinstance(c,str):
            t=re.sub(r'\s+',' ',c).strip()
            if t: out.append('  '*d+t)
        elif c.tag in('script','style'): pass
        else:
            at=' '.join(f'{k}={v[:300]!r}' for k,v in c.a.items() if k in('class','id','onclick','data-id','data-tab','data-tip','style','type','value','min','max','placeholder','oninput','onchange','href','open','colspan','rowspan') and not (k=='style' and 'display' not in v))
            inline=c.tag in('strong','em','span','code','a','b','i') and not c.a.get('class')
            out.append('  '*d+f'<{c.tag} {at}>')
            dump(c,d+1,out)
for s in sys.argv[1:]:
    h,r=main_of(s+'.html')
    m=r.find(lambda n:n.tag=='main')[0]
    out=[]; dump(m,0,out)
    open(f'work23/{s}.dump','w').write('\n'.join(out))
    print(s,len('\n'.join(out)))
