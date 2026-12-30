# Curated by Paata Ivanisvili
# n = 2: check of the key lemma, K0 = random trigonometric polynomial (not a product), real zeros included.
import numpy as np
def run(p,sig,seed,D,Ny=30,Ne=25,L=5.2,Mk=1,shift=0.):
    s=p/(p-1)/2; rng=np.random.default_rng(seed); ms=[(a,b) for a in range(-Mk,Mk+1) for b in range(-Mk,Mk+1)]
    c=(rng.normal(size=len(ms))+1j*rng.normal(size=len(ms)))*np.exp(-s*sig*np.array([a*a+b*b for a,b in ms])*.5)
    y=2*np.pi*(np.arange(Ny)+.41)/Ny; R=L*np.sqrt(sig)+2*s*Mk*sig; e=np.linspace(-R,R,Ne)+.013
    Z=y[:,None]+1j*e[None,:]; g=np.exp(-e**2/2/sig)
    E={m:np.exp(1j*m*Z).ravel() for m in range(-D,D+1)}; G=np.tile(g,Ny); eta=np.tile(e,Ny)
    K0=sum(cc*np.multiply.outer(E[a],E[b]) for cc,(a,b) in zip(c,ms)); W=np.abs(K0)**(2*s)*np.multiply.outer(G,G); W/=W.sum()
    e2=np.add.outer(eta**2,eta**2); G2=e2/sig**2-2/sig; w=np.sqrt(W)/np.abs(K0)
    B=np.stack([(np.exp(-s*sig*(a*a+b*b))*np.multiply.outer(E[a],E[b])*w).ravel() for a in range(-D,D+1) for b in range(-D,D+1)],1)
    t=(.25*G2*K0*w).ravel(); B/=np.linalg.norm(B,axis=0); H=B.conj().T @ B; r=B.conj().T @ t
    x=np.linalg.lstsq(H,r,rcond=1e-12)[0]; mv=np.vdot(t,t).real-np.vdot(r,x).real
    rhs=(W*e2).sum()/(4*sig**3)-2/(8*sig**2); return mv,rhs
for p in (4.,3.):
    for sig in (.1,.3):
        for seed in (1,2,3):
            a=run(p,sig,seed,2); b=run(p,sig,seed,3); print('n=2 p',p,'sig',sig,'seed',seed,'D=2: %.4f <= %.4f'%a,' D=3: %.4f <= %.4f diff %.4f'%(b+(b[0]-b[1],)),flush=True)
