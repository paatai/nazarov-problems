# Curated by Paata Ivanisvili
# exact rational recomputation (no balls) at some nodes: residual of (19.2) and positive definiteness of all blocks
from sym import *
from poly import TABQ
import numpy as np, sys
from math import sqrt
Z=np.load('nodes.npz'); N=int(Z['N']); L,S=make_blocks(4); d1=Fr(85,10000); ident=lambda f: f
def ldl(G):
    n=len(G); A=[r[:] for r in G]; m=None
    for k in range(n):
        if A[k][k]<=0: return None
        m=A[k][k] if m is None else min(m,A[k][k])
        for i in range(k+1,n):
            f=A[k][i]/A[k][k]
            for j in range(i,n): A[i][j]-=f*A[k][j]
    return m
for j in [int(a) for a in sys.argv[1:]]:
    v=[Fr(float(x)) for x in Z['v'][j]]; om=Fr(j,N); u=1+om*om; c=(1-om*om)/u; s=2*om/u
    b=build(c,s,ident); E=pp*(horner(TABQ['eta1'],c,ident)*Fr(1,2))+b['quad']+b['cub']*c
    R=E+kap*Fr(float(Z['l'][j]))-nrm*d1; col=0; mn=None; ok=True
    for name,mult,G,ux in L:
        for irr,els in G.items():
            n=len(els); g=[[None]*n for _ in range(n)]; P=Pol()
            for a in range(n):
                for e in range(a,n):
                    g[a][e]=g[e][a]=v[col]; t=els[a][0]*els[e][0]+els[a][1]*els[e][1]; P=P+(subst(t) if ux else t)*(v[col]*(1 if a==e else 2)); col+=1
            R=R-mult*P; m=ldl(g); ok=ok and m is not None; mn=m if mn is None else min(mn,m)
    for P in S: ok=ok and v[col]>=0; R=R-P*v[col]; col+=1
    nd=[sqrt(sum(float(x)**2 for k,x in R.d.items() if len(k)==d)) for d in range(5)]
    print('node',j,'all blocks positive definite',ok,'smallest pivot %.2e'%float(mn),'residual norms by degree',['%.1e'%x for x in nd],'linear part = r*kappa',all(R.d.get((i,),0)==R.d.get((0,),0) for i in (4,7,9)) and all(R.d.get((i,),0)==0 for i in (1,2,3,5,6,8)),flush=True)
