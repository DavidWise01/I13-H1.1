"""Audit of anton_neurons.json: the best floor numpy found (random-order greedy x300 + 2-for-1 swap search, /tmp np_floor)
 confirmed in I-13; overlap of the two governed winners; dominant frequency of each kept neuron."""
import json,numpy as np,sys,collections
sys.argv=['x'];exec(open('anton_neurons.py').read().split("out={}")[0])
R=json.load(open('anton_neurons.json')); F=json.load(open('/tmp/claude-0/np_floor.json'))
fl=F['best']; c43=correct(fl,pairs); print('numpy floor set',len(fl),'neurons, I-13 on all 529:',c43)
m,k=set(R['MARGIN']['kept']),set(R['CONTRIB']['kept']); print('MARGIN∩CONTRIB',len(m&k),'MARGIN∩floor',len(m&set(fl)))
FA=np.abs(np.fft.fft(A,axis=0))[1:12]; dom=FA.argmax(0)+1
for name,S in (('all 128',range(H)),('MARGIN 51',sorted(m)),('floor 43',fl),('pruned by MARGIN',[x for x in range(H) if x not in m])):
    print(name,dict(sorted(collections.Counter(int(dom[x]) for x in S).items())))
json.dump(dict(floor=fl,floor_I13_all=c43,rand_sizes=F['rand'],dom=[int(x) for x in dom],vm=VM[0]),open('neuron_audit.json','w'))
print('VM',VM[0])
