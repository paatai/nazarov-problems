# Curated by Paata Ivanisvili
# formula (N3) of constructor_D3.md against the true level function X_P on the grid (b >= C), and P+F_psi against it. usage: n3.py file Q
import numpy as np, sys
from xp import load, XP
fn,Q=sys.argv[1],float(sys.argv[2]); n,x,g=load(fn); K=np.load(fn+'.full.npy'); t,ph,sg,q=K[:,0],K[:,1],K[:,2],K[:,3]; c=t[-1]+ph[-1]/q[-1]
def N3(a,b,P):
    v=np.sqrt(P); i=np.clip(np.searchsorted(t,a,side='right')-1,0,len(t)-1); pa=ph[i]-q[i]*(a-t[i]); sa=sg[i]-q[i]**2*(a-t[i])
    if a<c and pa>v and b<=a+(pa-v)/q[i]: return pa*pa-(b-a)*sa
    r=(ph-v)/(b-t); k=np.flatnonzero(r>=r.max()*(1-1e-13)).max(); return P-(b-a)*(sg[k]-(ph[k]**2-P)/(b-t[k]))
for P in (0.02,0.1,0.3):
    h=XP(x,g,P); best=(-9,);low=(9,)
    for j in range(n):
        if x[j]<c or x[j]>2*c: continue
        for i in range(1,j):
            d=h[i,j]-N3(x[i],x[j],P); best=max(best,(d,x[i],x[j])); low=min(low,(d,x[i],x[j]))
    print("P=%.2f  max(X_P - N3) = %.2e at (%.2f,%.2f), min = %.1e at (%.2f,%.2f)"%((P,)+best+low))
