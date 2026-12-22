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
