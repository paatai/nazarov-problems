"""Floating-point sanity checks (evidence only; the proofs do not use them).
(S1) the identity  int dnu(u) oint_{S^2 cap u^perp} 1/N = 8 pi + int |grad N|^2/N^2  and int N = pi nu(S^2) for N(x)=1/2 sum nu_j |<x,v_j>|.
(S2) planar inequality per(M) per(M°) <= 2 pi int_{dM} ds/h for origin-symmetric polygons, exact polygon formulas; largest quotient
     q(M)=(per per° - 4pi^2)/(2pi int ds/h - 4pi^2), for all shapes and for shapes with inradius >= 0.57 per/(2pi).
(S3) oint (N'/N)^2 = oint (h'/h)^2.   (S4) the parallelogram bound: inradius of bodies whose sections have perimeter 2 pi, example cylinder."""
import numpy as np
rng=np.random.default_rng(1); PI=np.pi
print("(S1)")
for J in(4,7,12):
    V=rng.normal(size=(J,3)); V/=np.linalg.norm(V,axis=1)[:,None]; nu=rng.random(J)+.2
    N=lambda X:.5*np.abs(X@V.T)@nu
    n=4000; t=(np.arange(n)+.5)*2*PI/n; L=0
    for j in range(J):
        a=np.cross(V[j],[1,0,0] if abs(V[j][0])<.9 else [0,1,0]); a/=np.linalg.norm(a); b=np.cross(V[j],a); X=np.outer(np.cos(t),a)+np.outer(np.sin(t),b); L+=nu[j]*(1/N(X)).sum()*2*PI/n
    m=1200; z,w=np.polynomial.legendre.leggauss(m); ph=(np.arange(2*m)+.5)*PI/m; R=0; M1=0
    for zz,ww in zip(z,w):
        s=np.sqrt(1-zz*zz); X=np.stack([s*np.cos(ph),s*np.sin(ph),np.full_like(ph,zz)],1); G=.5*(np.sign(X@V.T)*nu)@V; NN=(G*X).sum(1); R+=ww*(((G**2).sum(1)-NN**2)/NN**2).sum()*PI/m; M1+=ww*NN.sum()*PI/m
    print(f"  {J} directions: left {L:.5f}, right {8*PI+R:.5f}; int N {M1:.5f}, pi*mass {PI*nu.sum():.5f}")
def poly(P):                                   # P: vertices of half of a symmetric convex polygon in angular order
    P=np.vstack([P,-P]); E=np.roll(P,-1,0)-P; l=np.hypot(*E.T); h=(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1))/l; D=np.stack([E[:,1],-E[:,0]],1)/(l*h)[:,None]  # dual vertices n/h
    return l.sum(),np.hypot(*(np.roll(D,-1,0)-D).T).sum(),(l/h).sum(),h.min()
def hull(P):
    from scipy.spatial import ConvexHull
    H=P[ConvexHull(P).vertices]; a=np.arctan2(H[:,1],H[:,0]); H=H[np.argsort(a)]; k=len(H)//2; return H[:k]
best=[(-1,None),(-1,None)]
for it in range(60000):
    k=rng.integers(2,12); r=np.exp(rng.normal(size=k)*rng.choice([.1,.4,1.])); a=np.sort(rng.random(k))*PI; Q=np.stack([r*np.cos(a),r*np.sin(a)*rng.choice([1,1,.5,.1,.02])],1)
    try: H=hull(np.vstack([Q,-Q]))
    except Exception: continue
    if len(H)<2: continue
    p,pd,d,hm=poly(H)
    if not np.isfinite(pd) or hm<=0 or 2*PI*d-4*PI**2<1e-9: continue
    q=(p*pd-4*PI**2)/(2*PI*d-4*PI**2); f=hm*2*PI/p
    if q>best[0][0]: best[0]=(q,f)
    if f>=.57 and q>best[1][0]: best[1]=(q,f)
