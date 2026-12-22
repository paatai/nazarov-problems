# Curated by Paata Ivanisvili
#
# Numerical evidence (not proof) for Target 1 (N189, integer pairs).
# nu = mu_{1/p} * (mu_{1/q} o S_lam^{-1}) is supported in [0, 1+lam] subset [0, L], L = 1+lam
# (here lam = 1, L = 2). By Parseval on R/LZ, nu has an L^2 density iff
#      S = sum_{n>=1} |mu_p^(n/L)|^2 |mu_q^(lam n/L)|^2 < infinity,
# with |mu_c^(xi)|^2 = prod_{j>=0} cos^2(pi (1-c) c^j xi).
# For (p,q) = (3,4), lam = 1, L = 2:
#      F3(n) = prod_{j>=1} cos^2(pi n / 3^j),   F4(n) = prod_{j>=1} cos^2(3 pi n / (2*4^j)).
# Fractional parts are computed exactly with integer arithmetic (n mod 3^j etc.).
# Output: dyadic block sums B_t = sum_{2^t <= n < 2^{t+1}} F_p F_q, and the largest terms.
#
# Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 l2_blocks.py p q TMAX
import sys, time
import numpy as np

p = int(sys.argv[1]) if len(sys.argv) > 1 else 3
q = int(sys.argv[2]) if len(sys.argv) > 2 else 4
TMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 28
CH = 1 << 21

# |mu_{1/p}^(n/2)|^2 = prod_{j>=0} cos^2(pi (1-1/p) p^{-j} n / 2) = prod_{j>=0} cos^2(pi (p-1) n / (2 p^{j+1}))
def logF(n, b):
    # n: int64 array; returns sum_j log cos^2(pi (b-1) n / (2 b^{j}) ), j >= 1
    out = np.zeros(n.shape, dtype=np.float64)
    num = (b - 1) * n  # exact
    j = 1
    while True:
        den = 2 * b ** j
        if den > 4e18:
            break
        r = np.mod(num, den).astype(np.float64) / den     # frac in [0,1)
        c = np.cos(np.pi * r)
        out += np.log(np.maximum(c * c, 1e-300))
        if den > 1e6 * float(num.max()):
            break
        j += 1
    return out

t0 = time.time()
print("p=%d q=%d lam=1, blocks up to 2^%d" % (p, q, TMAX))
dp = np.log(2) / np.log(p); dq = np.log(2) / np.log(q)
print("d_p + d_q = %.4f, random-model block decay exponent 1 - d_p - d_q = %.4f" % (dp + dq, 1 - dp - dq))
total = 0.0
top = []
for t in range(0, TMAX + 1):
    lo, hi = 1 << t, 1 << (t + 1)
    B = 0.0
    best = []
    s = lo
    while s < hi:
        e = min(hi, s + CH)
        n = np.arange(s, e, dtype=np.int64)
        v = np.exp(logF(n, p) + logF(n, q))
        B += float(v.sum())
        k = min(5, len(v))
        idx = np.argpartition(-v, k - 1)[:k]
        for i in idx:
            best.append((float(v[i]), int(n[i])))
        s = e
    best.sort(reverse=True)
    top.extend(best[:3])
    total += B
    print("t=%2d  B_t=%.6e  B_t*2^{-(1-dp-dq)t}=%.4e  partial S=%.6f  max term %.3e at n=%d  (%.0fs)" %
          (t, B, B * 2 ** (-(1 - dp - dq) * t), total, best[0][0], best[0][1], time.time() - t0), flush=True)
top.sort(reverse=True)
print("largest terms overall:")
for v, n in top[:25]:
    print("  n=%d  F_pF_q=%.4e  base-%d: %s  base-%d of n(%d-1)/2(...)" % (n, v, p, np.base_repr(n, p), q, q))
