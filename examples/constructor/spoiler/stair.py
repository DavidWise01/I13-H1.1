import numpy as np, json, sweep3 as S, scan
res={}
grid=np.linspace(0.70,1.00,1201)
for b in [0.6,0.3,0.15,0.075,0.0375,0.01875,0.0]:
    S.B[0]=b; p=np.zeros_like(grid); s=np.zeros_like(grid)
    for _ in range(800): p,s=scan.period_map(p,s,grid,np.full_like(grid,S.IAC))
    p0=p.copy()
    for _ in range(1200): p,s=scan.period_map(p,s,grid,np.full_like(grid,S.IAC))
    rho=(p-p0)/(2*np.pi)/1200
    half=np.abs(rho-0.5)<2e-4
    # contiguous runs
    runs=[];i=0
    while i<len(grid):
        if half[i]:
            j=i
            while j+1<len(grid) and half[j+1]: j+=1
            runs.append((float(grid[i]),float(grid[j]),j-i+1)); i=j+1
        else: i+=1
    res[b]=dict(runs=runs,width_grid=float(half.sum()*(grid[1]-grid[0])),rho=rho.round(6).tolist())
    print('b',b,'half-step runs',[(round(a,5),round(c,5),n) for a,c,n in runs],' width ~',half.sum()*(grid[1]-grid[0]),flush=True)
json.dump(dict(grid=grid.tolist(),iac=S.IAC,res={str(k):v for k,v in res.items()}),open('stair.json','w'))
