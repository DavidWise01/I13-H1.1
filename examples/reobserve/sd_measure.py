"""reobserve v0+4 D1/D2: the three routes on the same bytes, each its own I-13 program, steps from the runner."""
import sys;sys.path.insert(0,'../machina');from launch import Ledger;import seal_dual,poly_batch
LG=Ledger('sd_ledger.json',2.0e6,0.1e6)
b=open('today/c6_record.json','rb').read();ab=b'ab'
o1,n1=LG.launch('sd_old',seal_dual.prog([('c6',b,None,None),('ab',ab,None,None)],new=False),80000)
o2,n2=LG.launch('sd_polyold',poly_batch.SRC+f"I A0 <- [{', '.join(map(str,b))}]\nI PH0 <- phH(A0, 0, {len(b)})\n",90000)
o3,n3=LG.launch('sd_polynew',seal_dual.prog([('c6',b,None,None),('ab',ab,None,None)],old=False),80000)
print('old',n1,'polyold',n2,'polynew',n3,'bytes',len(b),'PH',o3['PH_c6'],o3['PH_ab'],o2['PH0'],'CK',o1['CK_c6'])
