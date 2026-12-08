r"""v0+24: psi from saved snapshots (solver's own I-13 Poisson), then face velocities and z-means computed in I-13."""
import sys,json,subprocess
sys.path.insert(0,'/home/claude/i13-inference/examples/ring_wide'); import wide
M,NZ,H=7,32,0.125; MN=M*NZ
S=wide.Sim(M,NZ,0.01,0.04,False); S.L=S.L.replace('I H <- 0.0625','I H <- 0.125')
which=[int(x) for x in sys.argv[1].split(',')]
out={}
for tag in 'PL':
    snaps=json.load(open(f'q_pair_{tag}.json'))['snaps']
    for n in which:
        v0=S.vm; out[f'{tag}{n}']=S.psi(snaps[n]); print(tag,n,'psi vm',S.vm-v0,flush=True)
json.dump(dict(which=which,psi=out,vm=S.vm),open('q_backflow_psi.json','w'))
