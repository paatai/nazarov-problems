# Curated by Paata Ivanisvili
# n = 1: numerical check of the key lemma: min over K1 of Var_mu(s K1/K0 + G2/4) = <eta^2>/(4 sig^3) - 1/(8 sig^2), mu ~ |K0|^{2s} gamma_sig.
import numpy as np, sys
from scipy import integrate
def run(p,sig,M,seed,D,Ny=400,Ne=401,L=9.):
    s=p/(p-1)/2; rng=np.random.default_rng(seed); a=(rng.normal(size=2*M+1)+1j*rng.normal(size=2*M+1))*np.exp(-s*np.arange(-M,M+1)**2*sig*0.5)
    m0=np.arange(-M,M+1); m=np.arange(-D,D+1)
    y=2*np.pi*(np.arange(Ny)+.37)/Ny
    # eta grid: shifted weight centres up to 2 s M sig ; use fine trapezoid
    R=np.sqrt(sig)*L+2*s*D*sig; eta=np.linspace(-R,R,Ne)+1e-4
    g=np.exp(-eta**2/2/sig)
    Yg,Eg=np.meshgrid(y,eta,indexing='ij'); Z=Yg+1j*Eg
    K0=sum(c*np.exp(1j*k*Z) for c,k in zip(a,m0)); W=np.abs(K0)**(2*s)*g[None,:]; W/=W.sum()
    G2=Eg**2/sig**2-1/sig; w=W/np.abs(K0)**2            # weight for K1
    sc=np.exp(-s*m**2*sig)
    B=np.stack([c*np.exp(1j*k*Z)*np.sqrt(w) for c,k in zip(sc,m)],-1).reshape(-1,len(m))
    t=(0.25*G2*K0*np.sqrt(w)).reshape(-1)
    q,r=np.linalg.qr(B/np.linalg.norm(B,axis=0)); res=t-q @ (q.conj().T @ t); d2=np.vdot(res,res).real
    me=(W*Eg**2).sum(); rhs=me/(4*sig**3)-1/(8*sig**2)
    # number of zeros of K0 in |eta|<2 sqrt(sig)
    zz=np.roots(a[::-1]); im=-np.log(np.abs(zz)); nz=(np.abs(im)<2*np.sqrt(sig)).sum()
    return d2,rhs,nz
for p in (4.,3.,12.):
    for sig in (.05,.2,.6):
        for seed in (1,2):
            print(p,sig,seed,*['D=%d: min Var %.5f rhs %.5f diff %.5f;'%((D,)+run(p,sig,3,seed,D)[:2]+(run(p,sig,3,seed,D)[0]-run(p,sig,3,seed,D)[1],)) for D in (4,6,9)],'zeros',run(p,sig,3,seed,4)[2],flush=True)
