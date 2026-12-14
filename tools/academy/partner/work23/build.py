import sys,re,json,os,html as H_
sys.path.insert(0,'work23')
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import check_arch as CA, arch_calc
import conv
from conv import *
from dom import N
REPO='./Claude_Academy'
# ---- patches to generic converter ----
_inl=conv.inl
def inl2(n,tips=None,br='<br/>'):
    # escape literal asterisks in text nodes
    def esc(node):
        for i,c in enumerate(node.ch):
            if isinstance(c,str):
                if '*' in c and not getattr(node,'_esc',False): node.ch[i]=c.replace('*','\\*')
            else: esc(c)
        node._esc=True
    esc(n)
    return _inl(n,tips,br)
conv.inl=inl2; inl=inl2
def brfix(x): return re.sub(r'<br/>[ ]*\n?','<br/>\n',x).strip()
def note(t): return f'*({t})*'
def mm(s): return s.replace('"','#quot;')
def strip_html(s):
    s=re.sub(r'</p>\s*<p>','\n\n',s); s=re.sub(r'<strong>(.*?)</strong>',r'**\1**',s); s=re.sub(r'</?p>','',s)
    return s.strip()

def build(slug,folder,title,files,cfg):
    h,r,sc=screens(slug+'.html')
    J=json.load(open(f'work23/{slug}.js.json')); C=J['consts']
    meta=json.load(open(slug+'.meta.json')); URL=meta['page']
    FB={}
    for f in J['fb']:
        if 'args' in f: FB.setdefault(f['args'][0],[]).append(f['args'])
    def fbget(i,label):
        for a in FB[i]:
            if a[2]==label: return strip_html(a[3])
        raise KeyError((i,label))
    Hh=newH()
    Hh['known']|={'honor-block','glossary-list','decision-opts','decision-block','locked','diagram-flow','dtable-wrap','finish-banner','calc-controls','bucket-cols','bucket-cols-2'}
    def fblist(i,conds):
        out=[note('Feedback')]; lines=[]
        for label,cond in conds:
            msg=fbget(i,label)
            parts=msg.split('\n\n')
            lines.append(f'- **{label}** {note(cond)}: {parts[0]}')
            for p in parts[1:]: lines.append('  '+p)
        return out+['\n'.join(lines)]
    # --- class hooks ---
    def meta_h(n,Hx):
        kids=[c for c in n.ch if isinstance(c,N)]
        parts=[ws(c.text()).strip() for c in kids] if kids else [ws(n.text()).strip()]
        return ['*'+' · '.join(p for p in parts if p)+'*']
    def recap(n,Hx):
        num=n.find(lambda x:x.has('recap-num'))[0]; lab=n.find(lambda x:x.has('recap-label'))[0]
        rest=N('x',[]); 
        def strip(node):
            node.ch=[c for c in node.ch if c is not num and c is not lab]
            for c in node.ch:
                if isinstance(c,N): strip(c)
        strip(n)
        return [f'**{inl(num).strip()} · {inl(lab).strip()}**']+blocks(n,Hx)
    def honor(n,Hx):
        out=[]
        for c in n.ch:
            if not isinstance(c,N): continue
            if c.has('honor-q'): out.append('**'+inl(c).strip()+'**')
            elif c.tag=='textarea':
                ph=c.a.get('placeholder','').strip()
                lines=[l.strip() for l in ph.split('\n') if l.strip()]
                if len(lines)==1: out.append(note('answer box hint')+' '+lines[0])
                else: out+=[note('answer box hint, %d lines'%len(lines)),'<br/>\n'.join(lines)]
            else: out+=render(c,Hx)
        return out
    def pool(n,Hx):
        lines=[]
        for c in n.find(lambda x:x.has('bucket-chip')):
            t=inl(c).strip(); i=c.a.get('data-id')
            if re.match(r'\d+\. ',t): lines.append(t)
            elif t.startswith(i+'. '): lines.append(f'- **{i}.** '+t[len(i)+2:])
            else: lines.append(f'- **{i}.** '+t)
        return [note('Items to place'),'\n'.join(lines)]
    def bucketcols(n,Hx):
        return [note('Buckets'),'\n'.join('- '+inl(b).strip() for b in n.find(lambda x:x.has('bucket-h')))]
    def dnum(n,Hx): return ['**'+inl(n).strip()+'**']
    def opts(n,Hx):
        i=n.a.get('id'); f=cfg['opts'].get(i)
        lines=[]
        for o in [c for c in n.ch if isinstance(c,N) and c.has('decision-opt')]:
            letter=re.search(r"'([A-D])'\)",o.a['onclick']).group(1)
            lines.append('- '+inl(o).strip())
            if f:
                x=f(letter,C,fbget)
                if x: lines.append('  - '+x)
        return ['\n'.join(lines)]
    def diagram(n,Hx):
        i=n.a['id']; explain,probs,lab=cfg['diagram'][i](C)
        flow=n.find(lambda x:x.has('diagram-flow'))[0]
        rows=[]; arrows=[]  # rows: list of list of ids ; arrows[k]=True if arrow between row k and k+1
        items={}
        def walk(node,side=False):
            for c in node.ch:
                if not isinstance(c,N): continue
                if c.has('diagram-row'):
                    ids=[]
                    for s in c.find(lambda x:x.has('signal-item')):
                        ids.append(s.a['data-id']); items[s.a['data-id']]=s
                    rows.append(('row',ids))
                elif c.has('diagram-arrow-row') or c.has('diagram-arrow'): rows.append(('arrow',None))
                elif c.has('diagram-side'):
                    for s in c.find(lambda x:x.has('signal-item')):
                        items[s.a['data-id']]=s; rows.append(('side',[s.a['data-id']]))
        walk(flow)
        def label(s):
            d=[c for c in s.ch if isinstance(c,N) and not c.has('box')][0]
            sl=[c for c in d.ch if isinstance(c,N) and c.has('sig-label')]
            verdict=inl(sl[0]).strip() if sl else ''
            tmp=N('x',[]); tmp.ch=[c for c in d.ch if c not in sl]
            return verdict,inl(tmp).strip()
        m=['flowchart TD']; order=[]
        for kind,ids in rows:
            if ids:
                for x in ids:
                    order.append(x); m.append(f'    n{x}["{mm(label(items[x])[1])}"]')
        prev=None; pend=False
        for kind,ids in rows:
            if kind=='arrow': pend=True
            elif kind=='row':
                if prev and pend:
                    for a in prev:
                        for b in ids: m.append(f'    n{a} --> n{b}')
                prev=ids; pend=False
        out=['<!-- diagram from the module -->','```mermaid\n'+'\n'.join(m)+'\n```',note(lab)]
        lines=[]
        for x in order:
            v,t=label(items[x])
            lines.append(f'- {t}\n  - **{v}** {note("verdict")}: {explain[x]}')
        return out+['\n'.join(lines)]
    def fbstatic(n,Hx):
        b=blocks(n,Hx)
        return ([note('Self-assessment guidance shown with the model answer')]+b) if b else []
    Hh['chooks'].update({'screen-meta':meta_h,'recap-item':recap,'honor-block':honor,'bucket-pool':pool,'bucket-cols':bucketcols,'decision-num':dnum,'decision-opts':opts,'arch-diagram':diagram,'feedback':fbstatic})
    for k,v in cfg.get('chooks',{}).items(): Hh['chooks'][k]=v
    # feedback hooks
    for i in FB:
        f=cfg['fb'].get(i)
        if f: Hh['hooks'][i]=(lambda n,Hx,f=f,i=i: f(C,fbget,fblist))
    for i,f in cfg.get('hooks',{}).items(): Hh['hooks'][i]=(lambda n,Hx,f=f: f(n,Hx,C,fbget,fblist))
    # the message shown when the learner presses "Skip for now" (written by the script into the same feedback box)
    def with_skip(i,inner):
        def h(n,Hx):
            o=inner(n,Hx) if inner else fbstatic(n,Hx)
            sk=[a for a in FB.get(i,[]) if a[2]=='Skipped']
            if sk: o=o+[note('Feedback on "Skip for now"'),'> **Skipped** '+strip_html(sk[0][3])]
            return o
        return h
    for n_ in r.find(lambda x:x.has('feedback') and x.a.get('id')):
        i=n_.a['id']; Hh['hooks'][i]=with_skip(i,Hh['hooks'].get(i))
    # --- render ---
    _render=conv.render
    def render2(n,Hx):
        if cfg.get('drop') and cfg['drop'](n): return []      # next-module teaser (STYLE rule 8)
        if n.tag=='h2' and not n.has('screen-title'): return ['### '+inl(n).strip()]
        if n.tag in('h1','h2','h3','h4') and not inl(n).replace('<br/>','').strip(): return []
        if n.tag=='p' and 'sub-h' not in n.cls: return [brfix(b) for b in _render(n,Hx)]
        return _render(n,Hx)
    conv.render=render2
    global render; render=render2
    byid={x.a['id']:x for x in sc}
    SECT=C['SECTIONS']; SCR=C['SCREENS']
    out=os.path.join(REPO,folder); os.makedirs(out,exist_ok=True)
    assert title==CA.Source.get(slug).module_title,(title,CA.Source.get(slug).module_title)
    for f_ in os.listdir(out):
        if f_.endswith('.md'): os.remove(os.path.join(out,f_))
    index=[]
    for num,(si,fslug) in enumerate(files,1):
        sec=SECT[si]; body=[f'# {sec["label"]}',f'> Source: {URL}']
        for s in SCR:
            if (len(SECT)-1 if (s['id']=='CERT' and SECT[-1]['label']=='Module Complete') else s['section'])!=si: continue
            x=byid[s['id']]
            if s['id'] in cfg.get('screenhooks',{}): body+=cfg['screenhooks'][s['id']](x,Hh)
            else: body+=blocks(x,Hh)
        fn=f'{num:02d}-{fslug}.md'
        txt='\n\n'.join(b for b in body if b.strip())+'\n'
        txt=re.sub(r'\n{3,}','\n\n',txt)
        assert '[[' not in txt, (fn,re.findall(r'\[\[.{0,80}',txt))
        open(os.path.join(out,fn),'w').write(txt); index.append((sec['label'],fn))
    rd=[f'# {title}','']+[r(slug) if callable(r) else r for r in cfg['readme']]+['',f'> Source: {URL}','','*(Partner Academy, Claude Certified Architect – Professional prep)*','','## Sections','']
    rd+=[f'{i}. [{l}]({f})' for i,(l,f) in enumerate(index,1)]
    open(os.path.join(out,'README.md'),'w').write('\n'.join(rd)+'\n')
    conv.render=_render
    print(folder,[f for _,f in index],'unknown:',Hh['unknown'])

