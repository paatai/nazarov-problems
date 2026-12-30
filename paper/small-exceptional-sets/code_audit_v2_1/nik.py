# Curated by Paata Ivanisvili
# Paper audit 1: sup_I|P|^q <= (pi n/2)^s int_I|P|^q, s = max(2,q) (used in the optional item O1); random sums and Legendre-type polynomials (limits of sums in E_n).
import numpy as np
X,W=np.polynomial.legendre.leggauss(400); t=(X+1)/2; w=W/2; g=np.linspace(0,1,2001); rng=np.random.default_rng(2)
worst={}
for q in (.5,1,2,3,6):
    s=max(2,q); m=0
    for tr in range(1500):
        n=int(rng.integers(1,9)); om=rng.normal(size=n)*rng.choice([.3,3,20]); c=rng.normal(size=n)+1j*rng.normal(size=n)
        f=lambda y: np.abs(np.exp(1j*np.outer(y,om)) @ c)
        m=max(m,f(g).max()**q/((np.pi*n/2)**s*(w*f(t)**q).sum()))
    for n in range(1,30):       # kernel of the evaluation at 1 on polynomials of degree < n
        c=(2*np.arange(n)+1.); f=lambda y: np.abs(np.polynomial.legendre.legval(2*y-1,c)); m=max(m,f(np.array([1.]))[0]**q/((np.pi*n/2)**s*(w*f(t)**q).sum()))
    worst[q]=m
print({k:round(v,4) for k,v in worst.items()},'(must be <= 1)')
