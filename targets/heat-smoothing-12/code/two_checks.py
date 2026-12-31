# Curated by Paata Ivanisvili
# Checks for the short proof of the rate d/(log d)^2, every p>2 (cube). l(b,T) = -E_m log( P_{T-b}|P_b f|^2 / |f1|^2 ), m=|f1|^p, f1=P_{T0}f.
# (1) for fixed T: l concave in x=-log z, z=e^{-2b}-e^{-2T};  (2) l(b,T')-l(b,T) <= (T'-T) J(m), J(m)=E sqrt(m)N sqrt(m) (m normalised);  (3) l >= 2 log(||f1||_p/||P_b f||_p)
import numpy as np
rng=np.random.default_rng(0)
def setup(n):
    N=2**n; pop=np.array([bin(a).count('1') for a in range(N)]); H=np.array([[(-1)**bin(a&b).count('1') for a in range(N)] for b in range(N)],float); return N,pop,H
w1=w2=w3=-9
for trial in range(3000):
    n=rng.integers(1,6); N,pop,H=setup(n); p=rng.choice([2.5,3,4,5,8,12.]); 
    c=(rng.normal(size=N)+1j*rng.normal(size=N)*rng.integers(0,2))*np.exp(rng.normal(size=N)*rng.uniform(0,3)); c[pop<rng.integers(0,n+1)]=0
    if np.abs(c).max()==0: continue
    P=lambda t,g:H @ (np.exp(-t*pop)*(H @ g/N)); f=H @ c; T0=rng.uniform(.001,.5); f1=P(T0,f); m=np.abs(f1)**p; 
    if m.max()==0: continue
    m/=m.mean(); sq=np.sqrt(m); J=np.mean(sq*(H @ (pop*(H @ sq/N))))
    keep=m>1e-12*m.max()
    def l(b,T):
        R=np.real(P(T-b,np.abs(P(b,f))**2)); return -np.sum((m*np.log(np.maximum(R,1e-300)/np.maximum(np.abs(f1)**2,1e-300)))[keep])/N
    T=rng.uniform(.05,2); bs=np.sort(rng.uniform(0,.98*T,3)); x=[-np.log(np.exp(-2*b)-np.exp(-2*T)) for b in bs]; L=[l(b,T) for b in bs]
    lam=(x[1]-x[0])/(x[2]-x[0]); w1=max(w1,(1-lam)*L[0]+lam*L[2]-L[1])
    T2=T+rng.uniform(.01,1); w2=max(w2,l(bs[1],T2)-L[1]-(T2-T)*J)
    nr=lambda g:np.mean(np.abs(g)**p)**(1/p); w3=max(w3,2*np.log(nr(f1)/nr(P(bs[1],f)))-L[1])
print('3000 random f: max violation (1) %.1e (2) %.1e (3) %.1e  (all should be <= 0 up to rounding)'%(w1,w2,w3))
