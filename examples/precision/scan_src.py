"""precision v0 part two. Residue analysis of I-13 sources, then I-13 decides.
Python parses each program that holds a literal >= 94906266 and, for every `a * b`, gives each factor a bound:
  - a residue (an expression ending in `% M`, a variable or array assigned one, a call to a function whose every return is
    bounded and at least one is a residue, or a parameter some call site fills with a residue): bound M;
  - a literal or a global constant: its value; a sum of bounded terms: the sum of bounds; a product of bounded terms: product;
  - anything else: unknown (0 below).
Sites with both bounds known go to ONE I-13 program, which flags a site when bound(a) * bound(b) >= 2^53. Sites with a
residue factor and an unknown factor (RU)
(a return that is a direct call to the function itself is skipped when deciding what the function returns: tail recursion
returns what its other branches return. A `- b` keeps the larger bound; `/ c` by a literal divides the bound.) and with two unknown factors (UU) are counted, not flagged and not cleared.
Usage: python3 scan_src.py   (from precision/); writes pa_src_sites.json and runs ledger stem pa_src."""
import re,glob,json,os,sys
sys.path.insert(0,'../machina'); from launch import Ledger
BIGM=94906266
TOK=re.compile(r'\s*(?:(\d+\.\d+|\d+)|([A-Za-z_]\w*)|(<-|->|<=|>=|==|!=|&&|\|\||[-+*/%<>()\[\]{},;=!]))')
def lex(s):
    s=re.sub(r'//[^\n]*','',s); out=[];i=0
    while i<len(s):
        m=TOK.match(s,i)
        if not m or m.end()==i:
            if s[i:].strip()=='' : break
            i+=1; continue
        i=m.end()
        if m.group(1): out.append(('n',m.group(1)))
        elif m.group(2): out.append(('id',m.group(2)))
        else: out.append(('op',m.group(3)))
    return out
PREC={'||':1,'&&':2,'==':3,'!=':3,'<':4,'>':4,'<=':4,'>=':4,'+':5,'-':5,'*':6,'/':6,'%':6}
class P:
    def __init__(s,t): s.t=t;s.i=0
    def pk(s,k=0): return s.t[s.i+k] if s.i+k<len(s.t) else ('eof','')
    def nx(s): x=s.pk(); s.i+=1; return x
    def prim(s):
        k,v=s.nx()
        if k=='n': return ('num',float(v))
        if k=='op' and v=='(':
            e=s.expr(0); s.nx(); return ('par',e)
        if k=='op' and v=='-': return ('neg',s.prim())
        if k=='op' and v=='[':
            items=[]
            while s.pk()!=('op',']') and s.pk()[0]!='eof':
                items.append(s.expr(0))
                if s.pk()==('op',','): s.nx()
            s.nx(); return ('arr',items)
        if k=='id':
            if s.pk()==('op','('):
                s.nx(); args=[]
                while s.pk()!=('op',')') and s.pk()[0]!='eof':
                    args.append(s.expr(0))
                    if s.pk()==('op',','): s.nx()
                s.nx(); return ('call',v,args)
            if s.pk()==('op','['):
                s.nx(); ix=s.expr(0); s.nx(); return ('idx',v,ix)
            return ('var',v)
        return ('bad',v)
    def expr(s,mp):
        l=s.prim()
        while True:
            k,v=s.pk()
            if k=='op' and v in PREC and PREC[v]>mp:
                s.nx(); r=s.expr(PREC[v]); l=('bin',v,l,r)
            else: return l
