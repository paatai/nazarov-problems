# Curated by Paata Ivanisvili
# Attempts to violate Theorem 7 (floating point, evidence only).
# (1) For the planar sets M(a1,a2) (all of them, any tilt): |G| < c_d, where G is the centroid with the weight y^{d-2}.  By (2.1) and Lemma E these sets are the worst case.
# (2) Random planar convex sets I c M c D_+: Phi(M) <= max over M(a1,a2) (Lemma E).
# (3) Direct maximization of |g-o|/R over polytopes in R^3 and R^4 that contain two antipodal points.
import numpy as np
from scipy.spatial import ConvexHull, Delaunay
from scipy.optimize import minimize, brentq
from scipy.integrate import quad
def cd(d):
    n=d-1; f=lambda h: n*d*quad(lambda a:np.cos(a)**(d-2)*(np.cos(a)-h),0,np.arccos(h),epsabs=1e-15,epsrel=1e-13)[0]-h**d
    h=brentq(f,1-1.0/d,1-1e-9,xtol=1e-15); return d*h/(d+1),h
def moments(d,poly):   # polygon (counterclockwise) in y>=0: int y^{d-2}, int x y^{d-2}, int y^{d-1} by Green's formula edge by edge, exact Gauss quadrature
    P=np.asarray(poly); Qq=np.roll(P,-1,axis=0); m=d//2+2; t,w=np.polynomial.legendre.leggauss(m); t=(t+1)/2; w=w/2
    x=P[:,0,None]+(Qq-P)[:,0,None]*t; y=np.maximum(P[:,1,None]+(Qq-P)[:,1,None]*t,0); dx=(Qq-P)[:,0,None]; dy=(Qq-P)[:,1,None]
    m0=(x*y**(d-2)*dy*w).sum(); mx=(x*x/2*y**(d-2)*dy*w).sum(); my=(x*y**(d-1)*dy*w).sum(); return m0,mx,my
def M(a1,a2,N=1500): a=np.linspace(a1,-a2,N); return np.vstack([[[-1,0],[1,0]],np.c_[np.sin(a),np.cos(a)]])
rng=np.random.default_rng(7)
if __name__=="__main__":
    for d in (3,4,5,8,20,100):
        g,h=cd(d); a0=np.arccos(h); best=(0,)
        lim=min(np.pi/2-1e-3,6*a0)
        for a1 in np.linspace(-lim,lim,60):
            for a2 in np.linspace(-lim,lim,60):
                if a1+a2<=1e-6: continue
                m0,mx,my=moments(d,M(a1,a2,300)); r=np.hypot(mx,my)/m0
                if r>best[0]: best=(r,a1,a2)
        r=minimize(lambda z:(lambda m:-np.hypot(m[1],m[2])/m[0])(moments(d,M(z[0],z[1]))) if z[0]+z[1]>1e-3 and max(abs(z))<np.pi/2 else 0,best[1:],method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-14,maxiter=4000))
        print("(1) d=%3d  c_d=%.9f  max |G| over M(a1,a2): %.9f at (a1,a2)=(%.5f,%.5f), a_0=%.5f"%(d,g,-r.fun,r.x[0],r.x[1],a0))
        # the best value for a prescribed tilt s=<p,v>, v the direction of G: must decrease with s
        out=[]
        for sg in (0.05,0.2,0.5,0.9):
            s=sg*d*(1-h); c=np.sqrt(1-s*s)
            def val(z):
                if z[0]+z[1]<=1e-3 or max(abs(z))>=np.pi/2: return 0
                m=moments(d,M(z[0],z[1])); return -(s*m[1]+c*m[2])/m[0]
            q=minimize(val,(a0+np.arcsin(s),a0-np.arcsin(s)),method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-14,maxiter=4000)); out.append("%.2f: %.6f"%(sg,(-q.fun-g)))
        print("      max <G,v> - c_d for the tilt sigma =",out)
    # (2)
    for d in (3,5):
        g,h=cd(d); eps=d*(1-h); worst=-1
        for it in range(20000):
            sg=rng.uniform(0.02,0.999); s=sg*eps; c=np.sqrt(1-s*s); k=rng.integers(1,7); r=np.sqrt(rng.uniform(0.2,1,k)); a=rng.normal(rng.uniform(-.3,.9),rng.uniform(.05,.7),k); a=np.clip(a,-1.5,1.5)
            pts=np.vstack([[[-1,0],[1,0]],np.c_[r*np.sin(a),r*np.cos(a)]]); H=pts[ConvexHull(pts).vertices]; m0,mx,my=moments(d,H); worst=max(worst,(s*mx+c*my-g*m0)/m0)
        print("(2) d=%d: 20000 random planar sets, max of Phi(M)/int y^{d-2} = %.5f (must be < 0)"%(d,worst))
    # (3)
    def centroid(P):
        T=Delaunay(P); S=P[T.simplices]; v=np.abs(np.linalg.det(S[:,1:]-S[:,:1])); return (S.mean(1)*v[:,None]).sum(0)/v.sum()
    for d,K,trials,steps in ((3,14,14,2500),(4,14,6,1500)):
        g,h=cd(d); rec=0; e=np.zeros(d); e[0]=1
        for tr in range(trials):
            # start: thin wedge around a tilted half-plane with random perturbation
            ph=rng.uniform(-.5,.5); wd=rng.uniform(.05,.5); A=rng.normal(ph,.7*np.arccos(h),K); Z=np.c_[np.sin(A),np.cos(A),rng.normal(0,wd,(K,d-2))]; Z/=np.maximum(1,np.linalg.norm(Z,axis=1))[:,None]
            def f(Z):
                try: return np.linalg.norm(centroid(np.vstack([e,-e,Z])))
                except Exception: return 0
            cur=f(Z); st=.1
            for it in range(steps):
                Y=Z.copy(); i=rng.integers(K); Y[i]+=rng.normal(0,st,d); nr=np.linalg.norm(Y[i]); Y[i]/=max(1,nr); v=f(Y)
                if v>cur: Z,cur=Y,v; st*=1.05
                else: st=max(1e-3,st*.995)
            rec=max(rec,cur)
        print("(3) d=%d: c_d=%.6f, largest |g-o|/R found with two antipodal points: %.6f"%(d,g,rec))
