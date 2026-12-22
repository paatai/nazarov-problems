"""Floating-point test of the planar bounds (not used in the proof): random symmetric convex polygons M with perimeter 2 pi, R-disc and r_in-disc constraints, rho(pi/2)>=r2, boundary point P0 (vertex or inner point of an edge), plus local
optimisation towards the bounds.  A(M) by the closed formula for polygons; compared with planar_lower.txt (rho0) and planar_upper.txt (rho0,|q|) for every support slope q at P0."""
import numpy as np
rng=np.random.default_rng(7); PI=np.pi; R=np.sqrt(PI**2/4-1); RIN=.5778
L=np.array([[float(x) for x in l.split()[:4]] for l in open('planar_lower.txt')]); U=np.array([[float(x) for x in l.split()] for l in open('planar_upper.txt') if l[0]!='#'])
def lo(r): i=min(max(np.searchsorted(L[:,0],r)-1,0),len(L)-1); t=(r-L[i,0])/(L[i,1]-L[i,0]); return (1-t)*L[i,2]+t*L[i,3]
def hi(r,q):
    i=min(max(np.searchsorted(U[:,0],r)-1,0),len(U)-2); t=(r-U[i,0])/(U[i+1,0]-U[i,0]); k=min(int(abs(q)/.16),U.shape[1]-3); u=abs(q)/.16-k; f=lambda row:(1-u)*row[1+k]+u*row[2+k]; return (1-t)*f(U[i])+t*f(U[i+1])
def rst(s):
    if s<=1: return 1.
    a,b=.3,1.
    for _ in range(60): m=(a+b)/2; a,b=(m,b) if np.sqrt(s*s-m*m)+s*np.arcsin(m/s)<PI/2 else (a,m)
    return a
def hull(P):   # convex hull of symmetric set, ordered by angle
    from scipy.spatial import ConvexHull
    Q=np.vstack([P,-P]); h=ConvexHull(Q); return Q[h.vertices]
def info(V,phi):   # V vertices counterclockwise; P0 at angle phi: returns rho0, A, slope interval, z
    e=np.array([np.cos(phi),np.sin(phi)]); T=np.array([[e[0],e[1]],[-e[1],e[0]]]); W=V@T.T; W=W[np.argsort(np.arctan2(W[:,1],W[:,0])%(2*PI))]; n=len(W); up=[]; 
    for i in range(n):
        a,b=W[i],W[(i+1)%n]
        if a[1]<=1e-12<b[1]+1e-15 and b[1]>1e-12: rho=a[0]+(b[0]-a[0])*(-a[1])/(b[1]-a[1]); first=i; d1=b-a
    S=W[W[:,1]>1e-9]; S=S[np.argsort(np.arctan2(S[:,1],S[:,0]))]; x,y=S.T; dl=np.where(np.abs(np.diff(y))<1e-9,2/(y[1:]+y[:-1]),np.log(y[1:]/y[:-1])/np.where(np.diff(y)==0,1,np.diff(y))); A=rho*np.log(y[0]*y[-1]/(4*rho*rho))+((x[:-1]*y[1:]-x[1:]*y[:-1])*dl).sum()
    P0=np.array([rho,0.]); f1=S[0]-P0; f2=P0+S[-1]; q=[f1[0]/f1[1],f2[0]/f2[1]]; P=np.vstack([P0,S,-P0]); z=np.nan
    for a,b in zip(P[:-1],P[1:]):
        if a[0]>=0>b[0]: z=a[1]+(b[1]-a[1])*a[0]/(a[0]-b[0])
    return rho,A,min(q),max(q),z
def per(V): return np.hypot(*(np.roll(V,-1,0)-V).T).sum()
def valid(V,rho,z):
    W=np.roll(V,-1,0); h=np.abs(V[:,0]*W[:,1]-V[:,1]*W[:,0])/np.hypot(*(W-V).T); r2=max(RIN,rst(np.sqrt(PI**2/4-rho**2))) if rho>=1 else RIN; return np.hypot(*V.T).max()<=R and h.min()>=RIN and z>=r2 and RIN<=rho<=R
def ev(P,phi):
    V=hull(P); V=V*2*PI/per(V); r,A,q1,q2,z=info(V,phi); 
    if not valid(V,r,z): return None
    qm=0. if q1<=0<=q2 else min(abs(q1),abs(q2)); return A-lo(r),min(hi(r,qm),hi(r,max(abs(q1),abs(q2))))-A,r
gl=gu=9; cnt=0
for t in range(4000):
    m=rng.integers(2,9); a=np.sort(rng.uniform(0,PI,m)); P=np.c_[np.cos(a),np.sin(a)]*rng.uniform(.75,1.25,m)[:,None]; phi=rng.choice(a) if rng.random()<.5 else rng.uniform(0,PI); e=ev(P,phi)
    if e is None: continue
    cnt+=1; gl=min(gl,e[0]); gu=min(gu,e[1])
    if t%8==0:                          # local search towards one of the bounds
        k=t//8%2; cur=e[k]; s=.1
        while s>.003:
            P2=P+s*rng.normal(size=P.shape)*(rng.random(P.shape)<.5); f2=phi+.3*s*rng.normal(); e2=ev(P2,f2)
            if e2 is not None and e2[k]<cur: P,phi,cur=P2,f2,e2[k]; s*=1.2; gl=min(gl,e2[0]); gu=min(gu,e2[1])
            else: s*=.97
print('admissible polygons',cnt,' smallest A-lower bound %.4f, smallest upper bound-A %.4f'%(gl,gu))
