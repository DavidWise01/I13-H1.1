import json, sys, subprocess, re, numpy as np
sys.path.insert(0,'/home/claude/infer'); from gen import fourier_program
out={}
for tag,fn in (('trained','eng.json'),('untrained','eng_untrained.json')):
    M=json.load(open(fn)); P,H=M['P'],M['H']; NF=P//2+1
    for key in ('A','B','W'):
        X=np.array(M[key]); open('/tmp/claude-0/spec.i13','w').write(fourier_program(X,P,H,range(NF)))
        r=subprocess.run(['/home/claude/i13-h1.1/target/release/i13','run','/tmp/claude-0/spec.i13'],capture_output=True,text=True)
        pw=[float(x) for _,x in sorted(((int(k),x) for k,x in re.findall(r'^pow_(\d+) = (\S+)$',r.stdout,re.M)))]
        ref=(np.abs(np.fft.fft(X,axis=0))**2).sum(1)[:NF]; rel=float(np.max(np.abs(np.array(pw)-ref))/ref.max())
        F=np.abs(np.fft.fft(X,axis=0))**2; Fp=F[1:NF]+F[P-1:P-NF:-1]; pur=Fp.max(0)/Fp.sum(0)
        out[f'{tag}_{key}']=dict(steps=int(re.search(r'(\d+) step',r.stdout).group(1)),numpy_rel=rel,power=pw,median_purity=float(np.median(pur)),freq=(Fp.argmax(0)+1).tolist(),purity=pur.round(4).tolist())
        print(tag,key,'I-13 vs numpy',f'{rel:.1e}','median per-neuron purity',round(float(np.median(pur)),3))
    F={k:np.fft.fft(np.array(M[k]),axis=0) for k in 'ABW'}; idx=np.arange(H); f=np.array(out[f'{tag}_A']['freq'])
    same=int(((f==np.array(out[f'{tag}_B']['freq']))&(f==np.array(out[f'{tag}_W']['freq']))).sum())
    pA,pB,pW=(np.angle(F[k][f,idx]) for k in 'ABW'); res=np.angle(np.exp(1j*(pW-pA-pB)))
    out[tag]=dict(same_freq=same,phase_median=float(np.median(np.abs(res))),sumAB=np.angle(np.exp(1j*(pA+pB))).round(4).tolist(),pW=pW.round(4).tolist(),freq_counts=np.bincount(f,minlength=NF)[1:].tolist())
    print(tag,'same freq in A,B,W',same,'of',H,' phase law median',round(out[tag]['phase_median'],3),' neurons per freq',out[tag]['freq_counts'])
json.dump(out,open('inside_attn.json','w'))
# ablations on the trained engine
M=json.load(open('eng.json')); P,H=M['P'],M['H']; NF=P//2+1
F={k:np.fft.fft(np.array(M[k]),axis=0) for k in 'ABW'}; f=np.array(out['trained_A']['freq'])
for name,keep in (('only',True),('minus',False)):
    N=dict(M)
    for k in 'ABW':
        G=F[k].copy(); mask=np.zeros((P,H),bool)
        for n in range(H): mask[[0,f[n],P-f[n]],n]=True
        G[~mask if keep else mask]=0
        if not keep: G[0]=F[k][0]
        N[k]=np.real(np.fft.ifft(G,axis=0)).tolist()
    json.dump(N,open(f'eng_{name}.json','w'))
