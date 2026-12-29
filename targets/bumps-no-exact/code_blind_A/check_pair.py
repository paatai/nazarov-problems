# Curated by Paata Ivanisvili
"""Numerical sanity check of the explicit pair used in blind_reconstruction_A.md
(Theorem 1 and the addendum).  Nothing in the proofs depends on this program.

Pair 1 (Section 1): m = Cantor measure (base-4 digits 0, 3) on the x_n-axis,
   nu_1 = sum_k sum_{I in I_k} 2^k 4^(-2nk) (delta_{z_I^-} + delta_{z_I^+}).
Pair 2 (Section 7, discrete version): mu_1 with masses 2^-k/((k+1)(k+2)) at y_I^{-,+},
   nu_1 with masses (k+1) 2^k 4^(-2nk) at z_I^{-,+}.

Checked:
 (a) holes: every tested interval J has a point s with dist(s,F) >= |J|/96 (pair 1), |J|/240 (pair 2);
 (b) the product |Q|^2 P_mu(s) P_nu(s) stays bounded over random cubes of all sizes;
 (c) the increments of int |R_n mu|^2 d nu over the generations do not become summable.
"""
import math
import random

import numpy as np

random.seed(1)


def left_ends(k):
    a = np.zeros(1)
    for i in range(1, k + 1):
        a = np.concatenate([a, a + 3.0 * 4.0 ** (-i)])
    return np.sort(a)


K = 11          # generations used for the point masses
KM = 13         # generation used to approximate the Cantor measure
LEFT = [left_ends(k) for k in range(KM + 1)]
CANTOR = np.sort(np.concatenate([LEFT[KM], LEFT[KM] + 4.0 ** (-KM)]))


def pair1(n):
    zs, ws, gen = [], [], []
    for k in range(K):
        u = 4.0 ** (-k - 1)
        for c in (1.5, 2.5):
            zs.append(LEFT[k] + c * u)
            ws.append(np.full(2 ** k, 2.0 ** k * 4.0 ** (-2 * n * k)))
            gen.append(np.full(2 ** k, k))
    mu = (CANTOR, np.full(len(CANTOR), 1.0 / len(CANTOR)))
    return mu, (np.concatenate(zs), np.concatenate(ws)), np.concatenate(gen)


def pair2(n):
    ys, us, zs, ws, gen = [], [], [], [], []
    for k in range(K):
        u = 4.0 ** (-k - 1)
        for c in (7 / 5, 13 / 5):
            ys.append(LEFT[k] + c * u)
            us.append(np.full(2 ** k, 2.0 ** (-k) / ((k + 1) * (k + 2))))
        for c in (9 / 5, 11 / 5):
            zs.append(LEFT[k] + c * u)
            ws.append(np.full(2 ** k, (k + 1) * 2.0 ** k * 4.0 ** (-2 * n * k)))
            gen.append(np.full(2 ** k, k))
    return ((np.concatenate(ys), np.concatenate(us)),
            (np.concatenate(zs), np.concatenate(ws)), np.concatenate(gen))


def dist(s, pts):
    i = np.searchsorted(pts, s)
    d = math.inf
    if i > 0:
        d = min(d, s - pts[i - 1])
    if i < len(pts):
        d = min(d, pts[i] - s)
    return d


def component_points(lo, hi, F):
    return F[(F > lo) & (F < hi)]


def hole(a, l, F):
    """the point s of the proof, for J = [a, a+l)"""
    lo, hi = a + l / 3, a + 2 * l / 3
    c = CANTOR[(CANTOR > lo) & (CANTOR < hi)]
    if len(c) == 0:
        pts = np.concatenate([[lo], component_points(lo, hi, F), [hi]])
        g = np.diff(pts)
        i = int(np.argmax(g))
        return 0.5 * (pts[i] + pts[i + 1])
    p = c[len(c) // 2]
    if l >= 6:
        return p + 0.3 * l
    k = 0
    while not 4.0 ** (-k) < l / 3:
        k += 1
    b = LEFT[k][np.searchsorted(LEFT[k], p, side="right") - 1]
    return b + 2 * 4.0 ** (-k - 1)


def potential(s, meas, n):
    x, w = meas
    return float(np.sum(w * np.abs(s - x) ** (-2.0 * n)))


def kappa(t, n):
    return np.sign(t) * np.abs(t) ** (-float(n))


for name, pair, c0 in (("pair 1", pair1, 96), ("pair 2", pair2, 240)):
    for n in (1, 2, 3):
        mu, nu, gen = pair(n)
        F = np.sort(np.concatenate([CANTOR, nu[0], mu[0]]))
        worst_hole, worst_prod, count = math.inf, 0.0, 0
        by_scale = {}
        smin = 4.0 ** (-K + 5)
        while count < 6000:
            l = math.exp(random.uniform(math.log(smin), math.log(300.0)))
            # place J so that it contains a random point of the support of mu
            p = float(mu[0][random.randrange(len(mu[0]))])
            a = p - l * random.random()
            if name == "pair 2":
                # J has to meet both supports
                inside = np.any((nu[0] >= a) & (nu[0] < a + l)) and np.any((mu[0] >= a) & (mu[0] < a + l))
                if not inside:
                    continue
            s = hole(a, l, F)
            assert a <= s < a + l
            worst_hole = min(worst_hole, dist(s, F) / l)
            prod = l ** (2 * n) * potential(s, mu, n) * potential(s, nu, n)
            worst_prod = max(worst_prod, prod)
            sc = math.floor(-math.log(l, 4))
            by_scale[sc] = max(by_scale.get(sc, 0.0), prod)
            count += 1
        # the testing integral, by generations
        inc = []
        for k in range(7):
            sel = gen == k
            z, w = nu[0][sel], nu[1][sel]
            G = np.array([np.sum(mu[1] * kappa(s - mu[0], n)) for s in z])
            inc.append(float(np.sum(w * G ** 2)))
        low = [n * n / 32 if name == "pair 1" else n * n / 50 / (k + 1) for k in range(7)]
        ok = all(i >= b * (1 - 1e-6) for i, b in zip(inc, low))
        print(f"{name} n={n}: min dist(s,F)/l = {worst_hole:.5f} (claimed >= {1/c0:.5f}); "
              f"max |Q|^2 P_mu P_nu = {worst_prod:.3e}")
        print("    the maximum for 4^(-j-1) < |J| <= 4^(-j):",
              " ".join(f"j={j}: {by_scale[j]:.1e}" for j in sorted(by_scale)))
        print("    increments of int |R_n mu|^2 d nu:", " ".join(f"{x:.3f}" for x in inc),
              "; lower bounds hold:", ok)