def parse_prog(toks):
    """-> functions {name:(params,[(kind,target,expr)])}, top [(kind,target,expr)]"""
    fns={};top=[];p=P(toks)
    def body(stmts,end_depth):
        depth=0
        while p.pk()[0]!='eof':
            k,v=p.pk()
            if (k,v)==('op','{'): p.nx(); depth+=1; continue
            if (k,v)==('op','}'):
                p.nx()
                if depth==0: return
                depth-=1; continue
            if (k,v)==('id','def'): return 'def'
            if (k,v)==('id','I') and p.pk(1)[0]=='id' and p.pk(2)==('op','<-'):
                p.nx(); name=p.nx()[1]; p.nx(); stmts.append(('set',name,p.expr(0))); continue
            if k=='id' and p.pk(1)==('op','<-'):
                p.nx(); p.nx(); stmts.append(('set',v,p.expr(0))); continue
            if k=='id' and p.pk(1)==('op','['):
                save=p.i; p.nx(); p.nx(); ix=p.expr(0)
                if p.pk()==('op',']') and p.pk(1)==('op','<-'):
                    p.nx(); p.nx(); stmts.append(('aset',v,p.expr(0))); continue
                p.i=save; p.nx(); continue
            if (k,v)==('op','->'): p.nx(); stmts.append(('ret',None,p.expr(0))); continue
            if (k,v) in (('id','if'),('id','while')): p.nx(); stmts.append(('cond',None,p.expr(0))); continue
            p.nx()
    while p.pk()[0]!='eof':
        if p.pk()==('id','def'):
            p.nx(); name=p.nx()[1]; p.nx(); params=[]
            while p.pk()!=('op',')') and p.pk()[0]!='eof':
                k,v=p.nx()
                if k=='id' and v not in ('I','F','S','B'): params.append(v)
            p.nx()
            while p.pk()!=('op','{') and p.pk()[0]!='eof': p.nx()
            p.nx(); st=[]; body(st,0); fns[name]=(params,st)
        else:
            r=body(top,0)
            if r!='def' and p.pk()[0]!='eof': p.nx()
    return fns,top
def walk(e):
    yield e
    for c in e[1:]:
        if isinstance(c,tuple): yield from walk(c)
        elif isinstance(c,list):
            for x in c:
                if isinstance(x,tuple): yield from walk(x)
