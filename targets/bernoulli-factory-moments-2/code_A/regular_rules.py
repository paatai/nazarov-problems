# Curated by Paata Ivanisvili
# Smallest constants in (R2) (windows |theta|<=n^(-1/2)) and in (3.2) for 15 adversarial rules, beta=0,1,2, 11 dyadic scales.
# Exact dynamic programming in floating point, control only. (For k=n, (3.2) is (R2) for windows of double size, so its constant is about the square of the first one.)
# alive fraction s_n(k) given k heads in n tosses; at dyadic times multiply by keep(n,k) in [0,1]
import numpy as np, sys
from math import lgamma
rng=np.random.default_rng(7)
J=10; Nm=2**J; dy=[2**j for j in range(J+1)]
lg=np.array([lgamma(i+1) for i in range(Nm+1)])
def binmat(n,P):
    k=np.arange(n+1); L=lg[n]-lg[k]-lg[n-k]
    with np.errstate(divide='ignore',invalid='ignore'):
        A=L+np.where(k>0,k*np.log(P)[:,None],0)+np.where(n-k>0,(n-k)*np.log1p(-P)[:,None],0)
    return np.exp(A)
def survival(keep):
    s=np.ones(1); out={}
    for n in range(1,Nm+1):
        k=np.arange(n+1); t=np.zeros(n+1); t[:n]+=(n-k[:n])*s; t[1:]+=k[1:]*s; s=t/n
        if n in dyset: s=s*keep(n,k); out[n]=s.copy()
    return out
dyset=set(dy)
th=np.linspace(0,np.pi/4,241)[1:]; P=np.sin(th)**2          # p in (0,1/2]
P=np.concatenate([[1e-7,1e-6,1e-5,1e-4],P]); P=np.unique(P); TH=np.arcsin(np.sqrt(P)); V=P*(1-P)
B={n:binmat(n,P) for n in dy}
def D(p,y): return p*np.log(p/y)+(1-p)*np.log((1-p)/(1-y))
def test(name,keep,beta,gam):
    al=survival(keep); R={n:B[n]@al[n] for n in dy}
    # rescale to satisfy (3.1) with constant 1
    C0=max(max((R[n]*n**beta)[n*V<=1].max() if (n*V<=1).any() else 0 for n in dy),1e-300)
    def mix(F):
        return {n:(1-2**-gam)*(sum(2**(-gam*i)*F[n>>i] for i in range(dy.index(n)+1))+2.0**(-gam*(dy.index(n)+1))/(1-2**-gam)) for n in dy}
    R={n:np.minimum(R[n]/max(C0,1),1) for n in dy}
    Q={n:((1-P)**n+(P**n if n>0 else 0))*n**(-beta) for n in dy}
    rho=mix(R); mu=mix(Q); M={n:.5*(rho[n]+mu[n]) for n in dy}
    c32=0;c34=0
    sig=np.abs(TH[:,None]-TH[None,:])
    DD=D(P[:,None],P[None,:])   # DD[p,y]
    for n in dy:
        near=sig<=1.0/np.sqrt(n); r=(M[n][None,:]/M[n][:,None])*near; c32=max(c32,r.max())
    for a,k in enumerate(dy):
        near=sig<=2/np.sqrt(k)
        for n in dy[a:]:
            # smallest C with M_k(y) <= C M_n(p) + e^{C(1+nD)} (M_k(y)-M_n(y))
            Mk=M[k][None,:]; Mn=M[n][None,:]; Mp=M[n][:,None]; lo=np.full_like(sig,1e-2); hi=np.full_like(sig,1e7)
            for _ in range(30):
                c=np.sqrt(lo*hi); ok=Mk<=c*Mp+np.exp(np.minimum(c*(1+n*DD),600))*np.maximum(Mk-Mn,0)
                hi=np.where(ok,c,hi); lo=np.where(ok,lo,c)
            c34=max(c34,(hi*near).max())
    print("%-34s beta %.1f gamma %.1f  (R2) const %.2f   (3.2) const %.2f"%(name,beta,gam,c32,c34),flush=True)
for beta,gam in ((0,2.),(1.,3.),(2.,3.)):
    test("never stop",lambda n,k:np.ones(len(k)),beta,gam)
    test("alive only if k>=1 (n>=2)",lambda n,k:(k>=1)*1.0 if n>=2 else np.ones(len(k)),beta,gam)
    test("alive only if k in {1,2}",lambda n,k:((k>=1)&(k<=2))*1.0 if n>=2 else np.ones(len(k)),beta,gam)
    test("alive only if k=2 at n=1024",lambda n,k:(k==2)*1.0 if n==1024 else np.ones(len(k)),beta,gam)
    test("tube at .2, width 1",lambda n,k:(abs(np.arcsin(np.sqrt(k/n))-.4636)<=1/np.sqrt(n))*1.0,beta,gam)
    test("tube at .2, width 2",lambda n,k:(abs(np.arcsin(np.sqrt(k/n))-.4636)<=2/np.sqrt(n))*1.0,beta,gam)
    test("tube at .01, width 1.5",lambda n,k:(abs(np.arcsin(np.sqrt(k/n))-.1)<=1.5/np.sqrt(n))*1.0,beta,gam)
    test("kill inside tube .05 (w 1)",lambda n,k:1-(abs(np.arcsin(np.sqrt(k/n))-.2255)<=1/np.sqrt(n))*1.0*(n>=16),beta,gam)
    test("kill left of .1",lambda n,k:(k/n>=.1)*1.0 if n>=32 else np.ones(len(k)),beta,gam)
    test("kill right of .1",lambda n,k:(k/n<=.1)*1.0 if n>=32 else np.ones(len(k)),beta,gam)
    test("sudden stop at 256 except .3",lambda n,k:(abs(k/n-.3)<=.01)*1.0 if n==256 else np.ones(len(k)),beta,gam)
    for t in range(4):
        W={n:(rng.random(n+1)<.5)*1.0 for n in dy}; test("random kill %d"%t,lambda n,k:W[n] if n>=4 else np.ones(len(k)),beta,gam)
