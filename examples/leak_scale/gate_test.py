"""leak_scale A: known-bad and known-good tests of launch.py's post-run check. Each case runs in a child process so that
a refusal (sys.exit) is observed, not fatal. The test program is one I-13 line."""
import subprocess,sys,os,json
def case(code):
    r=subprocess.run([sys.executable,'-c','import sys; sys.path.insert(0,"../machina"); from launch import Ledger\n'+code],capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip().splitlines()[-1]
for f in ('kb.json','good.json','tiny_kb.out','tiny_good.out','tiny_rep.out'):
    if os.path.exists(f): os.remove(f)
T='I x <- 1\n'
res={}
res['A1']=case("L=Ledger('kb.json',0.6e6,0.2e6); print(L.replay('upwind',761905,300000), L.d.get('red'))")
res['A2']=case(f"L=Ledger('kb.json',0.6e6,0.2e6); L.launch('tiny_kb',{T!r},1000)")
res['A2_out_written']=os.path.exists('tiny_kb.out')
res['A3']=case(f"L=Ledger('good.json',0.6e6,0.2e6); print(L.replay('ok',290000,300000)); L.launch('tiny_good',{T!r},1000); print('ran')")
res['A3_out_written']=os.path.exists('tiny_good.out')
res['A4']=case(f"L=Ledger('kb.json',0.6e6,0.2e6); L.stop=2e6; L.reprice('ns_review v0+5 over-run acknowledged; stop raised to 2M for the replay test'); L.launch('tiny_rep',{T!r},1000); print('ran after reprice')")
res['A4_record']=json.load(open('kb.json')).get('repriced')
for k,v in res.items(): print(k,v)
