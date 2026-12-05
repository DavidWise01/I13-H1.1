import sys,json,math,os
sys.path.insert(0,'/home/claude/ns'); import ns
FILL='''
def fw(I CS, I SN, I O, I k) { if k >= NN { -> O } I i <- (k - k % N) / N  I j <- k % N  O[k] <- EXPR -> fw(CS, SN, O, k + 1) }
'''
def init(expr): return None
def go(N,nu,dt,nsteps,per,expr,jac,tag):
    ns_lib=ns.lib
    def lib2(N_,nu_,dt_,jac_): return ns_lib(N_,nu_,dt_,jac_)+FILL.replace('EXPR',expr)
    ns.lib=lib2
    try: return ns.simulate(N,nu,dt,nsteps,per,'fw(CS, SN, Z1, 0)',jac,tag)
    finally: ns.lib=ns_lib
if __name__=='__main__':
    job=os.environ['JOB']; out={}
    TG='2 * SN[i] * SN[j]'
    NL='2 * SN[i] * SN[j] + 1.5 * SN[(2 * i) % N] * SN[(3 * j) % N]'
    if job=='tg16': out['h'],out['vm']=go(16,0.1,0.05,20,2,TG,'arakawa','tg16')
    if job=='tg8': out['h'],out['vm']=go(8,0.1,0.05,20,10,TG,'arakawa','tg8')
    if job=='inv_ar': out['h'],out['vm']=go(16,0.0,0.05,40,2,NL,'arakawa','inv_ar')
    if job=='inv_j1': out['h'],out['vm']=go(16,0.0,0.05,40,2,NL,'jpp','inv_j1')
    if job=='visc_nl': out['h'],out['vm']=go(16,0.05,0.05,40,2,NL,'arakawa','visc_nl')
    json.dump(out,open(f'{job}.json','w'))
