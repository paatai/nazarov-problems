# Curated by Paata Ivanisvili
# Paper audit 1 of paper/sidon-spectra-uniform: check of Example 9.1 and of the text after it for small primes q.
import numpy as np
from collections import Counter
def leg(a,q):
    a%=q
    if a==0: return 0
    return 1 if pow(a,(q-1)//2,q)==1 else -1
for q in (3,5,7,11,13):
    L=[(x,pow(x,-1,q)) for x in range(1,q)]
    c=Counter(((a-b)%q,(u-v)%q) for (a,u) in L for (b,v) in L if (a,u)!=(b,v))
    R=max(c.values()) if c else 0
    e=np.exp(2j*np.pi*np.arange(q)/q)
    f=np.zeros((q,q),complex)
    for x,y in L:
        for s in range(q):
            for t in range(q):
                f[s,t]+=leg(x,q)*e[(s*x+t*y)%q]
    E=np.array([[leg(s,q)*leg(t,q)==-1 for t in range(q)] for s in range(q)])
    u=np.array([[leg(s,q)*leg(t,q) for t in range(q)] for s in range(q)],float)
    uh=np.fft.fft2(u)/q**2
    print(q,'R =',R,' max|f| on E_q = %.1e'%abs(f[E]).max(),' max|f| = %.3f'%abs(f).max(),
          ' mu(E_q) = %.4f, formula %.4f'%(E.mean(),0.5*(1-1/q)**2),' q*max|u^| = %.4f'%(q*abs(uh).max()))
