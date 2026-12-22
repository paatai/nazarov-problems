# Curated by Paata Ivanisvili
# Test of Proposition 11 of constructor_A3.md (N121) without the reduction of its Section 6: V(chi1,chi2) on a grid of all allowed (s,tau,chi2,chi1),
# and a random search over convex polygons M with condition (C).  No proof uses this file.
import numpy as np, sys
from scipy.optimize import brentq
from scipy.integrate import quad
def const(d):
    n=d-1
    f=lambda h: quad(lambda a: np.cos(a)**(d-2)*(np.cos(a)-h),0,np.arccos(h),epsabs=1e-15,epsrel=1e-13)[0]*n*d-h**d
    h=brentq(f,1-0.95/d,1-1e-9,xtol=1e-15); S=np.sqrt(1-h*h); kap=(1/n-h**n*(1-S)/d)/(1-h)
    return h,d*h/(d+1),d*(1-h),kap
def grid(d,ns=161,nt=60,nc=700):
    h,g,eps,kap=const(d); n=d-1; best=(-9,)
    chi=np.linspace(1e-4,np.pi-1e-4,nc); dc=chi[1]-chi[0]; sn,co=np.sin(chi),np.cos(chi)
    for s in np.r_[np.linspace(-eps*0.999,1/np.sqrt(kap)*0.999,ns),np.linspace(-0.03,0.03,41)]:
        c=np.sqrt(1-s*s)
        for tau in np.r_[np.linspace(0.02,1,nt)*c,c*(1-1e-3),c*(1-1e-4)]:
            l=s*co+tau*sn; ok=(l>=h)&((1-kap*s*s)*co>=kap*s*tau*sn)          # allowed end directions chi2
            if not ok.any(): continue
            f=sn**(d-2)*(l-h); F=np.r_[0,np.cumsum((f[1:]+f[:-1])/2)*dc]; T=sn**n*((s/n+l)/d-h/n)
            # V = F(chi2)-F(chi1)+T(chi1), chi1<=chi2
            A=np.maximum.accumulate(T-F); V=(F+A)[ok]; norm=1/(n*d)
            m=V.max()/norm
            if m>best[0]: best=(m,s,tau,chi[ok][V.argmax()])
    return best,(h,g,eps,kap)
def poly_search(d,trials,steps,seed):
    rng=np.random.default_rng(seed); h,g,eps,kap=const(d); n=d-1; worst=(-9,)
    from numpy.polynomial.legendre import leggauss
    X,W=leggauss(12)
    def Phi(poly,s,tau): # polygon, vertices in counterclockwise order starting at 0,(1,0),...; fan of triangles from 0, exact by Gauss in polar form
        tot=vol=0.0; P=np.array(poly)
        for a,b in zip(P[1:-1],P[2:]):
            t=(X+1)/2; w=W/2; q=np.outer(1-t,a)+np.outer(t,b); cr=a[0]*b[1]-a[1]*b[0]  # point on the edge; cone from 0
            lq=q@np.array([s,tau]); y=np.maximum(q[:,1],0); tot+=cr*np.sum(w*y**(d-2)*(lq/(d+1)-g/d)); vol+=cr*np.sum(w*y**(d-2)/d)
        return tot,vol
    def hullpoly(pts):
        from scipy.spatial import ConvexHull
        H=ConvexHull(np.vstack([[0,0],[1,0],pts])); v=list(H.vertices); 
        if 0 not in v or 1 not in v: return None
        i=v.index(0); v=v[i:]+v[:i]; A=np.vstack([[0,0],[1,0],pts])
        return [A[k] for k in v] if v[1]==1 else None
    for t in range(trials):
        s=rng.uniform(-eps,1/np.sqrt(kap)) if rng.random()<0.6 else rng.normal()*0.05; tau=np.sqrt(1-s*s)*(1-rng.random()**2*rng.choice([0.02,0.3,0.8])); 
        if s<=-eps or s>=1/np.sqrt(kap): continue
        def feas(ch):
            cc=np.linspace(1e-3,ch,200); l=s*np.cos(cc)+tau*np.sin(cc); return not np.any((l>=h)&((1-kap*s*s)*np.cos(cc)<kap*s*tau*np.sin(cc)-1e-12))
        k=rng.integers(2,9); ang=rng.uniform(0.2,np.pi-0.1,k); rad=rng.uniform(0.6,1,k)**0.3; best=None; sig=0.2
        for it in range(steps):
            a2=np.clip(ang+sig*rng.normal(size=k),0.01,np.pi-0.01); r2=np.clip(rad+sig*rng.normal(size=k),0.05,1)
            if not feas(a2.max()): continue
            pts=np.c_[r2*np.cos(a2),r2*np.sin(a2)]
            try: P=hullpoly(pts)
            except Exception: continue
            if P is None: continue
            f,v=Phi(P,s,tau); val=f/v*d
            if best is None or val>best: best=val; ang,rad=a2,r2; sig=min(sig*1.3,0.5)
            else: sig=max(sig*0.97,1e-3)
        if best is not None and best>worst[0]: worst=(best,s,tau,k)
    return worst
if __name__=='__main__':
    for d in (3,4,5,10,40,200):
        b,c=grid(d); print('d',d,'grid: max of (n d) V = %.5f at s=%.4f tau=%.4f chi2=%.4f'%b,'(limit 0 at s=0, tau=1)',flush=True)
    for d in (3,4,8):
        print('d',d,'polygons: largest (mean of l - gamma) d = %.5f at s=%.4f tau=%.4f, %d free vertices'%poly_search(d,60,500,d),flush=True)
