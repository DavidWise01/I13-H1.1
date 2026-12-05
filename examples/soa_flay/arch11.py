"""Parse the stated full architecture of Anton, "string 11m":  {{ (1 [2 (3 [4] (5 [(6)] (7 [8 (9) [10 {11 } ] ] ) ) ) ] ) }}
 Report balance, the depth and the enclosing bracket of each numeral, and emit the nested I-13 decision expression that has
 the same shape: every bracket pair becomes one meet(), so an inner gate must hold for its enclosure to hold."""
import json,sys
S='{{ (1 [2 (3 [4] (5 [(6)] (7 [8 (9) [10 {11 } ] ] ) ) ) ] ) }}'
OPEN,CLOSE='([{',')]}'
def parse(s):
    stack=[];depth={};encl={};i=0;ok=True
    root=['root',[]];cur=root;nodes=[root]
    while i<len(s):
        ch=s[i]
        if ch in OPEN: n=[ch,[]]; cur[1].append(n); stack.append(cur); cur=n
        elif ch in CLOSE:
            if not stack or OPEN[CLOSE.index(ch)]!=cur[0]: ok=False; break
            cur=stack.pop()
        elif ch.isdigit():
            j=i
            while j<len(s) and s[j].isdigit(): j+=1
            k=int(s[i:j]); depth[k]=len(stack); encl[k]=cur[0]; cur[1].append(k); i=j; continue
        i+=1
    return ok and not stack,depth,encl,root
ok,depth,encl,root=parse(S)
def expr(n):
    if isinstance(n,int): return f'G{n}'
    parts=[expr(c) for c in n[1]]
    if not parts: return 'P1'          # an empty bracket holds trivially
    e=parts[-1]
    for p in reversed(parts[:-1]): e=f'meet({p}, {e})'
    return e
E=expr(root)
if __name__=='__main__':
    print('balanced',ok); print('numeral: depth / enclosing bracket'); [print(f'  {k:2d}: {depth[k]} {encl[k]}') for k in sorted(depth)]
    print('decision shape:',E); json.dump(dict(string=S,balanced=ok,depth=depth,encl=encl,expr=E),open('arch11.json','w'))
