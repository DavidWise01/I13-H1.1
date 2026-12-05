"""One-layer attention model, trained in numpy with hand-written backprop.
 Task: a sequence of L tokens from Z_P; answer (first + last) mod P, read at the last position. The middle tokens are distractors.
 x_i = E[t_i] + Pos[i];  q = Wq x_L;  k_i = Wk x_i;  v_i = Wv x_i;  a = softmax(q.k_i * s);  r = x_L + Wo (sum a_i v_i)
 h = relu(W1 r + b1);  logits = U h + bu"""
import numpy as np, json, sys, os
P,L,D,H=int(os.environ.get('P',23)),int(os.environ.get('L',6)),32,128
TASK0=os.environ.get('TASK','first_last'); V=2*P+1 if TASK0=='flag' else P
STEPS=int(sys.argv[1]); SEED=int(sys.argv[2]); OUT=sys.argv[3]; TASK=os.environ.get('TASK','first_last')
rng=np.random.default_rng(SEED); S=1/np.sqrt(D)
def init():
    g=lambda *s,sc=1.0: rng.normal(0,sc,s)
    return dict(E=g(V,D,sc=1.0),Pos=g(L,D,sc=1.0),Wq=g(D,D,sc=S),Wk=g(D,D,sc=S),Wv=g(D,D,sc=S),Wo=g(D,D,sc=S),W1=g(H,D,sc=S),b1=np.zeros(H),U=g(P,H,sc=1/np.sqrt(H)),bu=np.zeros(P))
def target(T):
    if TASK0=='flag':
        F=(T[:,:-1]>=P)&(T[:,:-1]<2*P); return ((T[:,:-1]%P)*F).sum(1)%P
    return (T[:,0]+T[:,-1])%P
def sample(rng,B):
    if TASK0!='flag': return rng.integers(0,P,(B,L))
    T=rng.integers(0,P,(B,L)); T[:,-1]=2*P
    for b in range(B):
        i,j=rng.choice(L-1,2,replace=False); T[b,i]+=P; T[b,j]+=P
    return T
def forward(p,T):
    X=p['E'][T]+p['Pos'][None]                      # B,L,D
    xL=X[:,-1]; q=xL@p['Wq'].T; K=X@p['Wk'].T; V=X@p['Wv'].T
    s=np.einsum('bd,bld->bl',q,K)*S; s=s-s.max(1,keepdims=True); a=np.exp(s); a/=a.sum(1,keepdims=True)
    o=np.einsum('bl,bld->bd',a,V); r=xL+o@p['Wo'].T; z=r@p['W1'].T+p['b1']; h=np.maximum(z,0); lo=h@p['U'].T+p['bu']
    return dict(X=X,xL=xL,q=q,K=K,V=V,a=a,o=o,r=r,z=z,h=h,lo=lo)
def loss_grad(p,T,y):
    c=forward(p,T); B=len(T); lo=c['lo']-c['lo'].max(1,keepdims=True); pr=np.exp(lo); pr/=pr.sum(1,keepdims=True)
    loss=-np.log(pr[np.arange(B),y]).mean(); g=pr; g[np.arange(B),y]-=1; g/=B
    G={}; G['U']=g.T@c['h']; G['bu']=g.sum(0); gh=g@p['U']; gz=gh*(c['z']>0); G['W1']=gz.T@c['r']; G['b1']=gz.sum(0)
    gr=gz@p['W1']; G['Wo']=gr.T@c['o']; go=gr@p['Wo']
    ga=np.einsum('bd,bld->bl',go,c['V']); gV=np.einsum('bl,bd->bld',c['a'],go)
    gs=c['a']*(ga-(ga*c['a']).sum(1,keepdims=True)); gs*=S
    gq=np.einsum('bl,bld->bd',gs,c['K']); gK=np.einsum('bl,bd->bld',gs,c['q'])
    G['Wq']=gq.T@c['xL']; G['Wk']=np.einsum('bld,ble->de',gK,c['X']); G['Wv']=np.einsum('bld,ble->de',gV,c['X'])
    gX=gK@p['Wk']+gV@p['Wv']; gX[:,-1]+=gq@p['Wq']+gr
    G['E']=np.zeros_like(p['E']); np.add.at(G['E'],T,gX); G['Pos']=gX.sum(0)
    return loss,G
if __name__=='__main__':
    p=init()
    if os.environ.get('GRADCHECK'):
        T=sample(rng,8); y=target(T); _,G=loss_grad(p,T,y); worst=0
        for k in p:
            for _ in range(3):
                idx=tuple(rng.integers(0,n) for n in p[k].shape); old=p[k][idx]; e=1e-6
                p[k][idx]=old+e; l1,_=loss_grad(p,T,y); p[k][idx]=old-e; l2,_=loss_grad(p,T,y); p[k][idx]=old
                num=(l1-l2)/(2*e); worst=max(worst,abs(num-G[k][idx])/(abs(num)+abs(G[k][idx])+1e-12))
        print('gradcheck worst relative error',worst); sys.exit()
    m={k:np.zeros_like(v) for k,v in p.items()}; v2={k:np.zeros_like(v) for k,v in p.items()}; lr=1e-3; WD=float(os.environ.get('WD','0.1'))
    for t in range(1,STEPS+1):
        T=sample(rng,512); y=target(T)
        if TASK=='random': y=rng.integers(0,P,len(T))
        loss,G=loss_grad(p,T,y)
        for k in p:
            m[k]=0.9*m[k]+0.1*G[k]; v2[k]=0.98*v2[k]+0.02*G[k]**2
            p[k]-=lr*(m[k]/(1-0.9**t)/(np.sqrt(v2[k]/(1-0.98**t))+1e-8)+WD*p[k])
        if t%(max(1,STEPS//10))==0:
            Tt=sample(np.random.default_rng(999),4000); acc=(forward(p,Tt)['lo'].argmax(1)==target(Tt)).mean()
            print(t,'loss',round(float(loss),4),'fresh acc',round(float(acc),4),flush=True)
    json.dump(dict(P=P,L=L,D=D,H=H,S=S,V=V,TASK=TASK0,**{k:v.tolist() for k,v in p.items()}),open(OUT,'w'))
