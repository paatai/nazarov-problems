# Curated by Paata Ivanisvili
#
# Numerical evidence (not proof): dyadic block sums of the L^2 series for
#   nu^lam = mu_{1/p} * (mu_{1/q} o S_lam^{-1}),  supported in [0, 1+lam] subset [0, L).
# By Parseval on R/LZ:  nu^lam in L^2  iff  sum_n |mu_p^(n/L)|^2 |mu_q^(lam n/L)|^2 < infinity.
# Double precision; arguments are reduced with fmod (frequencies up to ~1e8, relative
# error ~1e-8 in the phases, adequate for block sums).
# Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 l2_blocks_lambda.py p q lam TMAX
import sys, time, math
import numpy as np

p = int(sys.argv[1]); q = int(sys.argv[2])
lam = eval(sys.argv[3], {"sqrt": math.sqrt})
TMAX = int(sys.argv[4])
L = math.ceil(1 + lam) + 0.5
CH = 1 << 21

def logF(xi, b):
    # log prod_{j>=0} cos^2(pi (1-1/b) b^{-j} xi)
    out = np.zeros(xi.shape)
    c = (1 - 1.0 / b)
    j = 0
    while True:
        arg = np.fmod(c * xi / b ** j, 1.0)
        cc = np.cos(np.pi * arg)
        out += np.log(np.maximum(cc * cc, 1e-300))
        if c * xi.max() / b ** j < 1e-7:
            break
        j += 1
    return out

dp = math.log(2) / math.log(p); dq = math.log(2) / math.log(q)
print("p=%d q=%d lam=%.12f L=%.2f; 1-dp-dq=%.4f" % (p, q, lam, L, 1 - dp - dq))
t0 = time.time(); S = 0.0
for t in range(0, TMAX + 1):
    lo, hi = 1 << t, 1 << (t + 1)
    B = 0.0; mx = (0.0, 0)
    s = lo
    while s < hi:
        e = min(hi, s + CH)
        n = np.arange(s, e, dtype=np.float64)
        v = np.exp(logF(n / L, p) + logF(lam * n / L, q))
        B += float(v.sum())
        i = int(np.argmax(v))
        if v[i] > mx[0]:
            mx = (float(v[i]), int(n[i]))
        s = e
    S += B
    print("t=%2d  B_t=%.4e  B_t*2^{-(1-dp-dq)t}=%.4e  partial=%.6f  max %.2e at n=%d (%.0fs)" %
          (t, B, B * 2 ** (-(1 - dp - dq) * t), S, mx[0], mx[1], time.time() - t0), flush=True)
