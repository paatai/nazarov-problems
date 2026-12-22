# Curated by Paata Ivanisvili
"""Numerical checks for blind_reconstruction_A_twosided.md (Theorems 5, 6, 7; signs versus multipliers in [-1,1]).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_twosided.py [seed]
Needs a C compiler (cc), numpy, scipy.  The shared library is built in a temporary folder.

A weight is a nested tuple: a number is an interval on which w is constant, (a, b) are the two halves.
"""
import ctypes
import os
import random
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

here = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
subprocess.check_call(["cc", "-O3", "-shared", "-fPIC", "-o", tmp + "/grid.so", here + "/grid.c", "-lm"])
lib = ctypes.CDLL(tmp + "/grid.so")
F, I = ctypes.c_double, ctypes.c_int
A = np.ctypeslib.ndpointer(dtype=np.float64, flags="C")
lib.init.argtypes = [A, I, F, F]
lib.split.argtypes = [A, I, A, F, F, A, F, F]
lib.envelope.argtypes = [A, I, F, I]
lib.cone_violation.restype = F
lib.cone_violation.argtypes = [A, I, A, F, F, A, F, F]
lib.sweep.restype = F
lib.sweep.argtypes = [A, A, I, A, F, F, A, F, F, I, I]


class Node:
    """U_J on the lattice: f, mean M, minimum c, children"""

    def __init__(self, tree, C, N, tol=1e-13):
        self.C, self.N, self.f = C, N, np.zeros((N + 1, N + 1))
        if isinstance(tree, tuple):
            self.kids = [Node(t, C, N, tol) for t in tree]
            a, b = self.kids
            self.M, self.c = (a.M + b.M) / 2, min(a.c, b.c)
            lib.init(self.f, N, self.M, C * self.c)
            lib.split(self.f, N, a.f, a.M, C * a.c, b.f, b.M, C * b.c)
        else:
            self.kids, self.M, self.c = None, float(tree), float(tree)
            lib.init(self.f, N, self.M, C * self.c)
        lib.envelope(self.f, N, tol, 10**6)

    def args(self):
        return self.f, self.M, self.C * self.c


def xgrid(N):
    t = np.linspace(-1, 1, N + 1)
    u, v = np.meshgrid(t, t, indexing="ij")
    return (u + v) / 2, (u - v) / 2


def random_tree(h, rng):
    if h == 0:
        return rng.choice([1.0, 1.2, 1.5, 2.0, 3.0, 4.0, 6.0, 10.0])
    if rng.random() < 0.2:
        return random_tree(h - 1, rng)
    return random_tree(h - 1, rng), random_tree(h - 1, rng)


def x2_defect(n):
    """largest excess of f over its convex envelope on the lines x1 = const inside the square"""
    f, N, w = n.f, n.N, 0.0
    for s in range(2, 2 * N - 1):
        i = np.arange(max(0, s - N), min(N, s) + 1)
        a, st = f[i, s - i], []
        for k in range(len(a)):
            while len(st) >= 2 and (a[st[-1]] - a[st[-2]]) * (k - st[-2]) >= (a[k] - a[st[-2]]) * (st[-1] - st[-2]):
                st.pop()
            st.append(k)
        w = max(w, (a - np.interp(np.arange(len(a)), st, a[st])).max())
    return w


