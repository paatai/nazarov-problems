"""Curated by Paata Ivanisvili.

Sanity check (evidence only), blind reconstruction A of target beurling-sharp.
Trigonometric polynomials P(x) = c*prod_i |sin((x-c_i)/2)|^{k_i} with real zeros c_i of multiplicity k_i, sum k_i = 2N, sup|P| = 1.
Between neighbouring zeros log|P| is concave, so |{|P| <= e^{-s}}| is computed to machine precision by bisection in log-distance to the zeros
(measures of order e^{-300} are resolved).  Tests: Theorem 1 (2.1), Theorem 2, Theorem 5, for one polynomial (f = P, N(Lam) = N).
"""
import numpy as np

rng = np.random.default_rng(148)


class RealZeroPoly:
    def __init__(self, c, k):
        o = np.argsort(c)
        self.c, self.k = np.asarray(c, float)[o], np.asarray(k, float)[o]
        self.m = len(self.c)
        self.tmax, self.vmax = [], []
        for i in range(self.m):
            g = self.gap(i)
            lo, hi = 0.0, g
            for _ in range(200):
                a, b = lo + (hi - lo) * 0.381966, lo + (hi - lo) * 0.618034
                if self.L(i, a) < self.L(i, b):
                    lo = a
                else:
                    hi = b
            t = (lo + hi) / 2
            self.tmax.append(t)
            self.vmax.append(self.L(i, t))
        self.top = max(self.vmax)

    def gap(self, i):
        return self.c[(i + 1) % self.m] - self.c[i] + (2 * np.pi if i == self.m - 1 else 0.0)

    def L(self, i, t, from_right=False):
        """log|P| at distance t from the left zero (or from the right zero) of gap i"""
        g = self.gap(i)
        s = 0.0
        for j in range(self.m):
            if from_right:
                r = (i + 1) % self.m
                d = t if j == r else (self.c[r] - self.c[j]) - t
            else:
                d = t if j == i else (self.c[i] - self.c[j]) + t
            s += self.k[j] * np.log(abs(np.sin(d / 2)) + 1e-320)
        return s

    def measure(self, s):
        tot = 0.0
        for i in range(self.m):
            g = self.gap(i)
            if self.vmax[i] - self.top <= -s:
                tot += g
                continue
            for side, tm in ((False, self.tmax[i]), (True, g - self.tmax[i])):
                lo, hi = np.log(1e-300), np.log(max(tm, 1e-300))
                for _ in range(90):
                    mid = (lo + hi) / 2
                    if self.L(i, np.exp(mid), side) - self.top <= -s:
                        lo = mid
                    else:
                        hi = mid
                tot += np.exp(lo)
        return tot


def main(trials=260):
    w = {"thm1": -1e9, "thm2": -1e9, "thm5": -1e9}
    cnt = dict.fromkeys(w, 0)
    for _ in range(trials):
        N = int(rng.integers(1, 30))
        d = 2 * N
        q = int(rng.integers(1, min(d, 7) + 1))
        k = np.ones(q) + rng.multinomial(d - q, rng.dirichlet(np.ones(q) * 0.5))
        c = np.sort(rng.uniform(-np.pi, np.pi, q))
        if rng.random() < 0.6 and q > 1:
            c = c[0] + (c - c[0]) * 10.0 ** rng.uniform(-3, 0)
        P = RealZeroPoly(c, k)
        for _ in range(8):
            s = float(rng.uniform(5, 5 + 8 * N))
            Lam = float(s * np.exp(rng.uniform(np.log(1.1), np.log(40))))
            ms, ml = P.measure(s), P.measure(Lam)
            if ml <= 1e-290 or ms >= 2 * np.pi - 1e-9:
                continue
            for eps in (0.05, 0.3, 1.0):
                h = min(1.0, eps * s / N)
                if ms <= h / 4:
                    p1 = Lam / ((1 + eps) * (s + 2))
                    w["thm1"] = max(w["thm1"], np.log(ml) - np.log(15 * h) - p1 * np.log(2 * ms / h))
                    cnt["thm1"] += 1
            if Lam >= 17 * s:
                h = min(1.0, s / N)
                w["thm2"] = max(w["thm2"], (ml + min(ml, h) / 8) / ms)
                cnt["thm2"] += 1
            if Lam >= 8 * s and ms <= 1 / 30:
                v = min(Lam / s, Lam / (N * np.sqrt(ms))) * np.log(1 / ms) / 12 / np.log(1 / ml)
                w["thm5"] = max(w["thm5"], v)
                cnt["thm5"] += 1
    print("number of tests:", cnt)
    print("Theorem 1: max log(lhs/rhs) = %.3f (must be <= 0)" % w["thm1"])
    print("Theorem 2: max (mu(Lam)+min(mu(Lam),h)/8)/mu(s) = %.4f (must be <= 1)" % w["thm2"])
    print("Theorem 5: max rhs/lhs = %.4f (must be <= 1)" % w["thm5"])


if __name__ == "__main__":
    main()