def analyse(src):
    fns,top=parse_prog(lex(src))
    gconst={t:e[1] for k,t,e in top if k=='set' and e[0]=='num'}
    res={}            # (scope,name) -> bound, for residue vars/arrays/params
    rfn={}            # function -> bound of its return
    def bound(e,sc):
        k=e[0]
        if k=='num': return (e[1],False)
        if k=='par': return bound(e[1],sc)
        if k=='neg': return bound(e[1],sc)
        if k=='var':
            if (sc,e[1]) in res: return (res[(sc,e[1])],True)
            if (None,e[1]) in res: return (res[(None,e[1])],True)
            if e[1] in gconst and (sc,e[1]) not in lc[sc]: return (gconst[e[1]],False)
            if e[1] in lconst.get(sc,{}): return (lconst[sc][e[1]],False)
            return (None,False)
        if k=='idx':
            if (sc,e[1]) in res: return (res[(sc,e[1])],True)
            if (None,e[1]) in res: return (res[(None,e[1])],True)
            return (None,False)
        if k=='call':
            return (rfn[e[1]],True) if e[1] in rfn else (None,False)
        if k=='bin':
            op,a,b=e[1],bound(e[2],sc),bound(e[3],sc)
            if op=='%':
                if b[0] is not None and b[0]>=BIGM: return (b[0],True)
                if b[0] is not None: return (b[0],False)
                return (None,False)
            if op=='+' and a[0] is not None and b[0] is not None: return (a[0]+b[0],a[1] or b[1])
            if op=='-' and a[0] is not None and b[0] is not None: return (max(a[0],b[0]),a[1] or b[1])
            if op=='*' and a[0] is not None and b[0] is not None: return (a[0]*b[0],a[1] or b[1])
            if op=='/' and a[0] is not None and b[0] is not None and b[0]>=1 and e[3][0]=='num': return (a[0]/b[0],a[1])
            if op=='/' and a[0] is not None: return a
            return (None,False)
        return (None,False)
    lc={None:set()};lconst={}
    for f,(ps,st) in fns.items():
        lc[f]=set(ps)|{t for k,t,_ in st if k in('set','aset')}
        lconst[f]={}
    for _ in range(12):
        ch=False
        for sc,st in [(None,top)]+[(f,fns[f][1]) for f in fns]:
            for k,t,e in st:
                if k in('set','aset'):
                    b,r=bound(e,sc)
                    key=(sc,t) if (sc is None or t in lc[sc]) else (None,t)
                    if r and b is not None and res.get(key,0)<b: res[key]=b; ch=True
                    if not r and b is not None and k=='set' and sc is not None and key not in res: lconst[sc].setdefault(t,b)
            for e0 in [e for _,_,e in st]:
                for n in walk(e0):
                    if n[0]=='call' and n[1] in fns:
                        for pi,a in enumerate(n[2]):
                            if pi<len(fns[n[1]][0]):
                                b,r=bound(a,sc)
                                key=(n[1],fns[n[1]][0][pi])
                                if r and b is not None and res.get(key,0)<b: res[key]=b; ch=True
        for f,(ps,st) in fns.items():
            rets=[bound(e,f) for k,_,e in st if k=='ret' and not (e[0]=='call' and e[1]==f)]
            if rets and all(b is not None for b,_ in rets) and any(r for _,r in rets):
                m=max(b for b,_ in rets)
                if rfn.get(f,0)<m: rfn[f]=m; ch=True
        if not ch: break
    sites=[]
    for sc,st in [(None,top)]+[(f,fns[f][1]) for f in fns]:
        for _,_,e0 in st:
            for n in walk(e0):
                if n[0]=='bin' and n[1]=='*':
                    a,b=bound(n[2],sc),bound(n[3],sc)
                    if a[0] is None and b[0] is None: cls='UU'
                    elif a[0] is None or b[0] is None: cls='RU' if (a[1] or b[1]) else 'KU'
                    else: cls='KK'
                    sites.append((sc,cls,a[0] or 0,b[0] or 0,a[1],b[1]))
    return sites
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    fs=sorted(glob.glob('../**/*.i13',recursive=True))
    big=re.compile(r'(?<![\d.])(\d{9,}|9[5-9]\d{6}|949[1-9]\d{4}|9490[7-9]\d{3}|94906[3-9]\d\d|949062[7-9]\d|9490626[6-9])(?![\d.])')
    progs=[f for f in fs if big.search(open(f,errors='replace').read())]
    allsites=[];cnt={'KK':0,'RU':0,'KU':0,'UU':0};perr=0
    for f in progs:
        try: s=analyse(open(f,errors='replace').read())
        except RecursionError: perr+=1; continue
        for sc,cls,a,b,ra,rb in s:
            cnt[cls]+=1
            if cls=='KK' and (ra or rb): allsites.append((f,sc,a,b))
            if cls=='RU': allsites.append((f,sc,a or -1,b or -1))
    kk=[x for x in allsites if x[2]>0 and x[3]>0]; ru=[x for x in allsites if x[2]<0 or x[3]<0]
    json.dump({'programs':len(progs),'parse_errors':perr,'counts':cnt,'kk_residue_sites':kk,'ru_sites':ru},open('pa_src_sites.json','w'),indent=0)
    src='I CEIL <- 9007199254740992\n'+''.join(f'I K{i} <- 0\nif {int(a)} * {int(b)} >= CEIL {{ K{i} <- 1 }}\n' for i,(f,sc,a,b) in enumerate(kk))
    src+=f'I SITES <- {len(kk)}\nI FLAGGED <- '+(' + '.join(f'K{i}' for i in range(len(kk))) or '0')+f'\nI RU <- {len(ru)}\nI PROGRAMS <- {len(progs)}\n'
    LG=Ledger('pa_ledger.json',0.4e6,0.05e6); o,n=LG.launch('pa_src',src,max(2000,30*len(kk)))
    print('programs',o['PROGRAMS'],'parse errors',perr,'counts',cnt,'residue-bounded sites',o['SITES'],'flagged',o['FLAGGED'],'RU',o['RU'])