def largest_touching(n, rad, sample, rng):
    """largest t such that for some lattice point z in the open square there is an affine l with
    l(z) = f(z) and f(y) <= l(y) - t|y-z|^2 for all lattice points y with |y-z| <= rad (ball inside Omega_0)"""
    N, h = n.N, 2 / n.N
    R = int(round(rad / h * np.sqrt(2)))
    a, b = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij")
    k = (a * a + b * b <= R * R) & ((a != 0) | (b != 0))
    a, b = a[k], b[k]
    X1, X2 = xgrid(N)
    pts = [(i, j) for i in range(1, N) for j in range(1, N)
           if np.hypot(X1[i, j], max(0, 1 - abs(X2[i, j]))) > rad and X1[i, j] >= 0 and X2[i, j] >= 0]
    best = -np.inf
    for i, j in rng.sample(pts, min(sample, len(pts))):
        p, q = i + a, j + b
        inside = (p >= 0) & (p <= N) & (q >= 0) & (q <= N)
        y = np.where(inside, n.f[np.clip(p, 0, N), np.clip(q, 0, N)], n.M - n.C * n.c * np.abs(-1 + (p + q) / N))
        r = linprog([0, 0, -1], A_ub=np.c_[-a * h, -b * h, (a * a + b * b) * h * h / 2], b_ub=n.f[i, j] - y,
                    bounds=[(None, None)] * 2 + [(-1e4, 1e4)], method="highs")
        assert r.status == 0
        best = max(best, -r.fun)
    return best


def value_iteration(tree, C, N, cone, tol=1e-11):
    """independent computation, only by the recursion of Lemma 3.1; cone = 0: signs, cone = 1: [-1,1]"""
    f = np.zeros((N + 1, N + 1))
    if isinstance(tree, tuple):
        a, b = value_iteration(tree[0], C, N, cone, tol), value_iteration(tree[1], C, N, cone, tol)
        M, c = (a[1] + b[1]) / 2, min(a[2], b[2])
        lib.init(f, N, M, C * c)
        g = f.copy()
        lib.sweep(g, f, N, a[0], a[1], C * a[2], b[0], b[1], C * b[2], cone, 2 * N)
        f = g
    else:
        M = c = float(tree)
        lib.init(f, N, M, C * c)
    while True:
        g = f.copy()
        inc = lib.sweep(g, f, N, f, M, C * c, f, M, C * c, cone, N)
        f = g
        if inc < tol:
            return f, M, c


# ---------------------------------------------------------------------------------------------------------------
# Theorem 5 from the definitions: explicit sign data


def height(t):
    return 1 + max(height(t[0]), height(t[1])) if isinstance(t, tuple) else 0


def mean(t):
    return (mean(t[0]) + mean(t[1])) / 2 if isinstance(t, tuple) else t


def least(t):
    return min(least(t[0]), least(t[1])) if isinstance(t, tuple) else t


def expand(t, d):
    """array of length 2^d"""
    if isinstance(t, tuple):
        return np.concatenate([expand(t[0], d - 1), expand(t[1], d - 1)])
    return np.full(2**d, float(t))


def transform(phi, eps):
    """T_eps phi from the averages; eps[g][k] belongs to the k-th interval of generation g"""
    D = int(np.log2(len(phi)))
    av = [phi.reshape(2**g, -1).mean(axis=1) for g in range(D + 1)]
    out = np.zeros(len(phi))
    for g in range(D):
        out += np.repeat((av[g + 1] - np.repeat(av[g], 2)) * np.repeat(eps[g], 2), 2**(D - g - 1))
    return out


def a1_pairs(w):
    """the set of all pairs (mean, minimum) of w over dyadic intervals"""
    D = int(np.log2(len(w)))
    rows = [np.c_[w.reshape(2**g, -1).mean(axis=1), w.reshape(2**g, -1).min(axis=1)] for g in range(D + 1)]
    return {tuple(r) for r in np.unique(np.round(np.concatenate(rows), 9), axis=0).tolist()}


