# Curated by Paata Ivanisvili
"""Auditor's checks of the remaining statements of constructor_A.md (own code; evidence, except where marked exact).

 (1) Part II: Lemmas 8.1, 8.2(b), 8.3, 8.4 and Theorem H on random and adversarial data with values in R^d, d <= 3.
     Every printed quotient (left side)/(right side) must be <= 1.
 (2) Final constants of the proof of Theorem H in interval-free but monotone form: both brackets at delta = 1e-3.
 (3) Section 9, item 1 (exact rational arithmetic): the strong form fails for q = 6, n = 2.
 (4) Lemma 4.1: exact interpolation for random linear maps that satisfy both endpoint hypotheses.
 (5) Item E': R_p(f_*) for the odd function f_* of the paper (114 integers), p in [1,1.1122], and p = 4/3 as a consistency check.
"""
import os
from fractions import Fraction as Fr
from itertools import product
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln

rng = np.random.default_rng(424242)
HERE = os.path.dirname(os.path.abspath(__file__))


def had(n):
    H = np.array([[1.0]])
    for _ in range(n):
        H = np.block([[H, H], [H, -H]])
    return H


class Cube:
    def __init__(self, n):
        self.n, self.N, self.H = n, 1 << n, had(n)
        i = np.arange(self.N)
        self.lev = np.array([bin(k).count("1") for k in i])
        has = np.stack([(i >> j) & 1 for j in range(n)]).astype(float)
        self.mult = np.vstack([(self.lev == 0).astype(float)[None], has / np.maximum(self.lev, 1)])
        self.X = np.stack([1 - 2 * ((i >> j) & 1) for j in range(n)]).astype(float)

    def That(self, g):                                 # (N,d) -> (1+n,N,d)
        c = self.H @ g / self.N
        return np.einsum("ab,jb,bd->jad", self.H, self.mult, c, optimize=True)

    def proj(self, g, keep):
        c = self.H @ g / self.N
        return self.H @ (c * keep[:, None])


def nr(a, ax=-1):
    return np.sqrt((np.abs(a) ** 2).sum(axis=ax))


def nrT(V):
    return np.sqrt((V ** 2).sum(axis=(0, 2)))


def part1():
    w = {}

    def rec(k, v):
        w[k] = max(w.get(k, 0.0), float(v))
    # Lemma 8.1
    for _ in range(400):
        A = rng.standard_normal((500, 3)) * 10 ** rng.uniform(-3, 3, (500, 1))
        B = rng.standard_normal((500, 3)) * 10 ** rng.uniform(-3, 3, (500, 1))
        B[:200] = -A[:200] * rng.uniform(0.3, 3, (200, 1)) + 1e-3 * rng.standard_normal((200, 3)) * nr(A[:200])[:, None]
        d = rng.choice([1e-3, 1e-2, 0.1, 0.25])
        q = 2 + d
        G = nr(A + B) ** q - nr(A) ** q - q * nr(A) ** (q - 2) * (A * B).sum(1)
        M = np.maximum(nr(A), nr(B)) ** d * nr(B) ** 2
        ok = M > 1e-5 * (nr(A) ** q)
        rec("8.1 upper", (G[ok] / ((1 + 4 * d) * M[ok])).max())
        if d < 0.25:
            rec("8.1 lower", ((1 - 4 * d) * M[ok] / G[ok]).max())
    Cs = 2 + np.pi / 2
    for n in (2, 3, 4, 6):
        Q = Cube(n)
        hi = (Q.lev >= 2).astype(float)
        for t in range(500):
            dim = int(rng.integers(1, 4))
            g = [rng.standard_normal((Q.N, dim)), rng.standard_t(1.2, size=(Q.N, dim)), np.sign(rng.standard_normal((Q.N, dim))),
                 np.exp(rng.uniform(-9, 3, (Q.N, 1))) * rng.standard_normal((Q.N, dim))][t % 4]
            T2 = Q.That(Q.proj(g, hi))
            rec("8.2(b)", nrT(T2).max() / ((1 + np.pi / 2) * nr(g).max()))
            for d in (1e-3, 0.1, 1.0, 4.0):
                al = nr(g).mean() * 10 ** rng.uniform(-3, 2) * (t % 5 > 0)
                L = (np.maximum(al, nrT(T2)) ** d * nrT(T2) ** 2).mean()
                R = 0.5 * Cs ** d * (np.maximum(al, nr(g)) ** d * nr(g) ** 2).mean()
                rec("8.3", L / R)
            # Lemma 8.4
            a = rng.standard_normal((n, dim)) * 10 ** rng.uniform(-3, 1, (n, 1))
            m = rng.standard_normal(dim) * 10 ** rng.uniform(-3, 2) if t % 3 else -a[0]
            Lf = m[None] + Q.X.T @ a
            y = nr(Lf) / np.sqrt((Lf ** 2).sum(1).mean())
            v = ((y ** 2 - 1) ** 2).mean()
            rec("8.4 v<=2", v / 2)
            if v > 1e-9:
                rec("8.4(c)", (y < 0.25).mean() / (1.14 * v))
                for d in (0.01, 0.3, 1.0):
                    rec("8.4(b)", ((y ** d - 1) ** 2 * y ** 2).mean() / (3.69 * d * d * v))
                    if v > 1e-5:
                        rec("8.4(a)", (d * v / 55) / ((y ** (2 + d)).mean() - 1))
            # Theorem H and the final lower bound
            for d in (1e-3, 5e-4):
                q = 2 + d
                k = Q.proj(g, hi) * 10 ** rng.uniform(-3, 2)
                f = Lf + k
                s = np.sqrt((Lf ** 2).sum(1).mean())
                gain = (nr(f) ** q).mean() - (nrT(Q.That(f)) ** q).mean()
                Y = (np.maximum(s, nr(k)) ** d * nr(k) ** 2).mean()
                low = d / 200 * s ** q * v + Y / 7
                if low > 1e-10 * (nr(f) ** q).mean():
                    rec("Theorem H, final lower bound", low / gain)
    for k, v in w.items():
        assert v <= 1 + 1e-7, (k, v)
        print(f"(1) {k:30s} largest quotient {v:.6f}")


