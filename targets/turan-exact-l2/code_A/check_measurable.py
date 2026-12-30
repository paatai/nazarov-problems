# Curated by Paata Ivanisvili
# Sanity checks (not part of the proofs) for Section 7 of targets/turan-exact-l2/constructor_A.md
# phi_n(delta,T)=1/kappa_n(T-delta,T).  (1) d -> phi_n(d,1) convex; (2) (X) for polynomials; (3) (X) for n=2; (4) search for n=3
import numpy as np
from numpy.polynomial.legendre import legvander
rng=np.random.default_rng(3)
def phi(n,d,T=1.0):
    d=np.asarray(d,float); R=2*T/d-1
    P=legvander(np.atleast_1d(R),n-1); return (d/np.sum((2*np.arange(n)+1)*P**2,axis=1)).reshape(d.shape)
for n in (2,3,5,9):
    d=np.linspace(0.02,1,4001); f=phi(n,d); print('n',n,'min second difference of phi (relative)',np.min(np.diff(f,2)/f[1:-1]))
M=3000; t=(np.arange(M)+0.5)/M
def randE(m,delta):
    k=int(round(delta*M)); per=rng.uniform(0.05,1.5); g=np.cos(2*np.pi*(t/per+rng.uniform()))+rng.normal()*t+0.3*np.cos(2*np.pi*(t/rng.uniform(0.02,0.4)+rng.uniform()))
    w=np.zeros(M); w[np.argsort(g)[:k]]=1; return w,k/M
def K(B,b0,w):
    G=(B.conj().T*w) @ B/M; return (b0 @ np.linalg.solve(G,b0.conj())).real
worst={}
for tr in range(3000):
    w,d=randE(M,rng.choice([0.1,0.3,0.6,0.9]))
    for n in (2,3,4):
        B=legvander(2*t-1,n-1); b0=legvander(np.array([-1.0]),n-1)[0]
        r=K(B,b0,w)*phi(n,d); worst['pol',n]=max(worst.get(('pol',n),0),float(r))
    for n in (2,3):
        lam=np.sort(rng.uniform(0,1,size=n))*rng.choice([1,3,8,20,40]); 
        if min(np.diff(lam))<0.1: continue
        A=np.exp(1j*np.outer(np.r_[0,t],lam)); Q,Rm=np.linalg.qr(A[1:]/np.sqrt(M)); B=Q*np.sqrt(M); b0=np.linalg.solve(Rm.T,A[0])
        # improve E by the alternating step
        for it in range(15):
            G=(B.conj().T*w) @ B/M; x=np.linalg.solve(G,b0.conj()); p=abs(B @ x)**2
            r=(b0 @ x).real*phi(n,d); worst['exp',n]=max(worst.get(('exp',n),0),float(r))
            w=np.zeros(M); w[np.argsort(p)[:int(round(d*M))]]=1
for k in sorted(worst): print(k,'max of K_E(0,0)*phi =',round(worst[k],5))
