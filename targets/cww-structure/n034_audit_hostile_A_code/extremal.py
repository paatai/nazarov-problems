# Curated by Paata Ivanisvili
"""Audit: extremal splittings. For x inside / just outside each arc of level <=3 minimise the relative defect E/(2 c psi) over tau (tau not tiny), report minimiser and compare with the labels of the parents."""
import numpy as np
from scipy.optimize import minimize_scalar
from bvec import *
B=BV(3,7); C=B.C; top=B.top
arcs={}
for i in C.zones:
    z=C.zones[i]; N=z['N']; T=z['T']
    for k in range(1,N): arcs[i+k/N]=(S3-T*z['th'][k-1][1],S3-T*z['th'][k][0])
    q=S3-T*z['th'][-1][1]; r=S3-Tch[i+1]*C.zones[i+1]['th'][0][0] if i+1 in C.zones else S3-Tch[i+1]; arcs[i+1.0]=(q,r)
arcs[0.0]=(1.0,1.0)
def rel(x,t):
    t=np.atleast_1d(t); r=np.sqrt(1-t*t); a=(x-t)/r; b=(x+t)/r; ok=((b<=top)|(b>=S3))&((a<=top)|(a>=S3))
    E=2*B(np.array([x]))[0]-B(a)-B(b); return np.where(ok,E/(2*c*np.maximum(np.abs((Phi(a)+Phi(b))/2-Phi(x)),1e-3*t**4)),9.0),a,b
def best(x,tmin):
    ts=np.linspace(tmin,0.999,6001); q,_,_=rel(x,ts); o=np.argsort(q)[:1]; res=(9,)
    for j in o:
        lo,hi=ts[max(j-1,0)],ts[min(j+1,len(ts)-1)]
        for _ in range(6):
            tt=np.linspace(lo,hi,41); qq,aa,bb=rel(x,tt); jj=np.argmin(qq); lo,hi=tt[max(jj-1,0)],tt[min(jj+1,40)]
        if qq[jj]<res[0]: res=(qq[jj],tt[jj],aa[jj],bb[jj])
    return res
def lab(y):
    for s,(q,r) in arcs.items():
        if q-2e-9<=y<=r+2e-9 and (s*8==int(s*8)): return s
    return None
for s in sorted(arcs):
    if s==0 or s*8!=int(s*8): continue
    q,r=arcs[s]; L=r-q; m=1; 
    while s*m!=int(s*m): m*=2
    par=(s-1/m,s+1/m) if m>1 else (s-1,'>sqrt3')
    ins=[best(q+L*f,0.012) for f in (0.02,0.3,0.7,0.98)]; out=[best(x,0.012) for x in (q-0.5*L,q-0.1*L,r+0.1*L,r+0.5*L)]
    labs={(lab(v[2]),lab(v[3]) if v[3]<S3 else '>sqrt3') for v in ins}
    print('s=%-6s arc=[%.9f,%.9f] inside max defect %.1e, partners in arcs %s (expected %s) | outside(-.5L,-.1L,+.1L,+.5L) defects %s'%(s,q,r,max(v[0] for v in ins),labs,par,' '.join('%.1e'%v[0] for v in out)))
