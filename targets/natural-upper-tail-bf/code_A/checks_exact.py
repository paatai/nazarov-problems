"""Curated by Paata Ivanisvili.
Check (4) of checks.py for strongly contracted hierarchical clusters, in exact integer arithmetic (evidence only).
In double precision such points coincide (distance 0), so checks.py cannot treat them; here coordinates are integers in units of 2^-B.
Tested: the implication (6.2) => (6.1) of Lemma 6.1 for m = 2, r = 1, with A0 replaced by 1 and the constants 1/(16 C_cov), a_0 dropped.
"""
import math, random
import numpy as np
random.seed(2)
print("Curated by Paata Ivanisvili -- output of checks_exact.py (evidence only)")
B = 1200                      # resolution 2^-1200
ONE = 1 << B

def hier(K, branch, shrink_bits):
    P = [(0, 0)]; scale = ONE // 3
    while len(P) < K:
        Q = []
        for _ in range(branch):
            for (a, b) in P:
                Q.append((a + random.randint(-scale, scale), b + random.randint(-scale, scale)))
        P = Q; scale >>= shrink_bits
        assert scale > (1 << 40)
    random.shuffle(P); return P[:K]

def ratio(P):
    K = len(P); X = np.array([p[0] for p in P], dtype=object); Y = np.array([p[1] for p in P], dtype=object)
    L = np.zeros((K, K))      # log2 |x-y|
    for i in range(K):
        d2 = (X - X[i])**2 + (Y - Y[i])**2
        assert all(v > 0 for j, v in enumerate(d2) if j != i)      # distinct points
        L[i] = [0.5*math.log2(v) - B if j != i else -1e9 for j, v in enumerate(d2)]
    off = ~np.eye(K, dtype=bool)
    lij = np.log1p(3*np.exp2(-np.clip(L[off], -1000, None))); far = L[off] < -1000
    lij = np.where(far, math.log(3) - L[off]*math.log(2), lij)
    l = lij.mean(); lB = math.log(math.sqrt(K)/9); best = 0
    for t in range(0, 1300):
        lr = math.log2(3) - t; n = (L < lr).sum(1)
        lam = 0.5*np.log(n) - 2*lr*math.log(2)
        best = max(best, np.where((n >= 2) & (lam >= 1), np.sqrt(n)*lam, 0).mean())
        if n.max() == 1: break
    return best/(math.sqrt(K)*max(lB, l)), lB, l

K = 700
for branch, bits in [(2, 14), (4, 20), (2, 40), (8, 60), (3, 100), (27, 300)]:
    r = ratio(hier(K, branch, bits))
    print('hier %2d, contraction 2^-%-3d  K=%d  ratio %.4f  (lambda_B %.2f, avg l %.2f)' % ((branch, bits, K) + r))
