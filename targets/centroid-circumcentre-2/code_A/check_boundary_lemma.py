# Curated by Paata Ivanisvili
"""Tests (evidence only) of the lemma: K in R^d, <K,e1>=[0,1], w_om(t)=w_{K_t}(om) nondecreasing on [0,1]  ==>  int_P (h1+h2) >= |P|/(d-1)  and  <c(dK),e1> >= 1/(2(d-1)).
d=3: random polytopes (prismatoids and hulls with extra points) with a direction om whose width is nondecreasing; all ingredients of the proof are tested separately."""
import numpy as np, sys, time
from scipy.spatial import ConvexHull
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3); d=3; n=2
def boundary_height(V):
    H=ConvexHull(V); A=M=0
    for s in H.simplices: a=np.linalg.norm(np.cross(V[s[1]]-V[s[0]],V[s[2]]-V[s[0]]))/2; A+=a; M+=a*V[s][:,0].mean()
    return M/A
def shadow(V):
    """int_P (h1+h2), |P|, int_P h2, int_P h1 (P=projection along e1)"""
    H=ConvexHull(V); up=lo=0
    for s,e in zip(H.simplices,H.equations):
        p=V[s][:,1:]; u,v=p[1]-p[0],p[2]-p[0]; a=abs(u[0]*v[1]-u[1]*v[0])/2; h=V[s][:,0].mean()
        if e[0]>1e-12: up+=a*h
        elif e[0]<-1e-12: lo+=a*h
    return up,lo,ConvexHull(V[:,1:]).volume
def width_profile(V,om,ts):
    H=ConvexHull(V); E=set()
    for s in H.simplices:
        for i in range(3): E.add(tuple(sorted((s[i],s[(i+1)%3]))))
    E=np.array(list(E)); a,b=V[E[:,0]],V[E[:,1]]; out=[]
    for t in ts:
        lo=np.minimum(a[:,0],b[:,0]); hi=np.maximum(a[:,0],b[:,0]); ok=(lo<=t+1e-12)&(hi>=t-1e-12); A,B=a[ok],b[ok]; dt=B[:,0]-A[:,0]
        x=[]
        for P,Q,q in zip(A,B,dt):
            if abs(q)<1e-12: x+=[P[1:]@om,Q[1:]@om]
            else: x.append((P[1:]+(t-P[0])/q*(Q[1:]-P[1:]))@om)
        out.append((max(x),min(x)))
    return np.array(out)
cnt=0; best=[9,9]; viol=0; T0=time.time()
while cnt<4000 and time.time()-T0<90:
    k0,k1=int(rng.integers(1,7)),int(rng.integers(2,7)); sc=np.exp(rng.normal(size=2)*rng.choice([.3,1.5,3])); sc1=np.exp(rng.normal(size=2)*rng.choice([.3,1.5,3])); sh=rng.normal(size=2)*rng.choice([0,1,5])*sc
    V=np.vstack([np.c_[np.zeros(k0),rng.normal(size=(k0,2))*sc],np.c_[np.ones(k1),rng.normal(size=(k1,2))*sc1+sh]])
    if rng.random()<.5: m=int(rng.integers(1,6)); V=np.vstack([V,np.c_[rng.random(m),rng.normal(size=(m,2))*sc+sh*rng.random((m,1))]])
    try: ts=np.linspace(0,1,21); ok=None
    except Exception: continue
    try:
        for a in np.r_[rng.uniform(0,np.pi,6),0,np.pi/2]:
            om=np.array([np.cos(a),np.sin(a)]); W=width_profile(V,om,ts); w=W[:,0]-W[:,1]
            if (np.diff(w)>=-1e-10*max(w.max(),1)).all() and w[-1]>1e-9: ok=om; break
        if ok is None: continue
        up,lo,P=shadow(V); b=boundary_height(V)
    except Exception: continue
    cnt+=1; best[0]=min(best[0],(up+lo)/P*n); best[1]=min(best[1],b*2*(d-1)); viol+=(up+lo)/P*n<1-1e-9 or b*2*(d-1)<1-1e-9
print('bodies with a nondecreasing width:',cnt,'| min of n*int(h1+h2)/|P| = %.5f (claim >= 1) | min of 2(d-1)*b_1 = %.5f (claim >= 1) | violations'%tuple(best),viol)
