# Curated by Paata Ivanisvili
# Lemma 11: test of inequalities (1) E X >= iota/4 and (2) E||psi||^2 <= 4 for polynomials with high peaks (T = 1024/(theta^2 iota)).
import numpy as np
rng=np.random.default_rng(3)
def test(S,c,theta,G,reps=12):
    sig=len(S); f=np.zeros(G,complex); f[S%G]=c; P=np.fft.ifft(f)*G; a=np.abs(P)**2
    # find iota with I_P(T)>=iota for T=1024/(theta^2 iota)
    for iota in np.linspace(0.95,0.05,91):
        T=1024/(theta**2*iota)
        I=a[a>=T*sig].sum()/G/sig
        if I>iota and T<=sig: break
    else: return None
    X=0;Y=0
    for r in range(reps):
        z=rng.random(sig)<theta
        f=np.zeros(G,complex); f[S%G]=c*z/theta; P0=np.fft.ifft(f)*G
        g=np.abs(P0)**2>=T*sig/4
        X+=np.sum((P*np.conj(P0)).real[g])/G/sig; Y+=np.sum(np.abs(P0[g])**2)/G/sig
    return dict(iota=round(iota,3),T=round(T),I=round(I,3),EX=round(X/reps,3),need=round(iota/4,3),Epsi2=round(Y/reps,3))
G=2**20
for sig in (100000,250000):
    for th in (0.5,0.2):
        S=np.arange(sig); print("Dirichlet",sig,th,test(S,np.ones(sig),th,G))
        S=np.concatenate([np.arange(sig//2),rng.choice(np.arange(sig//2,G//2),sig//2,replace=False)]); print("half interval+half random",sig,th,test(S,np.ones(sig),th,G))
        c=np.exp(1j*np.pi*0.3*rng.normal(size=sig)); print("noisy Dirichlet",sig,th,test(np.arange(sig),c,th,G))
