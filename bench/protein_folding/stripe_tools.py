# STRIPE TOOLS v0 (2026-12-08). Made after the v0+139 slip: a count "along the chain" must say what it counts.
#   beads_inside(P, region, a, b)   -> beads a..b that sit IN the region (the honest crossing length)
#   beads_around(P, seq, a, b, m)   -> the chain letters a-m .. b+m, a stated margin, never mixed with the above
# Also: stripes(P, H) and crossings(P, H) for 32 x 4 x 4 ring folds (first axis is the ring).
def slices(P, H, n=32):
    lay=[0]*n; hl=[0]*n
    for i,p in enumerate(P): lay[p[0]]+=1; hl[p[0]]+=H[i]
    return lay, hl
def stripes(P, H, n=32, minballs=8):
    """Maximal runs of occupied, sticky-free slices that seed on a slice of >= minballs and sit between two occupied faces."""
    lay,hl=slices(P,H,n); out=[]; done=set()
    for x0 in range(n):
        if x0 in done or not(lay[x0]>=minballs and hl[x0]==0): continue
        lo=hi=x0
        while lay[(lo-1)%n]>0 and hl[(lo-1)%n]==0 and (lo-1)%n!=x0: lo-=1
        while lay[(hi+1)%n]>0 and hl[(hi+1)%n]==0 and (hi+1)%n!=x0: hi+=1
        st=frozenset(x%n for x in range(lo,hi+1)); done|=st
        if lay[(lo-1)%n]>0 and lay[(hi+1)%n]>0: out.append((st,(lo-1)%n,(hi+1)%n))
    return out
def crossings(P, H, n=32):
    """Chain stretches that enter a stripe from one face and leave by the other: (stripe, first bead, last bead)."""
    out=[]
    for st,below,above in stripes(P,H,n):
        inS=[p[0] in st for p in P]; i=0
        while i<len(P):
            if inS[i]:
                j=i
                while j<len(P) and inS[j]: j+=1
                if 0<i and j<len(P) and {P[i-1][0],P[j][0]}=={below,above}: out.append((st,i,j-1))
                i=j
            else: i+=1
    return out
def beads_inside(P, region, a, b):
    return sum(1 for i in range(a,b+1) if P[i][0] in region)
def beads_around(seq, a, b, m):
    return seq[max(0,a-m):b+m+1]
if __name__=='__main__':
    import json,glob,sys,seqhelp,re
    S=seqhelp.chain(1201,300); H=[c=='H' for c in S]
    # v0.1 (same day): the whole ring archive, as in v0+140 (the first sample held no 1-slice, 1-bead crossing, so the known-bad could not fire)
    import hashlib; pat=re.compile(r'32x4x4|long600|race900_ring|from257|from263|w35|w36|w37'); files=[]; seen=set()
    for f in sorted(glob.glob('archive/ring/**/*.json',recursive=True)):
        if not pat.search(f) or 'snap' in f or 'start' in f: continue
        try: P=[tuple(p) for p in json.load(open(f))['coords'][:300]]
        except Exception: continue
        if len(P)<300 or any(not(0<=p[0]<32 and 0<=p[1]<4 and 0<=p[2]<4) for p in P) or len(set(P))<300: continue
        h=hashlib.sha1(str(P).encode()).hexdigest()
        if h not in seen: seen.add(h); files.append(f)
    print('folds scanned:',len(files))
    one_inside=0; one_inside_but_PP_around=0
    for f in files:
        P=[tuple(p) for p in json.load(open(f))['coords'][:300]]
        for st,a,b in crossings(P,H):
            k=beads_inside(P,st,a,b); ctx=beads_around(S,a,b,3)
            if len(st)==1 and k==1:
                one_inside+=1
                if 'PP' in ctx: one_inside_but_PP_around+=1
    print('1-slice-stripe crossings with ONE bead inside:',one_inside,'| of those, "PP" appears in the 3-bead margin around:',one_inside_but_PP_around)
    print('KNOWN-BAD (the v0+139 reading, "PP around" taken as "2+ inside"):', 'DISAGREES with the inside count, as it must' if one_inside_but_PP_around>0 else 'no disagreement found in this sample')
