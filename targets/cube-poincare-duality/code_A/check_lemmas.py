# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only, not part of the proof) of the estimates in Part II of constructor_A.md.

Part 1: Lemmas 8.1-8.4 and steps (i)-(iv) of the proof of Theorem H (Part II) on random and adversarial Hilbert-valued data (H = R^d, d <= 3).
        Every printed ratio (lhs)/(allowed rhs) must be <= 1.
Part 2: the deficit estimate at the end of the proof of Theorem H at delta = 1e-3: the quotient
        (E|g|^q - E|T^g|^q) / (delta/200 s^{q-4} Var|L|^2 + (1/7) E max(s,|k|)^delta |k|^2)
        is minimised numerically; every printed value must be >= 1.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)
CS = 2 + np.pi / 2


def wht(a):
    a = a.copy()
    h, n = 1, a.shape[0]
    while h < n:
        a = a.reshape((n // (2 * h), 2, h) + a.shape[1:])
        a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape((n,) + a.shape[3:])
        h *= 2
    return a


class Cube:
    def __init__(self, n):
        self.n, self.N = n, 1 << n
        idx = np.arange(self.N)
        self.level = np.array([bin(i).count("1") for i in idx])
        self.has = np.array([[(i >> j) & 1 for j in range(n)] for i in idx], dtype=float)
        self.X = 1 - 2 * self.has
        inv = np.zeros(self.N)
        inv[1:] = 1.0 / self.level[1:]
        self.mult = np.hstack([(self.level == 0).astype(float)[:, None], self.has * inv[:, None]])

    def That(self, g):                       # (N, d) -> (N, 1+n, d)
        c = wht(g) / self.N
        return wht(self.mult[:, :, None] * c[:, None, :])

    def proj(self, g, cond):
        c = wht(g) / self.N
        return wht(np.where(cond(self.level)[:, None], c, 0.0))


def nrm(a):
    return np.sqrt((a.reshape(a.shape[0], -1) ** 2).sum(axis=1))


def Phi(alpha, r, d):
    return np.maximum(alpha, r) ** d * r ** 2


def lemma1(delta, trials=300000):
    q = 2 + delta
    dim = 3
    A = rng.standard_normal((trials, dim)) * np.exp(rng.uniform(-8, 8, (trials, 1)))
    B = rng.standard_normal((trials, dim)) * np.exp(rng.uniform(-8, 8, (trials, 1)))
    t = trials // 3
    B[:t] = -A[:t] * rng.uniform(0.5, 2, (t, 1))
    a, b, s = nrm(A), nrm(B), nrm(A + B)
    G = s ** q - a ** q - q * a ** (q - 2) * (A * B).sum(axis=1)
    R = np.maximum(a, b) ** delta * b ** 2
    ok = R > 1e-6 * (s ** q + a ** q)        # keep pairs where the cancellation is harmless
    return (G[ok] / R[ok]).min(), (G[ok] / R[ok]).max()


def sample(cube, d):
    N, t = cube.N, rng.integers(5)
    if t == 0:
        return rng.standard_normal((N, d))
    if t == 1:
        return rng.standard_t(1.2, size=(N, d))
    if t == 2:
        g = np.zeros((N, d))
        g[rng.integers(N, size=3)] = rng.standard_normal((3, d)) * 10 ** rng.uniform(-2, 3)
        return g
    if t == 3:
        return np.exp(rng.uniform(-12, 3, (N, 1))) * rng.standard_normal((N, d))
    return (cube.X @ rng.standard_normal((cube.n, d))) ** 3


def part1():
    for delta in [1e-5, 1e-3, 1e-2, 0.1, 0.25]:
        lo, hi = lemma1(delta)
        print(f"Lemma 8.1  delta={delta:g}: Gamma/R in [{lo:.6f}, {hi:.6f}]  allowed [{1-4*delta:.6f}, {1+4*delta:.6f}]")
    for n in [2, 3, 5, 7]:
        cube = Cube(n)
        w = dict.fromkeys(["2b", "3", "v<=2", "F^4", "4a", "4b", "4c", "(i)", "(ii)", "(iv)"], 0.0)
        for it in range(600):
            d = int(rng.integers(1, 4))
            g = sample(cube, d)
            k = cube.proj(g, lambda L: L >= 2)
            B = cube.That(k)
            w["2b"] = max(w["2b"], nrm(B).max() / ((1 + np.pi / 2) * nrm(g).max()))
            dl = float(rng.choice([1e-5, 1e-3, 1e-2, 0.1, 0.25, 1.0, 3.0]))
            al = float(np.exp(rng.uniform(-10, 4))) * nrm(g).mean()
            w["3"] = max(w["3"], Phi(al, nrm(B), dl).mean() / (0.5 * CS ** dl * Phi(al, nrm(g), dl).mean()))
            a = rng.standard_normal((n, d))
            if it % 2:
                a *= np.exp(rng.uniform(-9, 0))
                a[0] = rng.standard_normal(d)
            m = rng.standard_normal(d) * np.exp(rng.uniform(-6, 6))
            if it % 5 == 0:
                m = -a[0]
            if it % 7 == 0:
                m = 0 * m
            L = m[None, :] + cube.X @ a
            s = np.sqrt((a ** 2).sum() + (m ** 2).sum())
            r = nrm(L) / s
            F = r ** 2 - 1
            v = (F ** 2).mean()
            w["v<=2"] = max(w["v<=2"], v / 2)
            if v > 1e-12:
                w["F^4"] = max(w["F^4"], (F ** 4).mean() / (81 * v * v))
                for dd in (1e-2, 0.1, 1.0):
                    if v > 1e-6:
                        w["4a"] = max(w["4a"], dd * v / 55 / ((r ** (2 + dd)).mean() - 1))
                    w["4b"] = max(w["4b"], ((r ** dd - 1) ** 2 * r ** 2).mean() / (3.69 * dd ** 2 * v))
                w["4c"] = max(w["4c"], (r < 0.25).mean() / (1.14 * v))
            dl = float(rng.choice([1e-4, 5e-4, 1e-3]))
            q = 2 + dl
            kk = k * np.exp(rng.uniform(-9, 3)) * s / (nrm(k).mean() + 1e-300)
            Y = Phi(s, nrm(kk), dl).mean()
            A = cube.That(L)
            BB = cube.That(kk)

            def Gam(P, Q):
                return (nrm(P + Q) ** q - nrm(P) ** q - q * nrm(P) ** (q - 2) * (P * Q).reshape(P.shape[0], -1).sum(axis=1)).mean()

            if Y > 1e-9 * s ** q:
                w["(i)"] = max(w["(i)"], Gam(A, BB) / (0.5 * (1 + 4 * dl) * CS ** dl * Y))
                low = (1 - 4 * dl) * dl ** dl * Y - 1.14 * dl ** 2 * s ** q * v
                w["(ii)"] = max(w["(ii)"], low / Gam(L, kk))
                cr = q * abs((nrm(L) ** dl * (L * kk).sum(axis=1)).mean())
                w["(iv)"] = max(w["(iv)"], cr / (Y / 3 + 11.1 * dl ** 2 * s ** q * v))
        print(f"n={n}: " + "  ".join(f"{key} {val:.4f}" for key, val in w.items()), flush=True)


def quotient(vec, cube, delta):
    q = 2 + delta
    g = vec[:, None]
    L = cube.proj(g, lambda lv: lv <= 1)
    k = g - L
    s = np.sqrt((L ** 2).mean())
    if s == 0:
        return np.inf
    num = (np.abs(g) ** q).mean() - (nrm(cube.That(g)) ** q).mean()
    den = delta / 200 * s ** (q - 4) * np.var(L ** 2) + Phi(s, np.abs(k), delta).mean() / 7
    return num / den


def part2():
    delta = 1e-3
    for n in [2, 3, 4, 5]:
        cube = Cube(n)
        best = np.inf
        for it in range(60 if n < 5 else 25):
            g0 = cube.X @ rng.standard_normal(n) + rng.standard_normal() + 10 ** rng.uniform(-3, 0.5) * rng.standard_normal(cube.N)
            res = minimize(quotient, g0, args=(cube, delta), method="L-BFGS-B", options={"maxiter": 200, "eps": 1e-7})
            best = min(best, res.fun)
        print(f"deficit estimate, delta=1e-3, n={n}: minimal quotient found {best:.4f}", flush=True)


if __name__ == "__main__":
    part1()
    part2()