def cert(x,Hh):
    out=[]
    kids=[c for c in x.ch if isinstance(c,N)]
    out+=render(kids[0],Hh)
    for c in kids[1:]:
        if c.tag in('h1','p'): out+=render(c,Hh)
    rows=[n for n in x.find(lambda n:(n.a.get('id') or '').startswith('cert-row-'))]
    lines=[]
    for r_ in rows:
        b=r_.find(lambda n:(n.a.get('id') or '').startswith('cert-badge-'))[0]
        ps=r_.find(lambda n:n.tag=='p')
        lines.append(f'- **{inl(b).strip()} · {inl(ps[0]).strip()}:** {inl(ps[1]).strip()}')
    return out+['\n'.join(lines)]

# ================= M2 =================
def m2_calc(n,Hx,C,fbget,fblist):
    # n = div.panel of S07 (scenario + calculator): the scenario, then the complete calculator write-up
    out=[]
    sub=[c for c in n.ch if isinstance(c,N) and c.tag=='p']
    out.append('**'+inl(sub[0]).strip()+'**'); out.append(inl(sub[1]).strip())
    return quote(out)+arch_calc.writeup(CA.Source.get('enterprise-integration-production'))
M2Z={'z1':'Small effect · Low confidence','z2':'Small effect · High confidence','z3':'Large effect · High confidence','z4':'Large effect · Moderate confidence','z5':'Small effect · Moderate confidence'}
M2=dict(
 readme=['Claude Certified Architect Foundations · Module 2','','20 screens · 5 sections · 6 checkpoints','',
  'The tools that separate a prototype from a production system, evals, cost models, feasibility frameworks, integration architecture, and structured experimentation.','',
  'This module gives you the specific tools that separate a prototype from a production system: a quality gate before you build, a cost and reliability model before you deploy, a feasibility framework before you commit, an integration architecture that survives security review, and an experimentation method that tells you whether changes actually work.'],
 opts={
  's07Opts':lambda L,C,fb: C['S07_RATIONALE']['s07Rat'+L],
  's10Opts1':lambda L,C,fb: f"**{C['S10_FB']['1'][L]['verdict']}** {C['S10_FB']['1'][L]['msg']}",
  's10Opts2':lambda L,C,fb: f"**{C['S10_FB']['2'][L]['verdict']}** {C['S10_FB']['2'][L]['msg']}",
  's10Opts3':lambda L,C,fb: f"**{C['S10_FB']['3'][L]['verdict']}** {C['S10_FB']['3'][L]['msg']}",
 },
 diagram={'s13Items':lambda C:(C['S13_EXPLAIN'],C['S13_PROBLEMS'],'Answer key: each component, its verdict, and the explanation')},
 fb={
  'fbS04':lambda C,fbget,fblist:[note('Answer key, with the cue shown under each correctly placed item after passing'),
        '\n'.join(f"- **{i}** {note('correct bucket: '+('Code-based eval' if C['S04_CORRECT'][i]=='code' else 'Model-based eval'))}: {C['S04_CUES'][i]}" for i in sorted(C['S04_CORRECT']))]
        +fblist('fbS04',[('Correct','7 or 8 of 8 placed correctly'),('Partial','5 or 6 placed correctly'),('Incorrect','fewer than 5 placed correctly')]),
  'fbS07':lambda C,fbget,fblist:fblist('fbS07',[('Correct','B submitted'),('Partially correct','A submitted while the calculator shows both targets met'),('Incorrect','any other wrong submission')]),
  'fbS13':lambda C,fbget,fblist:fblist('fbS13',[('All correct.','exactly the five problems selected'),('Partially correct','3 or more problems found, or 2 found plus a sound component flagged'),('Not yet','otherwise')]),
  'fbS16':lambda C,fbget,fblist:[note('Answer key'),'\n'.join(f"- **{i}** {note('correct zone: '+M2Z[C['S16_ZONES'][i]])}: {C['S16_EXPLAIN'][i]}" for i in 'ABCDE')]
        +[b.replace('\n  {{EXPLS}}','').replace('{{EXPLS}}','') for b in fblist('fbS16',[('All placed correctly.','all 5 right'),('Partially correct.','3 or 4 right'),('Some items need adjustment.','fewer than 3 right')])],
 },
 hooks={},
 screenhooks={'CERT':lambda x,Hh:[]},     # completion screen + curriculum cards: not included (STYLE)
 drop=lambda n: n.tag=='p' and ws(n.text()).strip().startswith('Module 3 covers '),
)
def m2_s07(x,Hh):
    out=[]
    for c in x.ch:
        if isinstance(c,N) and c.has('panel'): out+=m2_calc(c,Hh,M2['_C'],None,None)
        elif isinstance(c,N): out+=render(c,Hh)
    return out
