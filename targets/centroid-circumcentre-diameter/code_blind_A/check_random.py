"""Curated by Paata Ivanisvili
Independent tests with random bodies (evidence only).  Uses the functions of main3.cpp through a small test server (path in argv[1]).
(1) For random feasible triples, c <= zeta <= 1 and random convex bodies K in the ball with p1,p2,p3,0,(0,0,zeta) in K: int_K (z-c) dx <= S.
(2) For random planar sections Q: weighted centroid height <= table value P(x,beta).
(3) Search for bodies with large |g-o|/diam among random polytopes, improved by random steps."""
import sys, subprocess, numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(4); C3=0.597082517058
def moments(P):                                                     # volume and first moment of conv P
    h=ConvexHull(P,qhull_options='QJ'); c=P[h.vertices].mean(0); T=P[h.simplices]-c; v=np.abs(np.linalg.det(T))/6; return v.sum(), (v[:,None]*(T.sum(1)/4+c)).sum(0)
q=[]; val=[]
while len(q)<1500:
    s=rng.uniform(-1,1,3) if rng.random()<.5 else np.clip(rng.normal(0,.3,3),-.99,.99); D=np.sort(rng.uniform(0,2*np.pi,2)); D12,D23,D31=D[0],D[1]-D[0],2*np.pi-D[1]
    if max(D12,D23,D31)>np.pi: continue
    r=np.sqrt(1-s*s); m=np.array([r[1]*r[2]*np.sin(D23),r[2]*r[0]*np.sin(D31),r[0]*r[1]*np.sin(D12)]); t=-(m@s)/m.sum()
    if t<0: continue
    al=np.array([0,D12,D12+D23]); p=np.c_[r*np.cos(al),r*np.sin(al),s]; c=rng.uniform(.4875,.597); best=-9
    for _ in range(12):
        z=rng.uniform(c,1); n=rng.integers(0,40); th=np.arccos(rng.uniform(rng.uniform(.3,.95),1,n)); f=rng.uniform(0,2*np.pi) if rng.random()<.5 else al[rng.integers(3)]; ph=f+rng.normal(0,rng.choice([.05,.5,3]),n)
        K=np.r_[p,[[0,0,0],[0,0,z]],np.c_[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]*rng.choice([1,.95])]
        try: V,M=moments(K)
        except Exception: continue
        best=max(best,M[2]-c*V)
    q.append("S %.12f %.12f %.12f %.12f %.12f %.12f %.12f"%(*s,D12,D23,c,t)); val.append(best)
qp=[]; vp=[]
for _ in range(3000):
    x=rng.uniform(-1,1); b=rng.uniform(0,np.pi/2); R=np.sqrt(1+x*x); pp=np.pi/2+np.arctan(x); n=rng.integers(1,8); a=np.sort(rng.uniform(-pp,pp,2)); ps=rng.uniform(a[0],a[1],n); lam=rng.choice([1,1,rng.uniform(.5,1)])
    pts=np.r_[[[-1,0],[1,0]],np.c_[R*np.sin(ps),x+R*np.cos(ps)]*[1,1]]; pts=pts[pts[:,1]>=0]; pts[2:]*=lam
    try: h=ConvexHull(pts)
    except Exception: continue
    o=pts[h.vertices]; c0=o.mean(0); T=np.stack([np.broadcast_to(c0,o.shape),o,np.roll(o,-1,0)],1); A=np.abs((T[:,1,0]-T[:,0,0])*(T[:,2,1]-T[:,0,1])-(T[:,2,0]-T[:,0,0])*(T[:,1,1]-T[:,0,1]))/2; rr=T[:,:,1]; H=T[:,:,0]*np.sin(b)+T[:,:,1]*np.cos(b)
    I=(A*rr.sum(1)/3).sum(); J=(A/12*((H*rr).sum(1)+H.sum(1)*rr.sum(1))).sum(); qp.append("P %.12f %.12f"%(x,b)); vp.append(J/I)
out=subprocess.run([sys.argv[1]],input="\n".join(q+qp)+"\n",capture_output=True,text=True).stdout.split(); S=np.array(out[:len(q)],float); P=np.array(out[len(q):],float); val=np.array(val); vp=np.array(vp)
print("(1) %d triples, 12 bodies each: violations of int_K (z-c) <= S: %d;  smallest S - int: %.5f;  S<0 in %d cases"%(len(q),(val>S).sum(),(S-val).min(),(S<0).sum()))
print("(2) %d planar sections: violations of height <= P: %d;  smallest P - height: %.5f"%(len(P),(vp>P).sum(),(P-vp).min()))
def ratio(P):
    V,M=moments(P); g=M/V; hv=P[ConvexHull(P,qhull_options='QJ').vertices]; D=np.sqrt(((hv[:,None]-hv[None])**2).sum(-1)).max(); c=hv.mean(0)
    for k in range(400): d=hv-c; j=np.argmax((d**2).sum(1)); c=c+d[j]/(k+2)                               # smallest ball (Badoiu-Clarkson)
    return np.linalg.norm(g-c)/D
top=0
for st in range(14):
    P=rng.normal(size=(9,3)); 
    if st%2==0: P[:2]=[[1,0,0],[-1,0,0]]; P[2:]*=.3; P[2:,2]+=.8; P[2:,1]*=.1
    f=ratio(P); sg=.3
    for it in range(1500):
        Q=P+sg*rng.normal(size=P.shape)*(rng.random(P.shape)<.3)
        try: h=ratio(Q)
        except Exception: continue
        if h>f: P,f=Q,h; sg=min(.5,sg*1.2)
        else: sg=max(1e-3,sg*.99)
    top=max(top,f)
print("(3) largest |g-o|/diam found: %.4f  (c_3/2 = %.4f)"%(top,C3/2))
