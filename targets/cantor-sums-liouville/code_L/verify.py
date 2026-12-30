# Curated by Paata Ivanisvili
# Reproducible check of the criterion N_n < theta^{n p q} (Lemma 2 of constructor_L_final.md).
# Usage: python3 verify.py "c0,c1,...,1" p q n     (monic minimal polynomial of theta, coefficients from degree 0 up)
# Prints the exact numbers N_1..N_n of distinct level-k positions of C_a+C_b, a=theta^-p, b=theta^-q,
# and theta^{kpq} to 30 digits.
import sys, itertools
import mpmath as mp
from count import companion_mult, power_vec, digits
mp.mp.dps = 40
P=[int(x) for x in sys.argv[1].split(',')]; p=int(sys.argv[2]); q=int(sys.argv[3]); n=int(sys.argv[4])
D=len(P)-1
roots=[r for r in mp.polyroots(P[::-1],maxsteps=200,extraprec=200) if abs(mp.im(r))<mp.mpf(10)**-30 and mp.re(r)>1]
theta=max(mp.re(r) for r in roots)
dig=sorted(set(digits(P,p,q)))
print(f"theta={mp.nstr(theta,20)}  a=theta^-{p}={mp.nstr(theta**-p,12)}  b=theta^-{q}={mp.nstr(theta**-q,12)}")
print(f"d_a+d_b={mp.nstr((mp.log(2)/mp.log(theta))*(mp.mpf(1)/p+mp.mpf(1)/q),12)}  distinct digits {len(dig)} of {2**(p+q)}")
mul=companion_mult(P)
def mulpq(v):
    for _ in range(p*q): v=mul(v)
    return v
X={tuple([0]*D)}
for k in range(1,n+1):
    X={tuple(xm[i]+d[i] for i in range(D)) for xm in (mulpq(x) for x in X) for d in dig}
    T=theta**(k*p*q)
    print(f"k={k}: N_k={len(X)}  theta^(kpq)={mp.nstr(T,30)}  N_k*r^k={mp.nstr(len(X)/T,12)}  {'N_k<theta^(kpq): NULL by Lemma 2' if len(X)<T else ''}")
