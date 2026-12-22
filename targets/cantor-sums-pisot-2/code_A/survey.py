# Curated by Paata Ivanisvili
#
# Evidence only: for a, b fixed and lam on a log-grid of a fundamental range, the longest
# component of the outer approximation of C_a + lam*C_b at two levels.
# Run: nice -n 10 python3 survey.py a b lam_min lam_max K n1 m1 n2 m2
import sys
import numpy as np

a = float(eval(sys.argv[1])); b = float(eval(sys.argv[2]))
l0 = float(sys.argv[3]); l1 = float(sys.argv[4]); K = int(sys.argv[5])
n1, m1, n2, m2 = map(int, sys.argv[6:10])

def left_ends(r, k):
    pts = np.zeros(1)
    for j in range(k):
        pts = np.concatenate([pts, pts + (1 - r) * r ** j])
    return pts

def longest(lam, n, m):
    A = left_ends(a, n); Bp = left_ends(b, m) * lam
    L = (A[:, None] + Bp[None, :]).ravel(); L.sort()
    R = L + a ** n + lam * b ** m
    Rm = np.maximum.accumulate(R)
    br = np.where(L[1:] > Rm[:-1])[0]
    st = np.concatenate([[L[0]], L[br + 1]]); en = np.concatenate([Rm[br], [Rm[-1]]])
    ln = en - st
    return ln.max(), len(ln), ln.sum()

worst = []
for i in range(K + 1):
    lam = l0 * (l1 / l0) ** (i / K)
    g1, c1, s1 = longest(lam, n1, m1)
    g2, c2, s2 = longest(lam, n2, m2)
    worst.append((g2, lam, g1, c1, c2, s1, s2))
    print("lam=%.5f  longest %.4f -> %.4f   components %d -> %d   measure %.5f -> %.5f" % (lam, g1, g2, c1, c2, s1, s2), flush=True)
worst.sort()
print("smallest longest-components at the finer level:", [(round(w[1], 5), round(w[0], 4)) for w in worst[:8]])
