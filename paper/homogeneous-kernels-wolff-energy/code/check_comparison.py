# Curated by Paata Ivanisvili
# Numerical evidence for Proposition 1.3(a) and Lemma 5.2. No proof uses it.
import numpy as np
rng = np.random.default_rng(1)

def triangles(N, qmax):
    """p = |x-y| = 1 is the shortest side; angles at x near 0 and near pi are over-represented."""
    q = np.exp(rng.uniform(0, np.log(qmax), N))
    t = 10 ** rng.uniform(-5, 0, N) * np.pi / 2
    al = np.where(rng.random(N) < .5, t, np.pi - t)
    r = np.sqrt((1 - q) ** 2 + 4 * q * np.sin(al / 2) ** 2)
    ok = (r >= 1)
    q, al, r = q[ok], al[ok], r[ok]
    ga = np.arctan2(np.sin(al), q - np.cos(al))
    return q, r, al, np.pi - al - ga, ga

def B0(p, q, r, ca, cb, cg, s0):
    """kernel (1.6) of order s0 at the vertex with the sides p, q; r is the opposite side"""
    return ((r**(1-s0) - q**(1-s0)) / p**(s0+1) + (r**(1-s0) - p**(1-s0)) / q**(s0+1)
            + (s0-1) * ((p*r)**(-s0) * cb + (q*r)**(-s0) * cg))

print("Proposition 1.3(a): largest relative error of (vertex sum of B) - Sigma_G, 20000 triangles with angles > 0.05")
for s, s0 in ((2.5, 2.5), (4.5, 3), (8.3, 3), (15.5, 3), (31.5, 3)):
    q, r, al, be, ga = triangles(60000, 5.0)
    k = (np.minimum(np.minimum(al, be), ga) > .05)
    q, r, al, be, ga = q[k][:20000], r[k][:20000], al[k][:20000], be[k][:20000], ga[k][:20000]
    p = np.ones_like(q); a = (s - s0) / 2; D = p * q * np.sin(al)
    c = np.cos
    V = D**(-2*a) * (B0(p, q, r, c(al), c(be), c(ga), s0) + B0(p, r, q, c(be), c(al), c(ga), s0) + B0(q, r, p, c(ga), c(al), c(be), s0))
    G = lambda x: 2*(s0-1) * np.cos(x) * np.sin(x)**(-2*a)
    terms = [(p*q)**(-s)*G(al), (p*r)**(-s)*G(be), (q*r)**(-s)*G(ga)]
    print("  s=%5.1f s0=%.1f  %.1e" % (s, s0, np.max(np.abs(V - sum(terms)) / sum(np.abs(t) for t in terms))))

def Dn(xi, a, n):
    """G - G_n at cos(xi) for s0 = 3; the tail is summed directly where the difference cancels"""
    c, s2 = np.cos(xi), np.sin(xi)**2
    x = 1 - s2; ck = 1.0; pw = np.ones_like(x); S = np.zeros_like(x)
    for k in range(n):
        S += ck * pw; pw = pw * x; ck *= (a + k) / (k + 1)
    G = s2**(-a); D = G - S; bad = D < 1e-6 * G
    if bad.any():
        xb = x[bad]; T = np.zeros_like(xb); pwb = pw[bad]
        for k in range(n, n + 20000):
            T += ck * pwb; pwb = pwb * xb; ck *= (a + k) / (k + 1)
            if (ck * pwb < 1e-18 * (T + 1e-300)).all(): break
        D[bad] = T
    return 4 * c * D

print("Lemma 5.2: max of |Sigma_G - Sigma_{G_n}| n^(1/2) (pq)^s (q/p) (sin alpha)^(s-2) over about 190000 triangles")
for s in (3.5, 5.5, 9.5, 15.5, 31.5):
    a = (s - 3) / 2; row = []
    for n in (1, 4, 16, 64, 256):
        q, r, al, be, ga = triangles(200000, np.exp(8.0))
        E = Dn(al, a, n) * q**(-s) + Dn(be, a, n) * r**(-s) + Dn(ga, a, n) * (q*r)**(-s)
        row.append(np.max(np.abs(E) * np.sqrt(n) * q**(s+1) * np.sin(al)**(s-2)))
    print("  s=%5.1f  n=1,4,16,64,256: " % s + "  ".join("%7.2f" % v for v in row))
