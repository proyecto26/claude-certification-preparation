import sys,re
sys.path.insert(0,'work23')
from dom import *
INL={'strong','em','span','code','a','b','i','br','sup','sub','u','label'}
def ws(t): return re.sub(r'\s+',' ',t)
def inl(n,tips=None,br='<br/>'):
    out=[]
    for c in n.ch:
        if isinstance(c,str): out.append(ws(c)); continue
        t=c.tag
        if t in('script','style','button','textarea','input','select'): continue
        if t=='br': out.append(br); continue
        x=inl(c,tips,br)
        if not x.strip(): 
            out.append(x); continue
        lead=x[:len(x)-len(x.lstrip())]; trail=x[len(x.rstrip()):]; core=x.strip()
        if t in('strong','b'): core=f'**{core}**'
        elif t in('em','i'): core=f'*{core}*'
        elif t=='code': core=f'`{core}`'
        elif t=='a':
            h=c.a.get('href','')
            core=f'[{core}]({h})' if h.startswith('http') else core
        elif t=='span' and c.has('term') and tips is not None and c.a.get('data-tip'):
            tips.append((core,c.a['data-tip']))
        out.append(lead+core+trail)
    return ''.join(out)
def isblock(c): return isinstance(c,N) and c.tag not in INL
def para(n,H):
    tips=[]; x=inl(n,tips).strip()
    r=[x] if x else []
    for term,tip in tips: r.append(f'> *(hover definition)* **{term}**: {tip}')
    return r
def quote(blocks):
    out=[]
    for b in blocks:
        b=re.sub(r'<br/>[ ]*\n?','<br/>\n',b).strip()
        out.append('\n'.join(('> '+l) if l else '>' for l in b.split('\n')))
    return ['\n>\n'.join(out)] if out else []
def table(n,H):
    rows=[]
    for tr in n.find(lambda x:x.tag=='tr'):
        cells=[c for c in tr.ch if isinstance(c,N) and c.tag in('td','th')]
        row=[]
        for c in cells:
            tips=[]
            if any(isblock(k) for k in c.ch):
                parts=[]
                for b in blocks(c,H): parts.append(b.replace('\n','<br/>'))
                x='<br/>'.join(parts)
            else: x=inl(c,tips).strip()
            for term,tip in tips: H['tabletips'].append((term,tip))
            row.append(x.replace('|','\\|'))
        rows.append(row)
    if not rows: return []
    w=max(len(r) for r in rows)
    rows=[r+['']*(w-len(r)) for r in rows]
    out=['| '+' | '.join(rows[0])+' |','|'+'---|'*w]+['| '+' | '.join(r)+' |' for r in rows[1:]]
    res=['\n'.join(out)]
    for term,tip in H['tabletips']: res.append(f'> *(hover definition)* **{term}**: {tip}')
    H['tabletips']=[]
    return res
def lst(n,H,depth=0):
    lines=[]; i=0
    for li in n.ch:
        if not(isinstance(li,N) and li.tag=='li'): continue
        i+=1
        num=[c for c in li.ch if isinstance(c,N) and c.has('lo-num')]
        if num: li.ch=[c for c in li.ch if c not in num]
        mark=f'{i}. ' if (n.tag=='ol' or num) else '- '
        sub=[c for c in li.ch if isinstance(c,N) and c.tag in('ul','ol')]
        blk=[c for c in li.ch if isblock(c) and c not in sub]
        tips=[]
        if blk:
            bs=[]
            for c in li.ch:
                if c in sub: continue
                if isinstance(c,str):
                    if c.strip(): bs.append(ws(c).strip())
                elif isblock(c): bs+=render(c,H)
                else:
                    x=inl(N('x',[]).__class__('x',[]) if False else type('W',(),{'ch':[c]})(),tips).strip()
                    if x: bs.append(x)
            text=('\n\n').join(bs)
        else:
            tmp=N('x',[]); tmp.ch=[c for c in li.ch if c not in sub]
            text=inl(tmp,tips).strip()
        ind=' '*len(mark)
        tl=text.split('\n')
        lines.append('  '*depth*2+mark+tl[0])
        for l in tl[1:]: lines.append(('  '*depth*2+ind+l) if l else '')
        for term,tip in tips: H['listtips'].append((term,tip))
        for s in sub: lines+=lst(s,H,depth+1)[0].split('\n')
    return ['\n'.join(lines)]
