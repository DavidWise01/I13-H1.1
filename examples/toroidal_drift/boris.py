r"""A single proton in a toroidal field, Boris pusher, in I-13. Dimensionless units: q/m = 1, B0 = 1 at R0 = 1, so the
 gyrofrequency at R0 is 1.  Field: B = B0 R0 / R in the toroidal direction, B = (-y, x, 0) / R^2  (curl-free, 1/R).
 Boris: t = B dt/2, s = 2t/(1 + |t|^2); v' = v + v x t; v+ = v + v' x s; x += v+ dt   (E = 0: |v| is conserved exactly
 up to rounding).  The vertical drift is the slope of a least-squares line through z(t), sampled every 20 steps, summed in
 I-13 and carried between programs.  Prediction (guiding-centre theory, q/m = 1, B R = 1 everywhere for this field):
   v_z = v_par^2 + v_perp^2 / 2.
 Known-bad: a straight uniform field B = (0, 1, 0) must give zero drift across it.
 Every program is mirrored bit for bit in Python (same operation order)."""
import subprocess,re,sys,json,math,os
sys.path.insert(0,'/home/claude/infer'); from gen import lit
I13='/home/claude/i13-h1.1/target/release/i13'
def field(kind): return {'torus':'I R2 <- X * X + Y * Y\n  I BX <- 0 - Y / R2  I BY <- X / R2  I BZ <- 0','straight':'I BX <- 0  I BY <- 1  I BZ <- 0'}[kind]
def prog(kind,dt):
    return f'''
I DT <- {lit(dt)}
def step(I S, I n, I e) {{
  if n >= e {{ -> S }}
  I X <- S[0]  I Y <- S[1]
  {field(kind)}
  I TX <- BX * DT / 2  I TY <- BY * DT / 2  I TZ <- BZ * DT / 2
  I T2 <- TX * TX + TY * TY + TZ * TZ
  I SX <- 2 * TX / (1 + T2)  I SY <- 2 * TY / (1 + T2)  I SZ <- 2 * TZ / (1 + T2)
  I VX <- S[3]  I VY <- S[4]  I VZ <- S[5]
  I PX <- VX + (VY * TZ - VZ * TY)  I PY <- VY + (VZ * TX - VX * TZ)  I PZ <- VZ + (VX * TY - VY * TX)
  I NX <- VX + (PY * SZ - PZ * SY)  I NY <- VY + (PZ * SX - PX * SZ)  I NZ <- VZ + (PX * SY - PY * SX)
  I S2 <- [S[0] + NX * DT, S[1] + NY * DT, S[2] + NZ * DT, NX, NY, NZ, S[6], S[7], S[8], S[9], S[10]]
  if (n + 1) % 20 == 0 {{
    I tt <- (n + 1) * DT
    I q <- S2[{{ZI}}]
    S2 <- [S2[0], S2[1], S2[2], S2[3], S2[4], S2[5], S[6] + 1, S[7] + tt, S[8] + q, S[9] + tt * q, S[10] + tt * tt]
  }}
  -> step(S2, n + 1, e)
}}
def outer(I S, I n, I e) {{ if n >= e {{ -> S }} I m <- n + 500  if m > e {{ m <- e }} -> outer(step(S, n, m), m, e) }}
'''
def mirror_step(kind,dt,S,n,e,A,zi):
    S=list(S);A=list(A)
    for k in range(n,e):
        X,Y=S[0],S[1]
        if kind=='torus': R2=X*X+Y*Y; BX=0-Y/R2; BY=X/R2; BZ=0
        else: BX,BY,BZ=0,1,0
        TX=BX*dt/2;TY=BY*dt/2;TZ=BZ*dt/2;T2=TX*TX+TY*TY+TZ*TZ
        SX=2*TX/(1+T2);SY=2*TY/(1+T2);SZ=2*TZ/(1+T2)
        VX,VY,VZ=S[3],S[4],S[5]
        PX=VX+(VY*TZ-VZ*TY);PY=VY+(VZ*TX-VX*TZ);PZ=VZ+(VX*TY-VY*TX)
        NX=VX+(PY*SZ-PZ*SY);NY=VY+(PZ*SX-PX*SZ);NZ=VZ+(PX*SY-PY*SX)
        S=[S[0]+NX*dt,S[1]+NY*dt,S[2]+NZ*dt,NX,NY,NZ]
        if (k+1)%20==0:
            tt=(k+1)*dt;q=S[zi];A=[A[0]+1,A[1]+tt,A[2]+q,A[3]+tt*q,A[4]+tt*tt]
    return S,A
def run_case(kind,S0,dt,nsteps,chunk,zi=2,tag=''):
    S=list(S0);A=[0.0]*5;vm=0;ok=0;nprog=0
    for a in range(0,nsteps,chunk):
        b=min(a+chunk,nsteps)
        src=prog(kind,dt).replace('{ZI}',str(zi))+f'I R <- outer([{", ".join(lit(x) for x in S+A)}], {a}, {b})\n'+''.join(f'I s{i} <- R[{i}]\n' for i in range(6))+''.join(f'I a{i} <- R[{6+i}]\n' for i in range(5))
        fn=f'/tmp/claude-0/boris_{os.getpid()}.i13'; open(fn,'w').write(src); r=subprocess.run([I13,'run',fn],capture_output=True,text=True)
        if 'RUN OK' not in r.stdout: raise RuntimeError(r.stdout[-500:]+r.stderr[-500:])
        v=dict(re.findall(r'^(\w+) = (\S+)$',r.stdout,re.M)); vm+=int(re.search(r'(\d+) step',r.stdout).group(1))
        S2=[float(v[f's{i}']) for i in range(6)];A2=[float(v[f'a{i}']) for i in range(5)]
        Sm,Am=mirror_step(kind,dt,S,a,b,A,zi); ok+=(S2==Sm and A2==Am); nprog+=1; S,A=S2,A2
    n,st,sz,stz,stt=A; slope=(n*stz-st*sz)/(n*stt-st*st)
    v0=math.sqrt(S0[3]**2+S0[4]**2+S0[5]**2); v1=math.sqrt(S[3]**2+S[4]**2+S[5]**2)
    return dict(slope=slope,final=S,speed_change=v1/v0-1,mirror=f'{ok}/{nprog}',vm=vm)