def m2_s16(x,Hh):
    out=[]; kids=[c for c in x.ch if isinstance(c,N)]
    for c in kids:
        if c.tag=='div' and not c.cls and 'grid' in c.a.get('style',''): continue   # horizontal axis labels, written under the diagram
        if c.tag=='div' and not c.cls and 'display:flex' in c.a.get('style',''):
            # CSS plane: rows of drop zones with a row label each; no connectors -> subgraphs, invisible links only
            vert=ws([k for k in c.ch if isinstance(k,N)][0].text()).strip()
            grid=[k for k in c.ch if isinstance(k,N)][1]
            hdr=[ws(k.text()).strip() for k in kids[kids.index(c)-1].ch if isinstance(k,N)]
            m=['flowchart TB']; rids=[]
            for ri,row in enumerate([k for k in grid.ch if isinstance(k,N)],1):
                cells=[ws(k.text()).strip() for k in row.ch if isinstance(k,N)]
                m.append(f'    subgraph r{ri}["{mm(cells[0])}"]'); m.append('        direction LR')
                ids=[f'r{ri}c{j}' for j in range(1,len(cells))]
                for i_,t in zip(ids,cells[1:]): m.append(f'        {i_}["{mm(t)}"]')
                m.append('        '+' ~~~ '.join(ids)); m.append('    end'); rids.append(f'r{ri}')
            m.append('    '+' ~~~ '.join(rids))
            out+=[note('The plane: zones to drop the scenarios into, one row per confidence level; the axis labels as written on the page are below the diagram'),
                  '<!-- diagram from the module -->','```mermaid\n'+'\n'.join(m)+'\n```','\n'.join('- '+h for h in hdr if h),'- '+vert]
        else: out+=render(c,Hh)
    return out
