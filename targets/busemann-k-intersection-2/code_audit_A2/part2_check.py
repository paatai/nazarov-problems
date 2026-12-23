"""Audit check of part 2 (bodies of revolution / zonal functions; independent of the author's code).
(1) exact second variation of log R at f=1; (2) Proposition 4: sup of log R(1+h)/D over h orthogonal to H_0+H_2, h small in L^p but not in L^infty;
(3) spikes for which I_kK exists (T_k f>0) although the body is far from every ellipsoid in the Banach-Mazur distance;
(4) Corollary D: star bodies with small (L_K/L_B)^2-1: V_k ratio and |K triangle B|^2 against (L_K/L_B)^2-1 in isotropic position."""
import numpy as np
from scipy.special import gammaln,roots_gegenbauer
rng=np.random.default_rng(3)
class Z:
    def __init__(s,n,k,J=400,Q=1300):
        s.n,s.k,s.p,s.q=n,k,n/(n-k),n/k; a=(n-2)/2; s.t,w=roots_gegenbauer(Q,a); s.w=w/w.sum(); s.th=np.arccos(abs(s.t))
        # orthonormal polynomials (three-term recurrence of the Gegenbauer weight), even degrees only
        N=2*J; b=np.sqrt(np.arange(1,N+1)*(np.arange(1,N+1)+2*a-1)/(4*(np.arange(1,N+1)+a)*(np.arange(1,N+1)+a-1))) if a!=.5 or True else None
        P=[np.ones(Q)]; P.append(s.t*P[0]/b[0])
        for m in range(1,N-1): P.append((s.t*P[m]-b[m-1]*P[m-1])/b[m])
        s.Y=np.array(P[0:N:2]); j=np.arange(J)
        s.m=(-1.)**j*np.exp(gammaln(j+k/2)+gammaln((n-k)/2)-gammaln(j+(n-k)/2)-gammaln(k/2))
        s.err=abs((s.Y[:60]*s.w)@s.Y[:60].T-np.eye(60)).max()
    def mean(s,f): return (s.w*f).sum()
    def lam(s,f): return ((s.Y*s.w@f)*s.m)@s.Y
    def logR(s,f): return np.log(s.mean(abs(s.lam(f))**s.q))/s.q-np.log(s.mean(abs(f)**s.p))/s.p
    def orth(s,h): c=(s.Y[:2]*s.w)@h; return h-c@s.Y[:2]
bump=lambda x:np.where(abs(x)<1,np.exp(1-1/np.maximum(1-x*x,1e-12)),0.)
for n,k in((5,2),(7,2),(8,3),(5,.7)):
    s=Z(n,k); p,q=s.p,s.q
    c=rng.normal(size=5); h=c@s.Y[2:7]; e=1e-3
    num=(s.logR(1+e*h)+s.logR(1-e*h))/2/e**2; ex=-(p-1)/2*sum((1-(s.m[j]/s.m[1])**2)*c[j-2]**2 for j in range(2,7)); h2=s.Y[1]; z=(s.logR(1+e*h2)+s.logR(1-e*h2))/2/e**2
    print(f"(n,k)=({n},{k}) orthonormality {s.err:.1e} | (1) second variation: numerical {num:.6f} exact {ex:.6f}; in H_2: {z:.1e}",flush=True)
    worst=-9;tau=.5;mx=0
    for _ in range(300):
        h=0
        for _ in range(rng.integers(1,4)):
            r=10**rng.uniform(-1.5,0); c0=rng.choice([0,rng.uniform(0,np.pi/2)]); h=h+rng.choice([-1,1])*bump((s.th-c0)/r)*10**rng.uniform(-1,2)
        h=s.orth(h); h*=10**rng.uniform(-3,-.7)/s.mean(abs(h)**p)**(1/p); D=s.mean(np.where(abs(h)<=tau,h*h,abs(h)**p)); mx=max(mx,abs(h).max()); worst=max(worst,s.logR(1+h)/D)
    print(f"    (2) 300 random h, 1e-3<||h||_p<0.2, max|h| up to {mx:.0f}: largest log R(1+h)/D = {worst:.3f} (must be <0)",flush=True)
    if k==int(k):
        for r in(.3,.15,.08):
            M=10*r**-(n-1-k); g=bump(s.th/r)
            for _ in range(60):
                f=1+M*g; T=s.lam(f)
                if T.min()>.05: break
                M*=.8
            vol=s.mean(f**p-1); print(f"    (3) spike of angular radius {r}: f=1+{M:.1f} bump, rho_max={f.max()**(1/(n-k)):.2f}, min T_k f/T_k1={T.min():.3f}>0, relative volume of the spike {vol:.2e}, q log R={q*s.logR(f):.3e}<0",flush=True)
    w=0;v=-9
    for _ in range(300):
        rho=np.exp(sum(10**rng.uniform(-3,-.6)*rng.normal()*np.cos(2*i*np.arccos(s.t)) for i in range(1,5)))+bump(s.th/10**rng.uniform(-1.3,0))*10**rng.uniform(-3,0)
        # isotropic position: x_1 -> u x_1, others -> u^{-1/(n-1)}
        S1=s.mean(rho**(n+2)*s.t**2); S2=s.mean(rho**(n+2)*(1-s.t**2))/(n-1); V=s.mean(rho**n); L2=(S1*S2**(n-1))**(1/n)*V**(-1-2/n)*n    # (L_K/L_B)^2
        u=(S2/S1)**((n-1)/(2*n)); a,bb=u,u**(-1/(n-1))
        # radial function of the image body as a function of the ORIGINAL direction t: |A theta| rho(theta), measure element |A theta|^{-n}
        A=np.sqrt(a*a*s.t**2+bb*bb*(1-s.t**2)); R=V**(1/n); symdiff=s.mean(abs((A*rho)**n-R**n)*A**-n)/V
        x=L2-1; w=max(w,symdiff**2/x); v=max(v,s.logR(rho**(n-k)))
    print(f"    (4) 300 star bodies: max (|K tri B|/|K|)^2/((L_K/L_B)^2-1) = {w:.3f}; max log R = {v:.2e} (<0)",flush=True)
