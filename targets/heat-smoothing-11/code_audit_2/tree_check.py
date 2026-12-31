# Curated by Paata Ivanisvili
# Remark (a) of P4 Theorem 2: radial chain of a binary tree of depth M (no killing), p = 4: smallest (k_p/d) over the spectral gaps d
import numpy as np, sys
from thm2_chain import minq, spec
p=4.0; b=np.log(2)
for M in (10,20,40,80):
    y=np.arange(M+1); pi=2.0**y; W=np.zeros((M+1,M+1))
    for i in range(M): W[i,i+1]=W[i+1,i]=2.0**(i+1)
    lam,U,N=spec(W,pi); best=(9,)
    for j in range(1,max(8,M//3)):
        T=np.arange(M+1)>=j; st=[]
        for Y in (M/8,M/4,M/2,M):
            for s in (0,2,5): st.append(np.where((y>=s)&(y<=s+Y),np.sin(np.pi*(y-s+.5)/(Y+1)),0.)*(1+0*y))
        q,f=minq(N,pi,U[:,T],p,st)
        if q/lam[j]<best[0]: best=(q/lam[j],j,lam[j],q)
    print("M",M,"min k/d = %.3f at eigenvalue number %d, d = %.3f, k = %.4f"%best,flush=True)