class SignPolicy:
    """tables of the best payoff with at most n sign moves inside the square; outside the square the
    explicit strategy of Lemma 3.2(C) is used (as in the proof, with the resolution that is left)"""

    def __init__(self, tree, C, N, steps):
        self.tree, self.C, self.N = tree, C, N
        self.M, self.c = mean(tree), least(tree)
        self.kids = [SignPolicy(t, C, N, steps) for t in tree] if isinstance(tree, tuple) else None
        f = np.zeros((N + 1, N + 1))
        lib.init(f, N, self.M, C * self.c)
        self.tab = [f]
        for _ in range(steps):
            f, k = self.tab[-1], self.kids
            g = f.copy()
            lib.sweep(g, f, N, f, self.M, C * self.c, f, self.M, C * self.c, 0, N)
            if k:
                g2 = g.copy()
                n = len(self.tab) - 1
                lib.sweep(g2, g, N, k[0].tab[n], k[0].M, C * k[0].c, k[1].tab[n], k[1].M, C * k[1].c, 0, 2 * N)
                g = g2
            self.tab.append(g)

    def value(self, n, i, j):
        N = self.N
        if 0 < i < N and 0 < j < N:
            return self.tab[n][i, j]
        return self.M - self.C * self.c * abs(-1 + (i + j) / N)

    def build(self, n, i, j, d, g, k, w, phi, eps):
        """write the strategy with start (i,j) on the k-th interval of generation g; 2^d cells"""
        N = self.N
        if not (0 < i < N and 0 < j < N) or self.tab[n][i, j] <= self.tab[0][i, j]:
            w[k * 2**d:(k + 1) * 2**d] = expand(self.tree, d)
            return concentrate(-1 + (i + j) / N, (i - j) / N, d, g, k, w, phi, eps)
        best = (-1e300,)
        for e in range(-2 * N, 2 * N + 1):
            for a, b, s in ((e, 0, 1), (0, e, -1)):
                if e and 0 <= i + a <= N and 0 <= i - a <= N and 0 <= j + b <= N and 0 <= j - b <= N:
                    t = (self.value(n - 1, i + a, j + b) + self.value(n - 1, i - a, j - b)) / 2
                    if t > best[0]:
                        best = (t, self, self, a, b, s)
                if self.kids:
                    p, q = self.kids
                    t = (p.value(n - 1, i + a, j + b) + q.value(n - 1, i - a, j - b)) / 2
                    if t > best[0]:
                        best = (t, p, q, a, b, s)
        t, p, q, a, b, s = best
        if t < self.tab[n][i, j] - 1e-12:  # the value was already reached with fewer moves
            return self.build(n - 1, i, j, d, g, k, w, phi, eps)
        eps[g][k] = s
        p.build(n - 1, i + a, j + b, d - 1, g + 1, 2 * k, w, phi, eps)
        q.build(n - 1, i - a, j - b, d - 1, g + 1, 2 * k + 1, w, phi, eps)


def concentrate(x1, x2, d, g, k, w, phi, eps):
    """strategy of Lemma 3.2(C) on the k-th interval of generation g: phi lives on one cell where w is minimal"""
    cell = slice(k * 2**d, (k + 1) * 2**d)
    m = k * 2**d + int(np.argmin(w[cell]))
    phi[cell] = 0.0
    phi[m] = 2**d * x1
    for r in range(d):
        eps[g + r][m >> (d - r)] = -1 if x1 * x2 >= 0 else 1


def multiplier_data(node, w, D, rng, share):
    """phi and eps in [-1,1] for the given weight w (no copies).  The moves are the best ones for U_J; with
    probability "share" (and always at the start) the best one among the moves with |eps| < 1.
    Outside the square: the strategy of Lemma 3.2(C)"""
    N = node.N
    eps, phi = [np.zeros(2**g) for g in range(D)], np.zeros(2**D)
    start = (rng.randrange(1, N), rng.randrange(1, N))
    used = []

    def go(g, k, i, j, n):
        if g == D or not (0 < i < N and 0 < j < N):
            return concentrate(-1 + (i + j) / N, (i - j) / N, D - g, g, k, w, phi, eps)
        p, q = n.kids if n.kids else (n, n)
        moves = [((p.f[i + a, j + b] + q.f[i - a, j - b]) / 2, a, b) for s in (-1, 1)
                 for a in range(0, s * (min(i, N - i) + 1), s) for b in range(0, s * (min(j, N - j) + 1), s) if a or b]
        inner = [t for t in moves if t[1] and t[2]]
        v, a, b = max(inner if inner and (g == 0 or rng.random() < share) else moves)
        eps[g][k] = (a - b) / (a + b)
        if a and b:
            used.append(eps[g][k])
        go(g + 1, 2 * k, i + a, j + b, p)
        go(g + 1, 2 * k + 1, i - a, j - b, q)

    go(0, 0, *start, node)
    return phi, eps, start, len(used)


