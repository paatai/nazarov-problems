# Curated by Paata Ivanisvili
# Numerical evidence for Lemma 5.2: |Sigma_G - Sigma_{G_n}| <= C n^{-1/2} (pq)^{-s} (p/q) (sin alpha)^{-(s-2)} if p <= min(q,r). No proof uses it.
import numpy as np
rng = np.random.default_rng(1)

def triangles(N, qmax):
    """p = |x-y| = 1 is the shortest side; angles at x near 0 and near pi are over-represented"""
    q = np.exp(rng.uniform(0, np.log(qmax), N)); t = 10 ** rng.uniform(-5, 0, N) * np.pi / 2
    al = np.where(rng.random(N) < .5, t, np.pi - t); r = np.sqrt((1 - q) ** 2 + 4 * q * np.sin(al / 2) ** 2)
    ok = (r >= 1); q, al, r = q[ok], al[ok], r[ok]; ga = np.arctan2(np.sin(al), q - np.cos(al))
    return q, r, al, np.pi - al - ga, ga

def Dn(xi, a, n):
    """(G - G_n)(cos xi); the tail of the series is summed directly where the difference cancels"""
    c, s2 = np.cos(xi), np.sin(xi) ** 2; x = 1 - s2; ck = 1.0; pw = np.ones_like(x); S = np.zeros_like(x)
    for k in range(n): S += ck * pw; pw = pw * x; ck *= (a + k) / (k + 1)
    G = s2 ** (-a); D = G - S; bad = D < 1e-6 * G
    if bad.any():
        xb = x[bad]; T = np.zeros_like(xb); pwb = pw[bad]
        for k in range(n, n + 20000):
            T += ck * pwb; pwb = pwb * xb; ck *= (a + k) / (k + 1)
            if (ck * pwb < 1e-18 * (T + 1e-300)).all(): break
        D[bad] = T
    return 4 * c * D

print("max of |Sigma_G - Sigma_{G_n}| n^(1/2) (pq)^s (q/p) (sin alpha)^(s-2) over about 190000 triangles, n = 1, 4, 16, 64, 256")
for s in (3.5, 5.5, 9.5, 15.5, 31.5):
    a = (s - 3) / 2; row = []
    for n in (1, 4, 16, 64, 256):
        q, r, al, be, ga = triangles(200000, np.exp(8.0))
        S = Dn(al, a, n) * q ** (-s) + Dn(be, a, n) * r ** (-s) + Dn(ga, a, n) * (q * r) ** (-s)
        row.append(np.max(np.abs(S) * np.sqrt(n) * q ** (s + 1) * np.sin(al) ** (s - 2)))
    print("  s=%5.1f  " % s + "  ".join("%7.2f" % v for v in row))
