# Curated by Paata Ivanisvili
"""Paper audit 1, numerical look at Proposition 4.3 (evidence only). For depth m and for all j < jmax, k with lam_jk in W: the sums over the
near-coincident configurations c of 2^-t(c), of its part with t(c) >= rho*m, and of 2^-t(c) g^t(c), g=(1-p)/p; the maximum over (j,k) is printed.
A necessary condition for near-coincidence is tested (U and V in the full intervals of the later digits), so the sums are upper bounds.
The last sum is at most C_eps a^(-eps m) by the proof of the proposition; the second one decays. usage: near_coincidence_sums.py a b lam p rho mmax jmax"""
import math, sys
import numpy as np
a, b, lam, p, rho = (float(eval(x)) for x in sys.argv[1:6]); mmax, jmax = int(sys.argv[6]), int(sys.argv[7])
al = math.log(a)/math.log(b); s = math.log(2)/math.log(1/a)+math.log(2)/math.log(1/b); sp = s*math.log2(1/p); g = (1-p)/p; wm, wp = (1-2*a)/2, 2/(1-2*b)
print("a=%.5g b=%.5g lam=%g alpha=%.4f s=%.4f p=%g s_p=%.4f (must be < 1) g=%.4f rho=%g" % (a, b, lam, al, s, p, sp, g, rho)); assert sp < 1
def values(x, L):  # (1-x)(1+sum d_i x^i) and the number of nonzero digits for all d in {-1,0,1}^L
    v, t = np.ones(1), np.zeros(1, int)
    for i in range(1, L+1): v, t = np.concatenate([v, v+x**i, v-x**i]), np.concatenate([t, t+1, t+1])
    return (1-x)*v, t
for m in range(1, mmax+1):
    l = math.ceil(m*al); U, tu = values(a, m); V, tv = values(b, l); o = np.argsort(V); V, tv = V[o], tv[o]; best = np.zeros(3)
    cum = np.zeros((l+1, len(V)+1))
    for q in range(l+1): cum[q, 1:] = np.cumsum(tv == q)
    for j in range(jmax):
        for k in range(max(0, int(j*al)-3), int(j*al)+5):
            z = lam*math.exp((k-j*al)*math.log(b))
            if not wm <= z <= wp: continue
            r = (2+lam)*a**m+a**(m+1)+z*b**(l+1); lo, hi = np.searchsorted(V, (U-r)/z), np.searchsorted(V, (U+r)/z); x = np.zeros(3)
            for q in range(l+1):
                n, T = cum[q][hi]-cum[q][lo], tu+q; w = n*2.0**-T; x += [w.sum(), w[T >= rho*m].sum(), (w*g**T).sum()]
            best = np.maximum(best, x)
    print("m=%d m'=%d  S=%.4f  part with t>=rho*m: %.4f  sum of 2^-t g^t: %.4f" % (m, l, *best))
