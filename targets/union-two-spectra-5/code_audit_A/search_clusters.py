# Curated by Paata Ivanisvili
# The same search as in search_E.py for clusters: Gamma u (Gamma+s) (item (ii)), an anchored union (item (iii)) and Gamma alone; growing size. Evidence only.
import numpy as np, sys, re
src=open(__file__.replace('search_clusters','search_E')).read(); exec(src[:src.index("fam=[")])
def b2(n):                                            # greedy B_2-set
    A=[1]; D=set(); x=1
    while len(A)<n:
        x+=1; new={x-a for a in A}
        if len(new)==len(A) and not new&D: D|=new; A.append(x)
    return A
G=2**15
for n in (6,10,14):
    g=b2(n); mx=max(g); sets={'Gamma':g,'Gamma u Gamma+1':sorted(set(g)|{a+1 for a in g}),'Gamma u Gamma+s':sorted(set(g)|{a+3*mx+1 for a in g}),
      'anchored a -> a+3^i':sorted(set(4*a for a in g)|{4*a+[1,2,3,5,7,9,11,13,15,17,19,21,23,25][i] for i,a in enumerate(g)})}
    for k,l in sets.items():
        print('n=%2d %-20s #Lambda=%2d  '%(n,k,len(l))+'  '.join('m=%.2f: %.4f'%(m,inf(l,m,G,12,25)) for m in (.5,.25))); sys.stdout.flush()
