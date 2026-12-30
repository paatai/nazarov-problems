# Curated by Paata Ivanisvili
"""N034 paper audit 1: part of (r_i,q_{i+1}) covered by the arcs I_s, i<s<i+1 (Section 11: 0.02, 0.7, 2.3, 3.2 percent); own model; output in cover_output.txt."""
import sys
sys.argv=['x']
from sec11 import *
q1={0:1.40532649,1:1.61939988,2:1.70054012,3:1.72490758}; r={0:1.,1:1.40763522,2:1.63358399,3:1.70951222}
for dep in (5,7):
  for i in range(4):
    Z=Zs[i]; lp=[.1686,.1468,.1341,.13][i]; lm=[.1525,.119,.0985,.0922][i]; xg,keys,cr=arcs(Z,dep,lm-.012,lp+.012,n=20001); N=Z.N; tot={}
    for k in range(1,N):
        a=float(Z.S[k][0](cr[k-1])); b=float(Z.S[k][0](cr[k])); l=(a-b)*T[i]; j=k; n=dep
        while j%2==0: j//=2; n-=1
        tot[n]=tot.get(n,0)+l
    s=sum(tot.values()); g=q1[i]-r[i]; ls=[tot[n] for n in sorted(tot)]
    print(dep,i,["%.3e"%x for x in ls],"sum/(q_{i+1}-r_i) = %.4f%%"%(100*s/g),flush=True)
