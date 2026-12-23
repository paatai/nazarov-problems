# Curated by Paata Ivanisvili
"""Check of Lemma 7 of blind_reconstruction_A.md in the flat case d=3, k=1 (floating point, evidence only).

h odd harmonic polynomial in R^3, phi(y1,y2)=d_3 h(y1,y2,0) arbitrary polynomial.  The part of degree l of h at x=(x',0) is
P_l(y)=sum_j (-1)^j y3^(2j+1)/(2j+1)! Delta'^j phi_{l-1}(y'), phi_{l-1} = Taylor part of degree l-1 of phi at x'.
e_l(x,r)^2 = 1 - r^(2l)|P_l|^2/sum_j r^(2j)|P_j|^2.  Lemma 7: beta_mu(0,s)^2 <= C s^(-1) int e_l(x,r)^2 dmu when all e_l <= eps, 16s<=r<32s.
Random and worst-case (local search) atoms and polynomials; the ratio must stay bounded, for l=1 it must be unbounded."""
import numpy as np
from math import factorial, comb
rng = np.random.default_rng(5); DEG = 5          # deg phi <= DEG, deg h <= DEG+1
mon = [[(a, n - a) for a in range(n + 1)] for n in range(DEG + 1)]
x, w = np.polynomial.legendre.leggauss(16); ph = np.arange(32) * 2 * np.pi / 32
t = (x + 1) / 2; X = np.sqrt(1 - t[:, None] ** 2) * np.cos(ph); Y = np.sqrt(1 - t[:, None] ** 2) * np.sin(ph); Z = t[:, None] + 0 * ph; W = (w / 2)[:, None] * (2 * np.pi / 32) + 0 * ph


def lap(c):
    n = len(c) - 1; out = np.zeros(max(n - 1, 0))
    for a in range(n + 1):
        b = n - a
        if a >= 2: out[a - 2] += c[a] * a * (a - 1)
        if b >= 2: out[a] += c[a] * b * (b - 1)
    return out


GRAM = []
for n in range(DEG + 1):
    F = []
    for a in range(n + 1):
        c = np.zeros(n + 1); c[a] = 1; f = 0; j = 0
        while len(c):
            m = len(c) - 1; f = f + (-1) ** j * Z ** (2 * j + 1) / factorial(2 * j + 1) * sum(c[q] * X ** q * Y ** (m - q) for q in range(m + 1)); c = lap(c); j += 1
        F.append(f)
    F = np.array(F); GRAM.append(np.einsum('aij,bij,ij->ab', F, F, W) / (2 * (n + 1) + 3))


def norms2(phi, p):
    """squared L2(B_1^+) norms of P_1..P_{DEG+1} at p; phi[n][a] = coefficient of y1^a y2^(n-a)"""
    out = []
    for n in range(DEG + 1):
        c = np.zeros(n + 1)
        for N in range(n, DEG + 1):
            for A in range(N + 1):
                for a in range(max(0, n - N + A), min(A, n) + 1):
                    c[a] += phi[N][A] * comb(A, a) * comb(N - A, n - a) * p[0] ** (A - a) * p[1] ** (N - A - n + a)
        out.append(c @ GRAM[n] @ c)
    return np.array(out)


def ratio(phi, pts, mass, l, s, r):
    e2 = []
    for p in pts:
        q = norms2(phi, p) * r ** (2 * np.arange(1, DEG + 2)); e2.append((q.sum() - q[l - 1]) / q.sum())
    e2 = np.array(e2); c = mass @ pts / mass.sum(); Q = (pts - c).T @ ((pts - c) * mass[:, None]); lam = np.linalg.eigvalsh(Q)
    return lam[0] / s ** 2 / (mass @ e2 + 1e-300), np.sqrt(e2.max())          # beta^2 s / int e^2 (k=1: s^-3 / s^-1)


if __name__ == '__main__':
    s, r = 1., 24.
    for l in (1, 2, 3, 4):
        best = 0; bb = None
        for trial in range(400):
            phi = [rng.normal(size=n + 1) * r ** (l - 1 - n) * (1 if n == l - 1 else 10. ** rng.uniform(-6, -1)) for n in range(DEG + 1)]
            if l > 1 and trial % 2: # homogeneous models with spine: phi = (y1)^(l-1) + small terms (harmonic extension Im(y1+i y3)^l)
                phi[l - 1] = np.zeros(l); phi[l - 1][l - 1] = 1
            m = rng.integers(3, 7); a = rng.uniform(0, 2 * np.pi, m); pts = np.sqrt(rng.uniform(0, 1, m))[:, None] * np.c_[np.cos(a), np.sin(a)]; mass = rng.uniform(.1, 1, m)
            v, e = ratio(phi, pts, mass, l, s, r)
            if e < .1 and v > best: best, bb = v, (phi, pts, mass)
        for it in range(1500):   # local search
            phi, pts, mass = bb; f = 10. ** rng.uniform(-3, 0)
            ph2 = [c + f * rng.normal(size=len(c)) * (np.abs(c).max() + 1e-9) for c in phi]; p2 = pts + f * rng.normal(size=pts.shape) * .3; p2 = p2 / np.maximum(1, np.linalg.norm(p2, axis=1))[:, None]
            v, e = ratio(ph2, p2, mass * np.exp(f * rng.normal(size=len(mass))), l, s, r)
            if e < .1 and v > best: best = v; bb = (ph2, p2, mass)
        print("l=%d  largest beta^2 s/int e_l^2 dmu found: %.4g   (r/s)^2 = %g" % (l, best, (r / s) ** 2), flush=True)
