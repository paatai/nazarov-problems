# Curated by Paata Ivanisvili
"""Hostile audit A: attack on the conjecture C_d = c_d in the thin-body limit.
A thin body over a planar convex set M (circumcentre 0, circumradius 1) with concave thickness w has centroid int x w^(d-2)/int w^(d-2).
Here M = conv({p1,p2} u arc(q1,q2)) with arbitrary angles (0 must be in the hull of the contact points), w = min of one or two affine
functions that are >= 0 on M. Maximize |centroid| over all parameters. Evidence only. Usage: nice -n 10 python3 thin_limit.py"""
import numpy as np, time, math
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
from check_theorem3 import C
gx,gw=np.polynomial.legendre.leggauss(12); gx=(gx+1)/2; gw=gw/2
def value(par,d,two):
    p1,p2,q1,q2=par[:4]; q1,q2=min(q1,q2),max(q1,q2); arc=np.linspace(q1,q2,50); th=np.r_[p1,p2,arc]; P=np.c_[np.cos(th),np.sin(th)]
    s=np.sort(np.mod(th,2*np.pi)); gap=np.max(np.diff(np.r_[s,s[0]+2*np.pi]))
    if gap>np.pi+1e-9: return 5*(gap-np.pi)          # 0 not in the hull of the contact points
    V=P[ConvexHull(P,qhull_options='QJ').vertices]; c=V.mean(0); S=0.;X=np.zeros(2)
    L=[]
    for k in range(two):
        a=par[4+2*k]; n=np.array([math.cos(a),math.sin(a)]); L.append((n,-(V@n).min()+abs(par[5+2*k])*(1 if k else 1)))
    amp=[1.]+[math.exp(par[8])]*(two-1)
    for i in range(len(V)):
        A,B=V[i],V[(i+1)%len(V)]; J=abs((A-c)[0]*(B-c)[1]-(A-c)[1]*(B-c)[0]); u,v=np.meshgrid(gx,gx,indexing='ij'); r=u; t=v
        pts=c+r[...,None]*((A-c)*(1-t[...,None])+(B-c)*t[...,None]); w=np.min([amp[k]*(pts@n+o) for k,(n,o) in enumerate(L)],0); W=np.outer(gw,gw)*r*J*np.maximum(w,0)**(d-2); S+=W.sum(); X+=(W[...,None]*pts).sum((0,1))
    return -np.linalg.norm(X/S)
rng=np.random.default_rng(3)
for d in (3,4,6,12):
    c=float(C[d]) if d in C else None
    if c is None:
        from check_theorem3 import cd; c=float(cd(d))
    best=(0,None); t0=time.time(); n=0; tilt=0
    while time.time()-t0<100:
        two=1 if rng.random()<.6 else 2; h=rng.uniform(.3,.98); x0=np.r_[rng.normal(0,.4),np.pi+rng.normal(0,.4),np.pi/2-math.acos(h)+rng.normal(0,.2),np.pi/2+math.acos(h)+rng.normal(0,.2),np.pi/2+rng.normal(0,.5),abs(rng.normal(0,.2)),rng.uniform(0,2*np.pi),abs(rng.normal(0,1)),rng.normal()]
        try: r=minimize(value,x0,args=(d,two),method='Nelder-Mead',options={'maxiter':900,'xatol':1e-7,'fatol':1e-10})
        except Exception: continue
        n+=1
        if -r.fun>best[0]: best=(-r.fun,r.x,two)
    x=best[1]; print('d=%d: %d searches, best |g-o|/R = %.6f, c_d = %.6f, ratio %.6f; contact angles (deg) %s'%(d,n,best[0],c,best[0]/c,np.round(np.degrees(x[:4]),2)),'' if best[0]<=c+2e-4 else 'EXCEEDS c_d',flush=True)
