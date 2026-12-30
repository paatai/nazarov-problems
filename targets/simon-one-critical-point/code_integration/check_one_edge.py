# Curated by Paata Ivanisvili
# Integrator's check of Proposition 11.2, Step 1: x_j = eta cos(mu j) moves the lower edge of J_x to -2-d with d ~ eta^2 mu^2/32,
# and a finite piece has about (length)*eta*mu*const eigenvalues below -2-delta/3, delta = eta^2 theta^2/(8 mu^2), theta = 1-cos mu.
import numpy as np
for P in (16,32,64):
    mu=2*np.pi/P
    for eta in (0.2,0.05):
        n=P//2; j=np.arange(P); x=eta*np.cos(mu*j); p=1+x[0::2]/2; q=x[1::2]     # sites 0..n-1, p_n couples n-1 and n
        T=np.diag(-q)                                                        # T = -(-1)^n J (-1)^n : diagonal -q, off-diagonal p
        for i in range(n): T[i,(i-1)%n]+=p[i]; T[(i-1)%n,i]+=p[i]
        d=np.linalg.eigvalsh(T)[-1]-2; th=1-np.cos(mu); de=eta**2*th**2/(8*mu**2)
        print(f"P={P:3d} eta={eta}: edge shift d={d:.4e}  d/(eta^2 mu^2/32)={d/(eta**2*mu**2/32):.4f}  delta/(eta^2 mu^2/32)={de/(eta**2*mu**2/32):.4f}")
from scipy.linalg import eigh_tridiagonal
mu=2*np.pi/32; eta=0.3; th=1-np.cos(mu); de=eta**2*th**2/(8*mu**2)
for Lam in (4000,8000,16000):
    x=np.zeros(2*Lam+2); x[:2*Lam]=eta*np.cos(mu*np.arange(2*Lam)); p=1+x[2::2]/2; q=x[1::2]
    ev=eigh_tridiagonal(q,p[:len(q)-1],select='v',select_range=(-5,-2-de/3),eigvals_only=True)
    print(f"Lambda={Lam}: eigenvalues below -2-delta/3: {len(ev)}, divided by Lambda*eta*mu: {len(ev)/(Lam*eta*mu):.4f}")
