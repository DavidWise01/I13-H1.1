"""_w5_register_seals: add every sealed World V page that is not yet in world5/i13.json to the register,
built only from its own .dlw seal (name, slug, blurb, seal), after checking sha256(name|slug|blurb) == seal.
A seal that does not reproduce is reported and left out. Idempotent: registered slugs are skipped.
Usage: python3 _w5_register_seals.py [world5/i13.json] [world5/seals]"""
import sys,json,hashlib,glob,os
reg=sys.argv[1] if len(sys.argv)>1 else 'world5/i13.json'; sd=sys.argv[2] if len(sys.argv)>2 else 'world5/seals'
d=json.load(open(reg,encoding='utf-8')); have={s['slug'] for s in d['spheres']}
ROOM={'key':'sealed','name':'THE SEALED','accent':'#94a3b8','blurb':'World V pages that carry their own .dlw seal but were never entered in the register; each entry here is built only from its seal (name, slug, blurb), checked as sha256(name|slug|blurb) before it is added. No LIT/AMBER/DEMO verdict is implied. Room name is a placeholder.'}
if not any(r['key']=='sealed' for r in d['rooms']): d['rooms'].append(ROOM)
added=bad=0; badlist=[]
for f in sorted(glob.glob(os.path.join(sd,'*.dlw'))):
    s=json.load(open(f,encoding='utf-8')); slug=s['slug']
    if slug in have: continue
    if hashlib.sha256(f"{s['name']}|{slug}|{s['blurb']}".encode()).hexdigest()!=s['seal']: bad+=1; badlist.append(slug); continue
    d['spheres'].append({'slug':slug,'title':s['name'],'room':'sealed','kicker':'registered from its seal','accent':'#94a3b8','stamp':'UNSTAMPED',
      'source':'world5/seals/'+os.path.basename(f),'url':f'https://davidwise01.github.io/ud0/world5/{slug}.html','seal':s['seal'],'blurb':s['blurb']}); have.add(slug); added+=1
d['counts']['spheres']=len(d['spheres']); d['counts']['rooms']=len(d['rooms'])
open(reg,'w',encoding='utf-8').write(json.dumps(d,indent=2,ensure_ascii=False))
print(f'added {added}, not reproducing {bad} {badlist}, register now {len(d["spheres"])} spheres in {len(d["rooms"])} rooms')
