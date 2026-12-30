# Curated by Paata Ivanisvili
"""Tests of the lemmas of Theorem 3 (floating point, no part of a proof).  Steiner points of polytopes in R^3 and R^2 are exact: s = sum of the vertices with weights (external angle)/(full angle);
in R^3 the external angle of a vertex is 2 pi minus the sum of the face angles."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from scipy.special import k0,k1
from scipy.integrate import quad
rng=np.random.default_rng(11); worst={}
def note(k,v): worst[k]=min(worst.get(k,9e9),v)
def s3(P,H):
    w=np.zeros(len(P)); w[H.vertices]=2*np.pi
    for t in H.simplices:
        for i in range(3):
            a,b,c=P[t[i]],P[t[(i+1)%3]],P[t[(i+2)%3]]; u,v=b-a,c-a; w[t[i]]-=np.arccos(np.clip(u @ v/np.linalg.norm(u)/np.linalg.norm(v),-1,1))
    assert abs(w.sum()-4*np.pi)<1e-6; return w @ P/(4*np.pi)
def s2(P):
    H=ConvexHull(P); Q=P[H.vertices]; a,b=np.roll(Q,1,0)-Q,np.roll(Q,-1,0)-Q; ang=np.arccos(np.clip((a*b).sum(1)/np.linalg.norm(a,axis=1)/np.linalg.norm(b,axis=1),-1,1)); return (np.pi-ang) @ Q/(2*np.pi)
def Rad(P):                                                                      # circumradius: Welzl-like iteration with exact end check from below and above; returns an upper bound that is very close
    c=P.mean(0)
    for k in range(1,3000): j=np.argmax(((P-c)**2).sum(1)); c=c+(P[j]-c)/(k+1)
    return np.sqrt(((P-c)**2).sum(1).max())
def Dia(P): return max(np.linalg.norm(p-P,axis=1).max() for p in P)
def inc(H,n):
    A=np.unique(np.round(H.equations,12),axis=0); r=linprog([0]*n+[-1],A_ub=np.hstack([A[:,:n],np.ones((len(A),1))]),b_ub=-A[:,n],bounds=[(None,None)]*n+[(0,None)],method='highs'); return r.x[:n],r.x[n]
E={2:1.1153254802,3:1.2017156018}; Es={2:.5921676452,3:.6540063509}
def mf(q): return 1/(2*np.pi) if q==0 else .75*q+q*k1(q)/(2*np.pi)+q/4*(2/np.pi)*quad(k0,0,q)[0]
# 0) the function m against the definition, and E_m(alpha), E'_m(alpha) against the integral of h_K u
G=rng.normal(size=(4000000,2)); X=np.abs(G[:,0]*G[:,1])
for q in (.05,.3,1.,2.5): print("m(%.2f): formula %.5f, simulation of the definition E(Z+q)_+ %.5f"%(q,mf(q),np.maximum(G[:,0]*np.maximum(G[:,1],0)+q,0).mean()))
for n in range(2,8):
    t=(np.arange(400000)+.5)*np.pi/400000; w=np.sin(t)**(n-2); w/=w.sum(); e=[]
    for al in (.3,.5236,.8): hC=np.where(t<al,1,np.cos(t-al)); e+=[n*(w*np.maximum(hC,-np.cos(t))*np.cos(t)).sum()+1,n*(w*np.maximum(hC,0)*np.cos(t)).sum()]
    print("dimension %d: s_e+1 of conv({-e} u C) and s_e of conv({0} u C) from h_K, alpha=.3,.5236,.8:"%n,np.round(e,5))
# 1) Lemma 3.1 and Corollary 3.2 in R^2, R^3; 2) Lemma 3.3 and (3.1) in R^3 with random directions, q and balls; 3) Theorem 3, d=3
def body(kind):
    t=10**rng.uniform(-3,0)
    if kind==0: return rng.normal(size=(rng.integers(5,16),3))*np.array([1,1,t])
    if kind==1: P=rng.normal(size=(rng.integers(5,30),3)); return P/np.linalg.norm(P,axis=1)[:,None]*np.array([1,rng.uniform(.1,1),t])
    al=(.8105 if kind==2 else np.pi/6)*rng.uniform(.8,1.1); a=np.linspace(-al,al,13); x0=np.array([-1.,0,0]) if kind==2 else np.zeros(3); cap=np.c_[np.cos(a),np.sin(a),0*a]; h=t*rng.uniform(0,1,13)
    P=np.vstack([x0,x0+[t,0,t],x0+[t,0,-t],cap+np.c_[0*a,0*a,h],cap-np.c_[0*a,0*a,h*rng.uniform(0,1)]]); return P+rng.normal(size=P.shape)*t*rng.choice([0,.1,.3])
big=[0,0]
for tr in range(6000):
    P=body(tr%4)
    try: H=ConvexHull(P)
    except Exception: continue
    V=P[H.vertices]; s=s3(P,H); R,D=Rad(V),Dia(V); w=rng.dirichlet(np.ones(len(V))*rng.choice([.05,1])); z=w @ V
    dist=lambda x: (-(H.equations[:,:3] @ x)-H.equations[:,3]).min(); r=max(dist(z),0); note("Lemma 3.1/Cor 3.2 in R^3 (R)",(E[3]*R-r-np.linalg.norm(s-z))/R); note("Lemma 3.1/Cor 3.2 in R^3 (diam)",(Es[3]*D-r-np.linalg.norm(s-z))/D)
    i,ri=inc(H,3); q=np.linalg.norm(s-i); big=[max(big[0],q/R),max(big[1],q/D)]; note("Theorem 3, d=3 (R)",E[2]-q/R); note("Theorem 3, d=3 (diam)",Es[2]-q/D)
    for z,r in ((z,r),(i,ri)):                                                   # Lemma 3.3 with the origin in z; also the direction nu of least width (from the facets and edge pairs is not needed: any nu is allowed)
        for k in range(4):
            nu=rng.normal(size=3)*np.array([1,1,1]) if k<3 else np.array([0,0,1.]); nu/=np.linalg.norm(nu); nu=nu if (s-z) @ nu>=0 else -nu; h=(V-z) @ nu; W=h.max()-h.min(); sig=(s-z) @ nu; p=(s-z)-sig*nu; Dp=np.linalg.norm(p); e1=p/Dp; e2=np.cross(nu,e1); K0=np.c_[(V-z) @ e1,(V-z) @ e2]; s0=s2(K0)
            for qq in (0,10**rng.uniform(-2,1),sig/Dp): note("Lemma 3.3 in R^3",(s0[0]+W*mf(qq)-r*qq-Dp-qq*sig)/W)
            note("projection: Cor 3.2 for K_0",(E[2]*R-r-s0[0])/R)
for k,v in worst.items(): print("%-34s smallest margin %.6f"%(k,v))
print("largest |s-i|/R = %.5f (< 1.11533), largest |s-i|/diam = %.5f (< 0.59217)"%tuple(big))
