"""Extra to Theorem E: at e_0 the projection only depends on the path |S|; exact collision probabilities and averages over gamma.
rho_n = P(|S_j| = |S'_j| for all j <= n) for two independent walks; claim rho_n <= C 3^(-n/2)."""
import math
import numpy as np
from fractions import Fraction as F
st = {0: F(1)}
for n in range(1, 61):
    new = {}
    for k, m in st.items():
        for k1, c in ([(1, F(1))] if k == 0 else [(k-1, F(1, 4)), (k+1, F(1, 4))]): new[k1] = new.get(k1, F(0))+m*c
    st = new
    if n in (2, 10, 20, 40, 60): print("n=%2d rho_n*3^(n/2) = %.5f, part with S_n=0: %.5f" % (n, float(sum(st.values()))*3**(n/2), float(st.get(0, 0))*3**(n/2)))
def proj_points(lam, gam, N):
    w = lam*np.exp(1j*gam); e = 1j*(w-1)/abs(w-1)
    b = np.zeros(1, dtype=complex); K = np.zeros(1)
    for i in range(N):
        b = np.concatenate([b, b+lam**i*np.exp(1j*gam*K)]); K = np.concatenate([K+1, K-1])
    return np.sort((b*np.conj(e)).real)
def C2(z, r): return float(np.mean(np.searchsorted(z, z+r, side='right')-np.searchsorted(z, z-r, side='left'))/len(z))
rng = np.random.default_rng(3)
for lam in (0.25, 0.1):
    D = math.log(3)/(2*math.log(1/lam)); N = 14
    ks = [4, 6, 8, 10]; acc = np.zeros(len(ks)); worst = np.zeros(len(ks)); M = 60
    for _ in range(M):
        z = proj_points(lam, rng.uniform(0, 2*math.pi), N)
        v = np.array([C2(z, 3*lam**k) for k in ks]); acc += v/M; worst = np.maximum(worst, v)
    print("lam=%.2f D=log3/(2log(1/lam))=%.4f: mean over %d random gamma of C(r)/r^D at r=3 lam^k, k=%s: %s; max: %s" % (lam, D, M, ks, [round(float(a/(3*lam**k)**D), 3) for a, k in zip(acc, ks)], [round(float(a/(3*lam**k)**D), 3) for a, k in zip(worst, ks)]))