def closed_form(u, v, C):
    """U_J for the constant weight 1 and C > 2 (Section 9 of the report); u = x1+x2, v = x1-x2, exact for fractions"""
    a, b = abs(u + v) / 2, abs(u - v) / 2
    if a + b >= 1:
        return 1 - C * a
    if b <= a:
        return (2 - C) * a - a * a + b * b
    if b - a <= 1 - 2 / C:
        return 2 * a / (1 + a - b) - C * a
    return (1 - C * (1 - b) / 2)**2 - C * C * a * a / 4


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    t0 = time.time()
    print("seed %d" % seed, flush=True)

    print("1. constant weight 1: error of the closed form (C <= 2: 1-C/2+(C/2)(x2^2-x1^2))")
    for C in (0.5, 1.0, 2.0):
        n = Node(1.0, C, 80)
        X1, X2 = xgrid(80)
        print("   C=%.1f  %.1e" % (C, np.abs(n.f - (1 - C / 2 + C / 2 * (X2**2 - X1**2))).max()))

    print("2. inequality (5.1) of Lemma 5.1 on random trees, all lattice moves of the cone, N=24")
    w1 = w2 = -1.0
    w3 = 0.0
    m = 0
    for h in (0, 1, 2, 3, 4):
        for _ in range(12):
            n = Node(random_tree(h, rng), rng.choice([0.3, 0.7, 1, 1.5, 2, 2.2, 2.5, 3, 3.5, 4, 5, 6, 8]), 24)
            w1 = max(w1, lib.cone_violation(n.f, 24, *n.args(), *n.args()))
            if n.kids:
                w2 = max(w2, lib.cone_violation(n.f, 24, *n.kids[0].args(), *n.kids[1].args()))
            w3 = max(w3, x2_defect(n))
            m += 1
    print("   %d trees: largest (f(x+y)+f(x-y))/2-f(x) = %.1e, largest (f_+(x+y)+f_-(x-y))/2-f(x) = %.1e" % (m, w1, w2))
    print("   largest defect of convexity in x2 on the same trees: %.1e" % w3)

    print("3. value iteration: signs versus [-1,1], N=16")
    w1 = w2 = 0.0
    for h in (1, 2, 2, 3, 3, 4, 4):
        tr, C = random_tree(h, rng), rng.choice([0.7, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0])
        s, k, e = value_iteration(tr, C, 16, 0)[0], value_iteration(tr, C, 16, 1)[0], Node(tr, C, 16).f
        w1, w2 = max(w1, np.abs(s - k).max()), max(w2, np.abs(s - e).max())
    print("   max|signs-[-1,1]| = %.1e, max|signs-envelope computation| = %.1e" % (w1, w2))

    print("4. no strict touching: largest t (radius 0.2), 60 points for each tree, N = 20, 40, 80")
    for tr, C in [(1.0, 3.0), (((1.0, 1.0), (1.0, 2.0)), 4.0), (((2.0, 2.0), (2.0, 3.0)), 2.5)] + [
            (random_tree(h, rng), rng.choice([1.0, 2.0, 3.0, 4.0, 6.0])) for h in (2, 3, 4)]:
        print("   C=%.1f  " % C + "  ".join("%.1e" % largest_touching(Node(tr, C, N), 0.2, 60, rng) for N in (20, 40, 80)))

    print("5. convexity in x2 fails: weight (1,1,1,2), C=4, defect for N = 40, 80, 160, 320")
    print("   " + "  ".join("%.3e" % x2_defect(Node(((1.0, 1.0), (1.0, 2.0)), 4.0, N)) for N in (40, 80, 160, 320)))
    print("   the same for the constant weight 1: " + "  ".join("%.1e" % x2_defect(Node(1.0, 4.0, N)) for N in (40, 80, 160)))

    print("6. Theorem 5 from the definitions: data with multipliers in [-1,1] and explicit sign data")
    N, steps, D, D0, cnt, inner = 8, 9, 14, 10, 0, 0
    gaps = []
    trees = [1.0, (1.0, 3.0), ((1.0, 1.0), (1.0, 2.0)), ((2.0, 5.0), (3.0, 1.0)), (((1.0, 4.0), 2.0), (6.0, (1.5, 3.0)))]
    for tr in trees:
        w0, wD = expand(tr, D0), expand(tr, D)
        for C in (0.8, 2.0, 3.0, 5.0):
            pol, node = SignPolicy(tr, C, N, steps), Node(tr, C, N)
            for r in range(9):
                phi, eps, (i, j), m = multiplier_data(node, w0, D0, rng, 0.1 * (r % 3))
                y0 = (i - j) / N
                psi = y0 + transform(phi, eps)
                P0 = (w0 * ((np.abs(psi) >= 1 - 1e-9) - C * np.abs(phi))).mean()
                inner += m
                w, ph, ep = np.zeros(2**D), np.zeros(2**D), [np.ones(2**g) for g in range(D)]
                pol.build(steps, i, j, D, 0, 0, w, ph, ep)
                ps = y0 + transform(ph, ep)
                P1 = (w * ((np.abs(ps) >= 1 - 1e-9) - C * np.abs(ph))).mean()
                assert np.array_equal(np.sort(w), np.sort(wD)) and a1_pairs(w) == a1_pairs(wD)
                assert abs(ph.mean() - phi.mean()) < 1e-9 and all(set(np.unique(e)) <= {-1.0, 1.0} for e in ep)
                assert P1 <= node.f[i, j] + 1e-9
                gaps.append((P0 - P1, node.f[i, j] - P1, node.f[i, j] - P0))
                cnt += 1
    g = np.array(gaps)
    print("   %d cases, %d moves with |eps| < 1; distribution, A_1 data and mean of phi: exact" % (cnt, inner))
    print("   largest payoff(multipliers)-payoff(signs): %.1e;  U_J-payoff(signs): max %.1e;  U_J-payoff(multipliers): min %.1e, median %.1e"
          % (g[:, 0].max(), g[:, 1].max(), g[:, 2].min(), np.median(g[:, 2])))
    print("7. the weight has to change: w = (1,2), C = 5, x = (1/4,-5/12), w~ = w (the first move is a split); exact arithmetic")
    q = Fraction
    for C in (4, 5, 8):
        n = Node(1.0, C, 80)
        e = max(abs(n.f[i, j] - float(closed_form(q(2 * i, 80) - 1, q(2 * j, 80) - 1, q(C)))) for i in range(81) for j in range(81))
        print("   closed form for the constant weight, C=%d: max error on the lattice %.1e" % (C, e))
    u, v = q(1, 4) - q(5, 12), q(1, 4) + q(5, 12)

    def pay(k, l):
        return (closed_form(u + k, v + l, q(5)) + 2 * closed_form(u - k, v - l, q(5))) / 2

    r = [q(i, 120) for i in range(-360, 361)]
    print("   signs: moves in u: max %.5f (bound -34/45 = %.5f), moves in v: max %s" % (max(pay(k, q(0)) for k in r), -34 / 45, max(pay(q(0), l) for l in r)))
    print("   multiplier -3/5, y = (5/24,-1/8): %s" % pay(q(1, 12), q(1, 3)))
    print("time %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