print("(S2) random polygons: largest quotient (inradius/mean radius): all",best[0]," inradius>=0.57:",best[1])
x=np.linspace(0,1,4001)[:-1]; R=1; s0=np.exp(-1)                         # thin extremal shape: tangent intercept T=max(1,x/s0)
print("  thin bodies: predicted supremum e/pi =",np.e/PI)
for A in(1,1.3,1.8,3,10):
    t=(np.arange(200000)+.5)*2*PI/200000; h=np.sqrt(A*A*np.cos(t)**2+np.sin(t)**2); dh=(1-A*A)*np.sin(t)*np.cos(t)/h; N=np.sqrt(np.cos(t)**2/A**2+np.sin(t)**2); dN=(1-1/A**2)*np.sin(t)*np.cos(t)/N; me=lambda y:y.mean()
    X=me(h)*me(np.sqrt(h*h+dh*dh)/h**2); D=me((dh/h)**2); print(f"(S3) ellipse {A}: mean (h'/h)^2 {D:.6f}, mean (N'/N)^2 {me((dN/N)**2):.6f}; (mean h)(mean N)={X:.5f}={me(h)*me(N):.5f} <= 1+D={1+D:.5f}; (mean h)^2 mean h^-2={me(h)**2*me(h**-2.):.5f}")
# (S5) Lemma 1 for bodies whose perimeters are not constant: with p-=min per, p+=max per, inradius r and P(R,r)=p- (if p- > 2 pi r) the proof gives 2 sqrt2 (sqrt(R^2-r^2)+sqrt(R^2+r^2)) <= p+.
# (S6) both averages for K = polar of a zonoid: (p-/pi) int N <= 8 pi + int |grad log N|^2 <= (p+/pi) int N (left part: if all sections have h >= 0.57 per/(2 pi)).
from scipy.optimize import brentq
t=(np.arange(720)+.5)*2*PI/720; ct,st=np.cos(t),np.sin(t)
def fib(n): i=np.arange(n)+.5; z=1-i/n; a=PI*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.stack([s*np.cos(a),s*np.sin(a),z],1)
U=fib(1500); zz,ww=np.polynomial.legendre.leggauss(300); pp=(np.arange(600)+.5)*PI/300
SX=np.stack([np.outer(np.sqrt(1-zz**2),np.cos(pp)).ravel(),np.outer(np.sqrt(1-zz**2),np.sin(pp)).ravel(),np.repeat(zz,600)],1); SW=np.repeat(ww,600)*PI/300
w5=[];w6=[]
for it in range(40):
    if it<20: A=np.diag(np.exp(rng.normal(size=3)*rng.choice([.1,.25,.4]))); Nf=lambda X:np.sqrt(((X@A)**2).sum(1)); Gf=lambda X:(X@A@A)/Nf(X)[:,None]
    else:
        J=rng.integers(6,40); V=rng.normal(size=(J,3))*np.exp(rng.normal(size=3)*.2); Nf=lambda X:np.abs(X@V.T).sum(1)/J; Gf=lambda X:np.sign(X@V.T)@V/J
    per=[];thin=[]
    for u in U:
        a=np.cross(u,[1,0,0] if abs(u[0])<.9 else [0,1,0]); a/=np.linalg.norm(a); b=np.cross(u,a); X=np.outer(ct,a)+np.outer(st,b); T=np.outer(-st,a)+np.outer(ct,b); N=Nf(X); dN=(Gf(X)*T).sum(1); per.append((np.sqrt(N*N+dN*dN)/N**2).mean()*2*PI); thin.append((1/np.sqrt(N*N+dN*dN)).min()*2*PI/per[-1])
    p0,p1=min(per),max(per); G=Gf(SX); N=Nf(SX); r=(1/np.linalg.norm(G,axis=1)).min(); r=min(r,(1/np.linalg.norm(Gf(U),axis=1)).min())
    if p0>2*PI*r: R=brentq(lambda R:4*np.sqrt(R*R-r*r)+4*R*np.arcsin(r/R)-p0,r*(1+1e-12),50*p0); w5.append(p1-2*2**.5*(np.sqrt(R*R-r*r)+np.sqrt(R*R+r*r)))
    I=(SW*N).sum(); D=(SW*((G**2).sum(1)-(G*SX).sum(1)**2)/N**2).sum(); w6.append((min(thin),(8*PI+D)/(I/PI)-p0,p1-(8*PI+D)/(I/PI)))
w6=np.array(w6); ok=w6[:,0]>=.57
print(f"(S5) {len(w5)} bodies: smallest p+ - parallelogram bound = {min(w5):.4f} (>=0)")
print(f"(S6) 40 polar zonoids: min of p+ - Q = {w6[:,2].min():.5f} (>=0); min of Q - p- over the {ok.sum()} bodies with sections not thin = {w6[ok,1].min():.5f} (>=0); over all = {w6[:,1].min():.5f}; Q=(8pi+int|grad w|^2)pi/int N")
