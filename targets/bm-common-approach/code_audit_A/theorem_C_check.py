# Curated by Paata Ivanisvili
# Theorem C (hard half of BM2 implies BM1): the numerical constants N = 18, d = 3 s1, H0 = 24/s1 (evidence for the arithmetic of the proof only).
import numpy as np
s1=1.0; N=18; d=3*s1; H0=24/s1
print("density bound: (3d/N + 1/H0)(1+4/N)/s1 = %.4f  (needed < 1, claimed <= 0.7)"%((3*d/N+1/H0)*(1+4/N)/s1))
t=np.linspace(d*H0/N,1e4,10**6); print("dR >= %.1f;  min of (2t-2-log t) - t over t >= dR: %.4f (needed >= 0)"%(d*H0/N,(t-2-np.log(t)).min()))
tau=np.linspace(1e-12,1,10**6); print("Theorem D, Step 4: max of (tau+tau log(1/tau))/(2 sqrt tau) = %.4f (needed <= 1)"%((tau+tau*np.log(1/tau))/(2*np.sqrt(tau))).max())
s=np.linspace(1.5,60,10**6); print("(12.4): max of (1/(2 s^2))/(3/(pi (s^2+1))) for |s|>=1.5: %.4f (needed <= 1);  7.25 pi = %.2f (needed <= 25)"%((np.pi*(s*s+1)/(6*s*s)).max(),7.25*np.pi))
# Lemma 8.1 on random families of disjoint intervals, constants 1/2 and 40 pi
rng=np.random.default_rng(9); w1=9;w2=0
for T in range(300):
    n=rng.integers(1,200); h=10**rng.uniform(-3,2,n); g=10**rng.uniform(-4,1,n)*(rng.random(n)<.5); b=np.cumsum(h+g); x=b-h/2
    D=(x[:,None]-x[None,:])**2; S=((h[None,:]>=h[:,None])*h[None,:]**2/(D+h[None,:]**2)).sum(1); G=S<=4*np.pi
    w1=min(w1,(h[G]**2).sum()/(h**2).sum()); t=np.concatenate([x,b,rng.uniform(-10,b[-1]+10,300)]); w2=max(w2,(h[G]**2/((t[:,None]-x[G])**2+h[G]**2)).sum(1).max())
print("Lemma 8.1: smallest share of sum h^2 kept %.3f (claim >= 0.5); largest overlap sum %.2f (claim <= %.1f)"%(w1,w2,40*np.pi))
