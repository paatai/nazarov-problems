# Theorem 4(a) against the bound for nodal domains (Pleijel's method): the quotient of the leading constants is j*omega_d/|S^d|, j = j_{d/2-1,1}
from mpmath import mp, mpf, besseljzero, gamma, pi, sqrt
mp.dps=30
def q(d): return besseljzero(mpf(d)/2-1,1)*gamma(mpf(d+1)/2)/(2*sqrt(pi)*gamma(mpf(d)/2+1))
for d in list(range(2,17))+[20,40,100]: print(d,mp.nstr(q(d),8),'components better' if q(d)<1 else 'domains better')
# lower bound for the quotient: j_{nu,1} > nu and Gamma(x+1/2)/Gamma(x+1) >= (x+1/2)^(-1/2) for x=d/2 (log-convexity of Gamma)
print('lower bound (d/2-1)/(2 sqrt(pi) sqrt(d/2+1/2)) > 1 from d =',next(d for d in range(3,200) if (mpf(d)/2-1)/(2*sqrt(pi)*sqrt(mpf(d)/2+mpf(1)/2))>1))
# Leydold's bound (n-1)(n-3)+4 for nonsingular harmonics against M_n and against Theorem 1
from scipy.special import roots_legendre
import math
for n in range(2,13):
    M=n*(n+2)//2 if n%2==0 else (n+1)**2//2; L=(n-1)*(n-3)+4; H=n*n-3*n+(4 if n%2==0 else 3)
    x=max(roots_legendre(n)[0]); s=math.sqrt(1-x*x); T=math.floor(n/s); T1=T if (T-n)%2==0 else T-1; T1=min(T1, math.floor(1+(n-1)/s)) if n%2 else T1
    if n%2 and T1%2==0: T1-=1
    print(f'n={n}: components: Harnack {H}, Leydold {L-1}, Theorem 1 with parity {T1}; domains, nonsingular: Leydold {L} {"<" if L<M else ">="} M_n = {M}')
