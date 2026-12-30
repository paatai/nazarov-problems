# Curated by Paata Ivanisvili
# Lemmas 6.3 and 10.9 (Monte Carlo) and the identities used in steps (a), (c) of the proof of Proposition 7.1.
import numpy as np
rng=np.random.default_rng(7)
G=2048
def fft_eval(co): return np.fft.ifft(co,axis=0)*G      # co[k,j] coefficient of e_k
# Lemma 6.3: E int | |g0|^2/(theta M) - theta Phi - (1-theta)e |^2 <= 21/(theta M)
worst=0
for t in range(25):
    N=int(rng.integers(40,400)); M=int(rng.integers(2,min(N,40)))
    fr=np.sort(rng.choice(np.arange(1,1000),N,replace=False))
    X=rng.normal(size=(N,M))+1j*rng.normal(size=(N,M)); X*=rng.pareto(rng.uniform(1,3),size=(N,1))+.05
    Q,_=np.linalg.qr(X)                                   # columns orthonormal: rows F(a), sum F F* = I
    sub=rng.random(N)<rng.uniform(.3,1); th=rng.uniform(.05,.9)
    co=np.zeros((G,M),complex); co[fr[sub]]=Q[sub]; Ph=(np.abs(fft_eval(co))**2).sum(1)/M; e=Ph.mean()
    s=0; R=60
    for r in range(R):
        z=rng.random(sub.sum())<th; c2=np.zeros((G,M),complex); c2[fr[sub][z]]=Q[sub][z]
        g=(np.abs(fft_eval(c2))**2).sum(1)/(th*M); s+=np.mean((g-th*Ph-(1-th)*e)**2)
    worst=max(worst,s/R*th*M)
print('Lemma 6.3: max of theta*M*E int =',worst,'(bound 21)')
# Lemma 10.9
worst=0
for t in range(25):
    N=int(rng.integers(40,300)); M=int(rng.integers(8,40)); fr=np.sort(rng.choice(np.arange(1,1000),N,replace=False))
    X=rng.normal(size=(N,M))+1j*rng.normal(size=(N,M)); Q,_=np.linalg.qr(X); f=Q/np.sqrt(M)*np.sqrt(rng.uniform(.5,2))
    low=rng.random(N)<.4; T=~low; kap=rng.uniform(.05,.5)
    c0=np.zeros((G,M),complex); c0[fr[low]]=f[low]; c1=np.zeros((G,M),complex); c1[fr[T]]=f[T]
    tgt=(np.abs(fft_eval(c0+c1))**2).sum(1); pT=(np.abs(f[T])**2).sum(); s=0;R=60
    for r in range(R):
        z=rng.random(T.sum())<kap; c2=c0.copy(); c2[fr[T][z]]+=f[T][z]/kap
        g=(np.abs(fft_eval(c2))**2).sum(1)-(kap**-2-1/kap)*(np.abs(f[T][z])**2).sum(); s+=np.mean((g-tgt)**2)
    worst=max(worst,s/R*kap**2*M/pT)
print('Lemma 10.9: max of kappa^2 M E int/p(T) =',worst,'(bound 84)')
# Prop 7.1 (a): rho_a - rho_a^2 identity and (c): N_{V'} = N_V1 + |g|^2/gamma^2, ||P-P'|| = max
for t in range(200):
    n=int(rng.integers(3,12)); k=int(rng.integers(1,n)); A=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]; P=A[:,:k] @ A[:,:k].conj().T
    fr=rng.choice(np.arange(0,50),n,replace=False); y=rng.random(); D=np.diag(np.exp(2j*np.pi*fr*y)); Py=D @ P @ D.conj().T
    I=np.eye(n); a=np.linalg.norm(P-Py,2); b=max(np.linalg.norm((I-Py) @ P,2),np.linalg.norm((I-P) @ Py,2)); assert abs(a-b)<1e-9
    avg=np.zeros_like(P)
    for y in np.arange(64)/64: D=np.diag(np.exp(2j*np.pi*fr*y)); avg+=D @ P @ D.conj().T/64
    assert np.allclose(avg,np.diag(np.diag(P)))
print('Prop 7.1 identities ok')
