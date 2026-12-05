import sys,json; sys.path.insert(0,'/home/claude/boris'); import boris as B
cases=[('curvature (v_par 0.01, v_perp 0.001)','torus',[1,0,0, 0.001,0.01,0],0.01**2+0.5*0.001**2),
       ('grad-B only (v_par 0, v_perp 0.01)','torus',[1,0,0, 0.01,0,0],0.5*0.01**2),
       ('mixed (v_par 0.01, v_perp 0.01)','torus',[1,0,0, 0.01,0.01,0],0.01**2+0.5*0.01**2),
       ('mixed, half speed (0.005, 0.005)','torus',[1,0,0, 0.005,0.005,0],0.005**2+0.5*0.005**2),
       ('known-bad: straight field (0.01, 0.01)','straight',[1,0,0, 0.01,0.01,0],0.0)]
out=[]
for name,kind,S0,pred in cases:
    zi=2
    r=B.run_case(kind,S0,0.05,40000,20000,zi); r.update(name=name,pred=pred,rel=(r['slope']/pred-1) if pred else None); out.append(r)
    print(f"{name:42s} drift {r['slope']:+.6e}  predicted {pred:.6e}  rel {('%+.3e'%r['rel']) if pred else 'n/a'}  |v| change {r['speed_change']:+.1e}  mirror {r['mirror']}  VM {r['vm']:,}",flush=True)
json.dump(out,open('boris.json','w'),indent=1)