def blocks(n,H):
    out=[]; buf=[]
    def flush():
        if buf:
            tmp=N('x',[]); tmp.ch=list(buf); out.extend(para(tmp,H)); buf.clear()
    for c in n.ch:
        if isblock(c):
            flush(); out.extend(render(c,H))
        else: buf.append(c)
    flush()
    return out
def render(n,H):
    t=n.tag; cl=n.cls
    if t in('script','style','button','svg'): 
        if t=='button' and not (set(cl)&{'submit-btn','skip-btn','nav-btn','toc-btn','tab-btn'}):
            return [f'[[BUTTON {n.a} {ws(n.text())}]]']
        return []
    hook=H['hooks'].get(n.a.get('id')) 
    if hook is not None: return hook(n,H) if callable(hook) else list(hook)
    for c in cl:
        if c in H['chooks']: return H['chooks'][c](n,H)
    if t=='h1' or (t=='h2'): return ['## '+inl(n).strip()]
    if t=='h3': return ['### '+inl(n).strip()]
    if t=='h4': return ['#### '+inl(n).strip()]
    if t=='p':
        if 'sub-h' in cl:
            x=inl(n).strip(); return ['**'+x+'**'] if x else []
        return para(n,H)
    if t in('ul','ol'):
        r=lst(n,H)
        for term,tip in H['listtips']: r.append(f'> *(hover definition)* **{term}**: {tip}')
        H['listtips']=[]
        return r
    if t=='table': return table(n,H)
    if t=='div':
        if 'screen-meta' in cl:
            parts=[ws(c.text()).strip() for c in n.ch if isinstance(c,N)]
            return ['*'+' · '.join(p for p in parts if p)+'*']
        if 'callout' in cl or 'panel' in cl or 'scenario' in cl:
            bs=[]
            lab=[c for c in n.ch if isinstance(c,N) and (c.has('callout-label') or c.has('scenario-label'))]
            for c in lab: bs.append('**'+inl(c).strip()+'**')
            rest=N('x',[]); rest.ch=[c for c in n.ch if c not in lab]
            bs+=blocks(rest,H)
            return quote(bs)
        if 'tabs' in cl:
            labels={b.a.get('data-tab'):inl(b).strip() for b in n.find(lambda x:x.has('tab-btn'))}
            r=[]
            for p in n.find(lambda x:x.has('tab-panel')):
                r.append('*(Tab)* **'+labels.get(p.a.get('data-tab'),'?')+'**'); r+=blocks(p,H)
            return r
        if 'feedback' in cl: return [f'[[FEEDBACK {n.a.get("id")}]]']
        if 'btn-row' in cl: return []
        if cl and not (set(cl)&H['known']): H['unknown'].add('div.'+' '.join(cl))
        return blocks(n,H)
    if t=='details':
        s=[c for c in n.ch if isinstance(c,N) and c.tag=='summary']
        rest=N('x',[]); rest.ch=[c for c in n.ch if c not in s]
        return ['**'+inl(s[0]).strip()+'**']+blocks(rest,H) if s else blocks(rest,H)
    if t in('section','main','article','footer','thead','tbody'): return blocks(n,H)
    if t in('textarea','input','select','label','option'): return [f'[[{t.upper()} {n.a} {ws(n.text())}]]']
    H['unknown'].add(t+'.'+' '.join(cl))
    return blocks(n,H)
def newH():
    return {'hooks':{},'chooks':{},'known':set(),'unknown':set(),'tabletips':[],'listtips':[]}
def screens(path):
    h,r=main_of(path)
    m=r.find(lambda n:n.tag=='main')[0]
    return h,r,[s for s in m.find(lambda n:n.tag=='section' and n.has('screen'))]
if __name__=='__main__':
    for s in sys.argv[1:]:
        h,r,sc=screens(s+'.html')
        H=newH(); out=[]
        for x in sc:
            out.append(f'<!-- SCREEN {x.a["id"]} -->'); out+=blocks(x,H)
        open(f'work23/{s}.draft.md','w').write('\n\n'.join(out)+'\n')
        print(s,H['unknown'])
