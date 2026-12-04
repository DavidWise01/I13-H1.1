"""Isolate the Cassini modes n = +-q_{k-1} (mod q): switch them off, or flip them to the other side of resonance."""
import os, sys, json
src=open('nf.py').read().split('out={}')[0]
exec(src)
prev={55:34,89:55,144:89,233:144,377:233}[q]
S=[n for n in range(-L,L+1) if n%q in (prev%q,(-prev)%q)]
base=dict(den)
def run_variant(kind):
    global den
    den=dict(base)
    for n in S:
        if kind=='off': den[n]=None
        if kind=='flip': den[n]=((-I*n*beta).exp()-1)
    return run(arb(1),arb(1))
def solve_(f): return {n:(acb(0) if (n%q==0 or den[n] is None) else f[n]/den[n]) for n in f}
globals()['solve']=solve_
RS={}
for kind in ('on','off','flip'):
    r=run_variant(kind); RS[kind]=dict(c=float(r['c'].mid()),X=float(r['x'].imag.mid()),reX=float(r['x'].real.mid()))
print(f"q={q} prev={prev} side={'above' if p/q>0.6180339887 else 'below'}: c_NF/q on {RS['on']['c']/q:.4f}  off {RS['off']['c']/q:.4f}  flip {RS['flip']['c']/q:.4f}   | X/q on {RS['on']['X']/q:.4f} off {RS['off']['X']/q:.4f} flip {RS['flip']['X']/q:.4f}  | ReX flip {RS['flip']['reX']:.2e}",flush=True)
json.dump(dict(q=q,res=RS),open(f'cassini_{q}.json','w'))
