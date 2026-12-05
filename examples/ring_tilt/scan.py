import json,second,itertools
ns=json.load(open('/home/claude/i13-inference/examples/ring_wide/ns.json')); X=ns['X']; zc=ns['h'][-1][4]
U4,_,_,vm=second.build_U(X); R={}
for deg in (35,40,45,50,55):
    for xo in (-0.1,-0.15,-0.2):
        q,v=second.read(U4,zc,deg,xo,n=24); vm+=v; R[f'{deg}_{xo}']=q
        for idx,name in ((0,'p'),(1,'flux')):
            val={k:q[k][idx] for k in 'abcd'}; gaps=sorted((abs(val[x]-val[y]),x+y) for x,y in itertools.combinations('abcd',2))
            print(deg,xo,name,{k:round(w,3) for k,w in val.items()},'closest',gaps[0][1],'map' if gaps[0][1]=='ad' else '',flush=True)
R['vm']=vm; json.dump(R,open('scan.json','w'),indent=1)
