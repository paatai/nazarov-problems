"""Independent checks (hostile audit) of constructor_A.md, Sections 2.1-2.3 and 2.5 (geometry of the averages).

(D) exact rational Gram matrices G_J = <f f^T>_J, H_J = <g g^T>_J for any n (no grid), hence
      P_{2,2}(J) = ||G^{1/2} H^{1/2}||  exactly; tests Lemma 2.3 (||G_F||,||H_F|| <= rho_L) and Cor. 2.4 for (r,s)=(2,2):
      P_{2,2}(J) <= rho_L + (1/2)(1+|N(J)|).
(E) exact P_{1,1}(J) for n = 2, 3 (L = 3): K.L = max over vertices of the zonotope L of h_K; tests Cor. 2.4 for (1,1):
      P_{1,1}(J) <= rho_L + (1/4)(1+|N(J)|), and the pointwise quantity of Thm 2.11:
      P_pw(J) = |J|^-2 int_J int_J |g(x).f(y)| <= 0.815 sqrt(n) + (1/4)(1+|N(J)|).
(G) Lemma 2.6: |N(J)| <= N*(x) for x in J, and Monte Carlo for int_0^1 N* <= 1 + (n/L)(1+1/ln 2).
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import math
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(20261207)
PAT = {"S": ((1, -1, 0, 0), (0, 0, 1, -1)), "H": ((1, 0, -1, 0), (0, 1, 0, -1))}


def rho(L):
    return 0.75 + 2.0 ** (-L - 1) + 1 / (2 * (2 ** L - 1))


class Coord:
    """f_k or g_k: s-periodic on [0,1) with values pat on the quarters of each period."""

    def __init__(self, s, pat):
        self.s, self.q, self.pat = s, s / 4, pat

    def val(self, x):  # value on the cell containing x (x in [0,1))
        return self.pat[int((x % self.s) / self.q)]

    def prim(self, x, absval=False):  # int_0^x f  (or |f|)
        p = [abs(c) for c in self.pat] if absval else self.pat
        per, r = divmod(x, self.s)
        i = int(r / self.q)
        return per * self.q * sum(p) + self.q * sum(p[:i]) + p[i] * (r - i * self.q) if i < 4 else per * self.q * sum(p)


def gram(coords, a, b, L):
    """exact <u_j u_k>_[a,b) for the coordinate list (coarse first)."""
    n = len(coords)
    t = b - a
    Gm = [[Fr(0)] * n for _ in range(n)]
    for k in range(n):
        Gm[k][k] = (coords[k].prim(b, True) - coords[k].prim(a, True)) / t
        for j in range(k):  # j coarser than k
            # int_0^x u_j u_k = u_j(x) U_k(x)   (cells of u_j are unions of periods of u_k, U_k vanishes on s_k Z)
            def Phi(x):
                if x >= 1:
                    return Fr(0)
                return coords[j].val(x) * coords[k].prim(x)
            Gm[j][k] = Gm[k][j] = (Phi(b) - Phi(a)) / t
    return np.array([[float(x) for x in row] for row in Gm])


def Nset(a, b, s_list):
    t = b - a
    out = []
    for k, s in enumerate(s_list):
        if s > 4 * t:
            h = s / 4
            m = math.floor(a / h) + 1
            if m * h < b:
                out.append(k)
    return out


def psd_sqrt(A):
    w, V = np.linalg.eigh((A + A.T) / 2)
    return (V * np.sqrt(np.clip(w, 0, None))) @ V.T


def P22(Gm, Hm):
    return np.linalg.norm(psd_sqrt(Gm) @ psd_sqrt(Hm), 2)


def rand_interval(n, L, den):
    """log-uniform length, adversarial placement with probability 1/2 (straddling a coarse grid point)."""
    u = random.uniform(0, L * n + 4)
    t = Fr(max(1, int(2 ** (-u) * den)), den)
    if t >= 1:
        t = Fr(den - 1, den)
    if random.random() < 0.5:
        a = Fr(random.randrange(0, den - t.numerator * (den // t.denominator) + 1), den)
    else:
        k = random.randrange(1, n + 1)
        h = Fr(1, 2 ** (L * k + 2))
        p = h * random.randrange(1, 2 ** (L * k + 2))
        a = p - t * Fr(random.randrange(1, 1000), 1000)
        if a < 0:
            a = Fr(0)
    b = a + t
    if b > 1:
        b = Fr(1)
        a = 1 - t
    return a, b


print("(D) exact Gram-matrix test of Lemma 2.3 and Cor. 2.4 at (r,s)=(2,2)")
for ex in ("S", "H"):
    for n in (2, 3, 4, 6, 8, 10):
        L = max(n, 3)
        s_list = [Fr(1, 2 ** (L * k)) for k in range(1, n + 1)]
        F = [Coord(s, PAT[ex][0]) for s in s_list]
        Gc = [Coord(s, PAT[ex][1]) for s in s_list]
        den = 2 ** (L * n + 12)
        worst_fine, worst_slack, worst_P, worst_PmN = 0, -9, 0, 0
        trials = 1500 if n <= 6 else 600
        for _ in range(trials):
            a, b = rand_interval(n, L, den)
            t = b - a
            Gm, Hm = gram(F, a, b, L), gram(Gc, a, b, L)
            fine = [k for k, s in enumerate(s_list) if s <= t]
            if fine:
                worst_fine = max(worst_fine, np.linalg.norm(Gm[np.ix_(fine, fine)], 2), np.linalg.norm(Hm[np.ix_(fine, fine)], 2))
            P = P22(Gm, Hm)
            Nn = len(Nset(a, b, s_list))
            worst_slack = max(worst_slack, P - (rho(L) + 0.5 * (1 + Nn)))
            worst_P = max(worst_P, P)
            worst_PmN = max(worst_PmN, P - 0.5 * Nn)
        print("  ex %s n=%2d L=%2d: max fine-block Gram norm %.4f (rho_L=%.4f); max P22 %.4f; max P22-|N|/2 %.4f;"
              " max [P22 - bound] %.4f (must be <= 0)" % (ex, n, L, worst_fine, rho(L), worst_P, worst_PmN, worst_slack))

# (E) exact (1,1) and pointwise quantities for n = 2, 3, L = 3, on a fine grid of endpoints
print("(E) exact P_{1,1}(J) and P_pw(J), L=3")


def classes(n):
    vs = []
    for v in itertools.product((-1, 0, 1), repeat=n):
        if any(v):
            first = next(c for c in v if c)
            if first > 0:
                vs.append(v)
    return vs


for ex in ("S", "H"):
    for n in (2, 3):
        L = 3
        M = L * n + 2
        ncell = 2 ** M
        cells = np.arange(ncell)
        fv = np.zeros((ncell, n), int)
        gv = np.zeros((ncell, n), int)
        for k in range(1, n + 1):
            qi = (cells >> (L * (n - k))) & 3
            fv[:, k - 1] = np.array(PAT[ex][0])[qi]
            gv[:, k - 1] = np.array(PAT[ex][1])[qi]
        cl = classes(n)
        idx = {v: i for i, v in enumerate(cl)}
        idx.update({tuple(-c for c in v): i for i, v in enumerate(cl)})

        def cls(arr):
            return np.array([idx.get(tuple(r), -1) for r in arr])

        cf, cg = cls(fv), cls(gv)
        m = len(cl)
        D = np.array([[abs(np.dot(w, v)) for v in cl] for w in cl], float)   # |w.v|
        Dsig = np.array([[np.dot(w, v) for v in cl] for w in cl], float)
        # cumulative class measures at cell boundaries
        Cf = np.zeros((ncell + 1, m)); Cg = np.zeros((ncell + 1, m))
        for c in range(ncell):
            Cf[c + 1] = Cf[c]; Cg[c + 1] = Cg[c]
            if cf[c] >= 0: Cf[c + 1, cf[c]] += 1
            if cg[c] >= 0: Cg[c + 1, cg[c]] += 1
        R = 2                                   # endpoints on the grid of mesh (cell)/R
        pts = np.arange(ncell * R + 1)

        def cum(C, cc, p):
            c, r = divmod(p, R)
            out = C[np.minimum(c, ncell)].copy()
            ok = c < ncell
            sel = np.where(ok & (cc[np.minimum(c, ncell - 1)] >= 0))[0]
            out[sel, cc[c[sel]]] += r[sel] / R
            return out
        CFp, CGp = cum(Cf, cf, pts), cum(Cg, cg, pts)
        eps = np.array(list(itertools.product((-1, 1), repeat=m - 1)))
        eps = np.hstack([np.ones((eps.shape[0], 1)), eps])
        s_list = [2.0 ** (-L * k) for k in range(1, n + 1)]
        h = 1.0 / (ncell * R)
        worst11, worstpw, maxP11, maxPpw = -9, -9, 0, 0
        rng = np.random.default_rng(n * 7 + (ex == "H"))
        if n == 2:
            pairs = [(i, j) for i in range(ncell * R) for j in range(i + 1, ncell * R + 1)]
        else:
            pairs = set()
            while len(pairs) < 40000:
                i = int(rng.integers(0, ncell * R))
                ln = int(np.exp(rng.uniform(0, np.log(ncell * R))))
                j = min(ncell * R, i + max(1, ln))
                pairs.add((i, j))
            pairs = sorted(pairs)
        for (i, j) in pairs:
            t = (j - i) * h
            mu = (CFp[j] - CFp[i]) / ((j - i) / R * 1.0) / 1.0
            nu = (CGp[j] - CGp[i]) / ((j - i) / R * 1.0)
            # K.L = max_eps sum_v mu_v | sum_w eps_w nu_w (w.v) |
            A = nu[:, None] * Dsig
            P11 = (np.abs(eps @ A) @ mu).max()
            Ppw = nu @ D @ mu
            Nn = len(Nset(i * h, j * h, s_list))
            worst11 = max(worst11, P11 - (rho(L) + 0.25 * (1 + Nn)))
            worstpw = max(worstpw, Ppw - (0.815 * math.sqrt(n) + 0.25 * (1 + Nn)))
            maxP11 = max(maxP11, P11); maxPpw = max(maxPpw, Ppw)
        print("  ex %s n=%d: %d intervals; max P11 = %.4f, max [P11 - (rho+(1+|N|)/4)] = %.4f; max Ppw = %.4f,"
              " max [Ppw - (0.815 sqrt n + (1+|N|)/4)] = %.4f" % (ex, n, len(pairs), maxP11, worst11, maxPpw, worstpw))

# (G) Lemma 2.6
print("(G) Lemma 2.6: N*(x), int N*")


def Nstar(x, s_list):
    best = 0
    n = len(s_list)
    for j in range(n):
        h = s_list[j] / 4
        r = x % h
        dj = min(r, h - r)
        best = max(best, sum(1 for k in range(j, n) if s_list[k] > 4 * dj))
    return best


for n in (3, 4, 6, 8):
    L = max(n, 3)
    s_list = [Fr(1, 2 ** (L * k)) for k in range(1, n + 1)]
    den = 2 ** (L * n + 20)
    tot, viol = 0, 0
    T = 4000
    for _ in range(T):
        x = Fr(random.randrange(den), den)
        tot += Nstar(x, s_list)
    for _ in range(1500):
        a, b = rand_interval(n, L, den)
        x = a + (b - a) * Fr(random.randrange(1, 1000), 1000)
        if len(Nset(a, b, s_list)) > Nstar(x, s_list):
            viol += 1
    print("  n=%d L=%d: MC int N* = %.4f (bound %.4f); violations of |N(J)|<=N*(x): %d"
          % (n, L, tot / T, 1 + n / L * (1 + 1 / math.log(2)), viol))
