r"""seal_batch (fine_run v0+1, 2026-12-10): checksums for many evidence files without passing the VM's 8M-step cap per program.
checksums(paths, limit=200000) groups files so each seal_check.py program carries at most `limit` bytes (a larger single file goes alone),
runs one I-13 program per group and returns {path: checksum string}. Raises with the runner's message if any group fails.
Python only groups and moves text; every checksum runs in I-13 (seal_check.py). Run from machina/."""
import os,re,subprocess
def checksums(paths,limit=200000,tag='_sb'):
    groups=[];cur=[];size=0
    for p in paths:
        b=os.path.getsize(p)
        if cur and size+b>limit: groups.append(cur);cur=[];size=0
        cur.append(p);size+=b
    if cur: groups.append(cur)
    out={}
    for gi,grp in enumerate(groups):
        md=f'{tag}{gi}.md'
        open(md,'w').write('<!-- SEAL -->\n'+''.join(f'T{i} | {p} | ck | 0 | batch\n' for i,p in enumerate(grp))+'<!-- /SEAL -->\n')
        subprocess.run(['python3','seal_check.py',md],capture_output=True)
        res=open(md.replace('.md','_check.out')).read()
        ck=dict(re.findall(r'^CK_(T\d+) = (\d+)$',res,re.M))
        for f in (md,md.replace('.md','_check.i13'),md.replace('.md','_check.out')):
            if os.path.exists(f): os.remove(f)
        if len(ck)!=len(grp): raise RuntimeError(f'seal group {gi} ({len(grp)} files, {sum(os.path.getsize(p) for p in grp)} bytes) failed: '+res.strip().splitlines()[0])
        for i,p in enumerate(grp): out[p]=ck[f'T{i}']
    return out,len(groups)
