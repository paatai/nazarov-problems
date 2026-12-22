# Curated by Paata Ivanisvili
# PLANAR_LOWER.md, Section 7: random admissible symmetric polygons, a(S) - L with the L of PLANAR_INTERFACE.md
import numpy as np
rng=np.random.default_rng(7); MU=.62; M=np.sqrt(np.pi**2/4-1)
def bf(v): return np.sqrt(np.maximum(np.pi**2/4-v*v,1.))
ag=np.linspace(0,np.pi/2,20001); kg=ag-np.sin(ag)
def beta(v): b=bf(v); K=np.pi/2*(1-1/b); return np.where(K<np.pi/2-1,b*np.cos(np.interp(K,kg,ag)),0.)
rows=[list(map(float,l.split())) for l in open('/agent/repos/nazarov-problems/targets/central-section-perimeters-3/code_A4/planar_tables.txt') if l[0]!='#' and l.strip()][1:]
RR=np.array([r[0] for r in rows]); LL=np.array([r[1] for r in rows])-.02
n=1440; th=np.pi*(np.arange(n)+.5)/n
from scipy.spatial import ConvexHull
def norm(V):
    H=ConvexHull(np.vstack([V,-V])); return H
def stats(V):
    P=np.vstack([V,-V]); H=ConvexHull(P); per=H.area; s=2*np.pi/per; N=H.equations[:,:2]; h=-H.equations[:,2]*s; W=P[H.vertices]*s
    return W,N,h
def rad(N,h,t): u=np.stack([np.sin(t),np.cos(t)]); return 1/((N/h[:,None])@u).max(0)
best={}; cnt=0; viol=0; mn=9
for it in range(60000):
    k=rng.integers(2,6); V=rng.normal(size=(k,2)); V/=np.linalg.norm(V,axis=1)[:,None]**rng.uniform(.6,1); V[:,0]*=rng.uniform(.7,1)
    W,N,h=stats(V); r=rad(N,h,th)
    if r.min()<MU or r.max()>M: continue
    p=np.roll(r,-n//2); m=r>=1
    if m.any() and ((p[m]<beta(r[m])-1e-9).any() or (p[m]>bf(r[m])+1e-9).any()): continue
    cnt+=1
    for v in W:   # A_0 = vertices and random points
        for al in (np.arctan2(v[0],v[1]),rng.uniform(0,2*np.pi)):
            r0=rad(N,h,np.array([al]))[0]; rr=rad(N,h,al+th); a=((rr-r0)/np.sin(th)).sum()*np.pi/n; d=a-np.interp(r0,RR,LL)
            if d<mn: mn=d; arg=(r0,a)
            if d<0: viol+=1
print(cnt,'admissible polygons; smallest a-L = %.4f at rho0=%.4f a=%.4f; violations %d'%(mn,arg[0],arg[1],viol))
