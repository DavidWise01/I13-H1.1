import json, sys, subprocess, re, numpy as np
sys.path.insert(0,'.'); from gen import fourier_program
from multiprocessing import Pool
def run(args):
    name,mat,P,H=args; v={}; heads=[]
    for lo in (0,10,20):
        fn=f'runs/spec_{name}_{lo}.i13'; open(fn,'w').write(fourier_program(mat,P,H,range(lo,lo+10)))
        r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run',fn],capture_output=True,text=True)
        v.update({int(k):float(x) for k,x in re.findall(r'^pow_(\d+) = (\S+)$',r.stdout,re.M)}); heads.append(r.stdout.splitlines()[0])
    return name,' | '.join(heads),[v[f] for f in range(30)]
out={}
for tag,fn in (('trained','m_c.json'),('random','m_rand.json')):
    M=json.load(open(fn)); P,H=M['P'],M['H']
    jobs=[(f'{tag}_A',M['A'],P,H),(f'{tag}_B',M['B'],P,H),(f'{tag}_W',M['W'],P,H)]
    with Pool(2) as pool: R=pool.map(run,jobs)
    for name,head,pw in R:
        mat=np.array(M[name.split('_')[1]]); ref=(np.abs(np.fft.fft(mat,axis=0))**2).sum(1)[:30]
        rel=np.max(np.abs(np.array(pw)-ref)/ref.max())
        frac=np.array(pw[1:])/sum(pw[1:])
        top=np.argsort(-frac)[:6]+1
        out[name]=dict(head=head,power=pw,numpy_maxrel=rel,top=[[int(f),float(frac[f-1])] for f in top],top5_share=float(np.sort(frac)[-5:].sum()))
        print(name,sum(int(x) for x in re.findall(r'(\d+) step',head)),'steps',' vs numpy',f'{rel:.1e}',' top freqs',[(int(f),round(float(frac[f-1]),3)) for f in top],' top-5 share',round(out[name]['top5_share'],3))
json.dump(out,open('spectrum.json','w'),indent=1)