def part2():
    d = 1e-3
    b1 = 1 / 55 - (11.1 + 1.14) * d
    b2 = (1 - 4 * d) * d ** d - 1 / 3 - 0.5 * (1 + 4 * d) * (2 + np.pi / 2) ** d
    print(f"(2) brackets at delta = 1e-3: {b1:.6f} (needs >= 1/200), {b2:.6f} (needs >= 1/7 = {1/7:.6f});  q(p=1.9991) = {1.9991/0.9991:.6f} < 2.001")
    assert b1 >= 1 / 200 and b2 >= 1 / 7 and 1.9991 / 0.9991 < 2.001


def part3():
    g = {(1, 1): Fr(19, 20), (1, -1): Fr(1), (-1, 1): Fr(-1), (-1, -1): Fr(19, 20)}
    pts = list(product((1, -1), repeat=2))
    m = sum(g.values()) / 4
    c1, c2, c12 = (sum(g[x] * h(x) for x in pts) / 4 for h in (lambda x: x[0], lambda x: x[1], lambda x: x[0] * x[1]))
    lhs = sum((m ** 2 + (c1 * x[0] + c12 * x[0] * x[1] / 2) ** 2 + (c2 * x[1] + c12 * x[0] * x[1] / 2) ** 2) ** 3 for x in pts) / 4
    rhs = sum(v ** 6 for v in g.values()) / 4
    print(f"(3) exact: E(|Eg|^2+|Tg|^2)^3 = {lhs} = {float(lhs):.6f} > E g^6 = {rhs} = {float(rhs):.6f}: {lhs > rhs}")
    assert lhs == Fr(28611750787, 32768000000) and rhs == Fr(111045881, 128000000) and lhs > rhs


def part4():
    worst = 0
    for t in range(60):
        nx, ny, e = 4, 3, 2
        mu, nu = rng.random(nx) + 0.1, rng.random(ny) + 0.1
        R = rng.standard_normal((ny, e, nx))

        def quot(g, q):
            V = np.einsum("yex,x->ye", R, g)
            return ((nu @ nr(V) ** q) / (mu @ np.abs(g) ** q)) ** (1 / q)

        def norm(q):
            return max(-minimize(lambda g: -quot(g, q), rng.standard_normal(nx), method="BFGS").fun for _ in range(14))
        R = R / max(norm(2), norm(4)) if t % 2 == 0 else R * 1.0
        c = max(norm(2), norm(4))
        for q in (2.3, 3.0, 3.6):
            worst = max(worst, norm(q) / c)
    print(f"(4) Lemma 4.1: largest ratio ||R||_q / max(||R||_2, ||R||_4) over 60 random maps {worst:.6f} (must be <= 1)")
    assert worst <= 1 + 1e-6


def part5():
    path = os.path.join(HERE, "..", "..", "..", "paper", "poincare-cube-lp", "code", "r5_F_n20001.txt")
    Nj = [int(t) for t in open(path).read().replace(",", " ").split() if t.strip().lstrip("-").isdigit()]
    if len(Nj) != 114:
        Nj = Nj[-114:]
    n, m = 20001, 10000
    F = np.zeros(n + 1)
    F[m + 1:m + 115] = np.array(Nj) / 1e6
    F[m + 115:] = 1
    F[:m + 1] = -F[::-1][:m + 1]
    k = np.arange(n + 1)
    assert np.all(F == -F[::-1])
    w = np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2))
    d = np.diff(F)
    g2 = np.zeros(n + 1)
    g2[1:] += k[1:] * d ** 2 / 4
    g2[:-1] += (n - k[:-1]) * d ** 2 / 4
    out = []
    for p in (1.0, 1.05, 1.11, 1.1122, 4 / 3, 1.7):
        out.append((p, float((w @ g2 ** (p / 2)) / (w @ np.abs(F) ** p))))
    print("(5) f_* is odd, E f_* = %.1e;  R_p(f_*):" % (w @ F), "  ".join(f"p={p:.4f}: {r:.6f}" for p, r in out))
    assert all(r < 1 for p, r in out if p <= 1.1122) and all(r > 1 for p, r in out if p >= 4 / 3 - 1e-9)


if __name__ == "__main__":
    part2()
    part3()
    part5()
    part4()
    part1()
    print("ALL CHECKS PASSED")
