# Compare where 270-A folds and 269 folds get their hugs (means per block, per block pair, and sticky room). From regions.py output.
import json,statistics as st
A=[json.loads(l) for l in open('archive/ring/w58/regions_270.jsonl')]; B=[json.loads(l) for l in open('archive/ring/w58/regions_269.jsonl')]
fam=json.load(open('archive/ring/families.json'))
print('folds: 270-A',len(A),' 269 (all families)',len(B))
print('block (beads)      270-A mean   269 mean   diff')
for b in range(10):
    a=st.mean(x['per_block'][b] for x in A); c=st.mean(x['per_block'][b] for x in B)
    print(f'{b} ({b*30:3}-{b*30+29:3})      {a:7.2f}    {c:7.2f}   {a-c:+6.2f}')
pairs=[]
for i in range(10):
    for j in range(i,10):
        a=st.mean(x['matrix'][i][j] for x in A); c=st.mean(x['matrix'][i][j] for x in B); pairs.append((a-c,i,j,a,c))
pairs.sort()
print('block pairs where 270-A has MORE hugs than the 269s:'); [print(f'  {i}-{j}: {a:.2f} vs {c:.2f} ({d:+.2f})') for d,i,j,a,c in pairs[::-1][:5]]
print('block pairs where 270-A has FEWER:'); [print(f'  {i}-{j}: {a:.2f} vs {c:.2f} ({d:+.2f})') for d,i,j,a,c in pairs[:5]]
print('sticky beads with room: 270-A %.2f, 269 %.2f; room units 270-A %.2f, 269 %.2f'%(st.mean(x['sticky_with_room'] for x in A),st.mean(x['sticky_with_room'] for x in B),st.mean(x['room_units'] for x in A),st.mean(x['room_units'] for x in B)))
# per 269 family, block 2 and the top pair
for f in sorted(set(fam[x['fold']] for x in B)):
    xs=[x for x in B if fam[x['fold']]==f]; print(f, len(xs), 'per_block', [round(st.mean(x['per_block'][b] for x in xs),1) for b in range(10)])
print('270-A', len(A), 'per_block', [round(st.mean(x['per_block'][b] for x in A),1) for b in range(10)])