M2['screenhooks'].update({'S07':m2_s07,'S16':m2_s16})
M2['_C']=json.load(open('work23/enterprise-integration-production.js.json'))['consts']

# ================= M3 =================
def m3_grid(n,Hx):
    cells=[c for c in n.ch if isinstance(c,N)]
    rows=[cells[i:i+3] for i in range(0,len(cells),3)]
    t=[]
    for k,r_ in enumerate(rows):
        t.append('| '+' | '.join(ws(c.text()).strip() for c in r_)+' |')
        if k==0: t.append('|---|---|---|')
    return [note('The grid: empty zones to drop the controls into'),'\n'.join(t)]
ZONE={'input_model':'Input Screening × Model-based','input_det':'Input Screening × Deterministic','output_model':'Output Screening × Model-based','action_det':'Action Authorization × Deterministic'}
def m3_s15(x,Hh):
    out=[]
    for c in x.ch:
        if not isinstance(c,N): continue
        out+=render(c,Hh)
    return out
M3B={'claude':"Claude's trained behavior",'app':'Application layer (you own it)'}
M3=dict(
 readme=['Claude Certified Architect Foundations · Module 3','','21 screens · 5 sections · 7 checkpoints · 114 minutes','',
  'You built a working system in M1 and M2. This module answers the major security question: what controls stop your system from refusing a valid request, producing an unfair outcome, or taking an action no one approved?','',
  lambda slug: [b for b,_ in CA.Source.get(slug).blocks(CA.Source.get(slug).screen['S01']) if b.startswith('This module addresses the major security question')][0]],
 opts={
  's15Opts':lambda L,C,fb: ('**Correct.** '+fb('fbS15','Correct.')) if L=='B' else ('**Not quite.** '+fb('fbS15','Not quite.').replace('{{MSG}}',C['msgs'][L])),
  's18Opts':lambda L,C,fb: {'A':'**Correct.** '+fb('fbS18','Correct.'),'B':'**Right control, weak rationale.** '+fb('fbS18','Right control, weak rationale.'),'C':'**Not quite.** '+fb('fbS18','Not quite.')}[L],
 },
 diagram={'s12Items':lambda C:(C['S12_EXPLAIN'],C['S12_GAPS'],'Answer key: each component, its verdict, and what the click reveals')},
 chooks={'ctrl-grid':m3_grid},
 fb={
  'fbS04':lambda C,fbget,fblist:[note('Answer key'),'\n'.join(f"- **{i}** {note('correct bucket: '+M3B[C['S04_CORRECT'][i]])}: {C['S04_EXPLAIN'][i]}" for i in 'ABCDE')]
        +[b.replace('\n  {{EXPLS}}','') for b in fblist('fbS04',[('All correct.','all five placed correctly'),('Partially correct.','A and C right, exactly one of B, D, E filed under trained behavior'),('Some items need adjustment.','any other wrong combination')])],
  'fbS09':lambda C,fbget,fblist:[note('Answer key'),'\n'.join(f"- **{i}** {note('correct zone: '+ZONE[C['S09_CORRECT'][i]])}: {C['S09_EXPLAIN'][i]}" for i in 'ABCD')]
        +[b.replace('\n  {{EXPLS}}','') for b in fblist('fbS09',[('All placed correctly.','all four right'),('Partially correct.','every wrong control at the right point on the path but with the wrong check type'),('Some controls are in the wrong zone.','any control at the wrong point on the path')])],
  'fbS12':lambda C,fbget,fblist:fblist('fbS12',[('All gaps identified.','exactly the four gaps selected'),('Partially correct.','the first three gaps selected, the dashboard missed, nothing else flagged'),('Not yet.','otherwise')]),
 },
 hooks={},
 screenhooks={'CERT':lambda x,Hh:['*(Module complete screen: not included.)*']},
 drop=lambda n: (n.tag=='h3' and ws(n.text()).strip()=='What comes next') or (n.tag=='p' and ws(n.text()).strip().startswith('The next module shifts ')),
)
if __name__=='__main__':
    build('enterprise-integration-production','architect-professional-02-enterprise-integration-production','Enterprise Integration & Production',
      [(0,'module-introduction'),(1,'evals'),(2,'poc-to-prod'),(3,'sizing'),(4,'integration'),(5,'ab-and-obs'),(6,'exercise-eval-framework'),(7,'wrap-up')],M2)
    build('responsible-ai-safety-risk-for-architects','architect-professional-03-responsible-ai-safety-risk-for-architects','Responsible AI, Safety, and Risk for Architects',
      [(0,'module-introduction'),(1,'alignment'),(2,'guardrails'),(3,'fairness'),(4,'review-routing'),(5,'compliance'),(6,'wrap-up'),(7,'module-complete')],M3)
