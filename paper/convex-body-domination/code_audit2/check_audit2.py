"""Independent numerical checks for AUDIT_paper_2.md (evidence only, not proofs).

Single-threaded. Run: python3 check_audit2.py > check_audit2.out

A. Corollary 4.4, Lemma 4.6(1) and the pointwise majorants of Proposition 4.7, for both examples, n = 3 (L = 3) and
   n = 4 (L = 4), on random and adversarial intervals: exact P_{1,1} (n = 3: maximum over the vertices of one zonotope of
   the support function of the other), exact P_{2,2} (Gram matrices) and exact P^pw (cell measures).
B. Lemma 4.6(3): exact integral of N* over [0,1) for n = 3, 4 (N* is constant on the cells of mesh s_n/4) and Monte Carlo
   for n = 5, ..., 8, against 1 + (n/L)(1 + 1/ln 2).
C. Lemma 4.9 by two methods not used in code/: the Fourier series of the periodic pairing, and direct quadrature of
   <HW, V> from H1_[c,d)(x) = (1/pi) log|(x-c)/(x-d)|.
D. Remark 6.4: 2 c_n^{-1} |B_n|^{-1/n} / (n/sqrt e) -> 1, and M*(AK) >= 2 |B_n|^{-1/n} r(AK) for random A (K the cube).
"""

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import itertools
import math

import mpmath
import numpy as np

RNG = np.random.default_rng(20261207)
PATTERNS = {
    "S": ((1, -1, 0, 0), (0, 0, 1, -1)),
    "H": ((1, 0, -1, 0), (0, 1, 0, -1)),
}


def rho(L):
    return 0.75 + 2.0 ** (-L - 1) + 1.0 / (2 * (2 ** L - 1))


class Example:
    def __init__(self, name, n):
        self.n = n
        self.L = max(n, 3)
        self.s = [2.0 ** (-self.L * k) for k in range(1, n + 1)]
        self.h = self.s[-1] / 4
        self.ncell = 2 ** (self.L * n + 2)
        c = np.arange(self.ncell, dtype=np.int64)
        pf, pg = PATTERNS[name]
        pf, pg = np.array(pf), np.array(pg)
        F = np.zeros((self.ncell, n), dtype=np.int64)
        G = np.zeros((self.ncell, n), dtype=np.int64)
        for k in range(1, n + 1):
            q = (c >> (self.L * (n - k))) & 3
            F[:, k - 1] = pf[q]
            G[:, k - 1] = pg[q]
        self.F, self.G = F, G
        base = 3 ** np.arange(n)
        self.fcode = ((F + 1) * base).sum(axis=1)
        self.gcode = ((G + 1) * base).sum(axis=1)
        self.vecs = np.array(list(itertools.product([-1, 0, 1], repeat=n)))[:, ::-1]
        # vecs[code] is the vector with that code (first coordinate least significant)
        codes = ((self.vecs + 1) * base).sum(axis=1)
        order = np.argsort(codes)
        self.vecs = self.vecs[order]
        self.zero_code = int(((np.zeros(n, dtype=np.int64) + 1) * base).sum())

    def weights(self, a, b):
        """Cell weights |I cap cell|/|I| for I = [a, b), and the weight of the complement of [0,1)."""
        lo, hi = max(a, 0.0), min(b, 1.0)
        w = np.zeros(self.ncell)
        if hi > lo:
            i0, i1 = int(math.floor(lo / self.h)), min(int(math.ceil(hi / self.h)), self.ncell)
            idx = np.arange(i0, i1)
            left = np.maximum(idx * self.h, lo)
            right = np.minimum((idx + 1) * self.h, hi)
            w[i0:i1] = np.maximum(right - left, 0.0)
        out = (b - a) - w.sum()
        return w / (b - a), max(out, 0.0) / (b - a)

    def class_measures(self, w, wout):
        mu = np.bincount(self.fcode, weights=w, minlength=3 ** self.n)
        nu = np.bincount(self.gcode, weights=w, minlength=3 ** self.n)
        mu[self.zero_code] += wout
        nu[self.zero_code] += wout
        return mu, nu

    def P11(self, mu, nu):
        U = self.vecs[mu > 1e-15]
        mw = mu[mu > 1e-15]
        gens = {}
        for v, m in zip(self.vecs, nu):
            if m <= 1e-15 or not v.any():
                continue
            key = tuple(v) if tuple(v) > tuple(-v) else tuple(-v)
            gens[key] = gens.get(key, 0.0) + m
        if not gens:
            return 0.0
        V = np.array(list(gens.keys()), dtype=float) * np.array(list(gens.values()))[:, None]
        signs = np.array(list(itertools.product([1.0, -1.0], repeat=len(V) - 1)))
        signs = np.hstack([np.ones((len(signs), 1)), signs]) if len(V) > 1 else np.ones((1, 1))
        B = signs @ V
        return float((np.abs(B @ U.T.astype(float)) @ mw).max())

    def P22(self, w):
        Fm, Gm = self.F.astype(float), self.G.astype(float)
        Gr = (Fm * w[:, None]).T @ Fm
        Hr = (Gm * w[:, None]).T @ Gm
        ev, Q = np.linalg.eigh(Gr)
        Gh = (Q * np.sqrt(np.maximum(ev, 0))) @ Q.T
        ev2, Q2 = np.linalg.eigh(Hr)
        Hh = (Q2 * np.sqrt(np.maximum(ev2, 0))) @ Q2.T
        return float(np.linalg.norm(Gh @ Hh, 2))

    def Ppw(self, mu, nu):
        return float(mu @ np.abs(self.vecs @ self.vecs.T) @ nu)

    def Nset(self, a, b):
        lo, hi = max(a, 0.0), min(b, 1.0)
        t = hi - lo
        out = 0
        for sk in self.s:
            m = sk / 4
            if sk > 4 * t and math.floor(lo / m) + 1 <= math.ceil(hi / m) - 1:
                out += 1
        return out

    def Nstar(self, x):
        best = 0
        for j in range(self.n):
            m = self.s[j] / 4
            d = abs(x - m * round(x / m))
            best = max(best, sum(1 for k in range(j, self.n) if self.s[k] > 4 * d))
        return best


def random_intervals(ex, count):
    out = []
    for _ in range(count):
        mode = RNG.integers(4)
        if mode == 0:
            a, b = np.sort(RNG.uniform(0, 1, 2))
        elif mode == 1:
            k = RNG.integers(ex.n)
            m = ex.s[k] / 4
            p = m * RNG.integers(0, int(round(1 / m)) + 1)
            j = RNG.integers(ex.n)
            a, b = p - RNG.uniform(0, 1) * ex.s[j], p + RNG.uniform(0, 1) * ex.s[j]
        elif mode == 2:
            k = RNG.integers(ex.n)
            m = ex.s[k] / 4
            a = m * RNG.integers(0, int(round(1 / m)))
            b = a + m * RNG.integers(1, 9) * (1 + 1e-9 * RNG.uniform())
        else:
            a, b = np.sort(RNG.uniform(-0.6, 1.6, 2))
        if b - a > 1e-12:
            out.append((float(a), float(b)))
    return out


def check_A(name, n, count, exact11):
    ex = Example(name, n)
    rL, an = rho(ex.L), math.sqrt(0.75 * rho(ex.L) * n)
    worst = {"cor11": -9, "cor22": -9, "corpw": -9, "Nstar": -9, "pm11": -9, "pm22": -9, "pmpw": -9}
    maxP = {"P11": 0, "P22": 0, "Ppw": 0}
    for a, b in random_intervals(ex, count):
        w, wout = ex.weights(a, b)
        mu, nu = ex.class_measures(w, wout)
        p11 = ex.P11(mu, nu) if exact11 else None
        p22 = ex.P22(w)
        ppw = ex.Ppw(mu, nu)
        maxP["P22"] = max(maxP["P22"], p22)
        maxP["Ppw"] = max(maxP["Ppw"], ppw)
        if p11 is not None:
            maxP["P11"] = max(maxP["P11"], p11)
        lo, hi = max(a, 0.0), min(b, 1.0)
        if hi > lo:
            N = ex.Nset(a, b)
            if a >= 0 and b <= 1:
                if p11 is not None:
                    worst["cor11"] = max(worst["cor11"], p11 - (rL + 0.25 * (1 + N)))
                worst["cor22"] = max(worst["cor22"], p22 - (rL + 0.5 * (1 + N)))
                worst["corpw"] = max(worst["corpw"], ppw - (an + 0.25 * (1 + N)))
                for x in RNG.uniform(lo, hi, 3):
                    worst["Nstar"] = max(worst["Nstar"], N - ex.Nstar(float(x)))
        for x in RNG.uniform(a, b, 3):
            x = float(x)
            if 0 <= x < 1:
                ns = ex.Nstar(x)
                m11, m22, mpw = rL + 0.25 * (1 + ns), rL + 0.5 * (1 + ns), an + 0.25 * (1 + ns)
            else:
                dl = -x if x < 0 else x - 1
                m11, m22, mpw = (rL + 0.25) / (1 + dl) ** 2, (rL + 0.5) / (1 + dl), (an + 0.25) / (1 + dl) ** 2
            if p11 is not None:
                worst["pm11"] = max(worst["pm11"], p11 - m11)
            worst["pm22"] = max(worst["pm22"], p22 - m22)
            worst["pmpw"] = max(worst["pmpw"], ppw - mpw)
    ok = all(v <= 1e-9 for v in worst.values())
    p11txt = f"{maxP['P11']:.4f}" if exact11 else "n/a"
    print(f"A {name} n={n} L={ex.L} intervals={count}: max P11={p11txt} P22={maxP['P22']:.4f} "
          f"Ppw={maxP['Ppw']:.4f}; max violations (must be <= 0): "
          + ", ".join(f"{k}={v:.4f}" for k, v in worst.items() if v > -9) + (" OK" if ok else " FAIL"))
    return ok


def check_B():
    ok = True
    for n in [3, 4]:
        ex = Example("S", n)
        mids = (np.arange(ex.ncell) + 0.5) * ex.h
        total = 0.0
        best = np.zeros(ex.ncell, dtype=np.int64)
        for j in range(n):
            m = ex.s[j] / 4
            d = np.abs(mids - m * np.round(mids / m))
            cnt = sum((np.array(ex.s[k]) > 4 * d).astype(np.int64) for k in range(j, n))
            best = np.maximum(best, cnt)
        total = best.sum() * ex.h
        bound = 1 + n / ex.L * (1 + 1 / math.log(2))
        ok = ok and total <= bound
        print(f"B n={n} L={ex.L}: int_0^1 N* = {total:.5f} (exact, cellwise) <= bound {bound:.5f}")
    # Exact integer arithmetic in units of the finest cell h = s_n/4 (doubles cannot resolve 2^{-64}); N* is constant on
    # these cells, so sampling uniform cells samples N* exactly.
    for n in [5, 6, 8]:
        L = max(n, 3)
        bits = L * n + 2
        samples = 20000
        tot = 0
        for _ in range(samples):
            X = int.from_bytes(RNG.bytes((bits + 7) // 8), "little") % (1 << bits)
            best = 0
            for j in range(1, n + 1):
                mj = 1 << (L * (n - j))
                r = X % mj
                twice_delta = min(2 * r + 1, 2 * mj - 2 * r - 1)
                best = max(best, sum(1 for k in range(j, n + 1) if 2 * (1 << (L * (n - k))) > twice_delta))
            tot += best
        mean = tot / samples
        bound = 1 + n / L * (1 + 1 / math.log(2))
        ok = ok and mean <= bound
        print(f"B n={n} L={L}: int_0^1 N* ~ {mean:.4f} (Monte Carlo over cells, {samples} samples) <= bound {bound:.5f}")
    return ok


def check_C():
    w = [1, 0, -1, 0]
    v = [0, 1, 0, -1]

    def coef(pat, m):
        z = 0j
        for q in range(4):
            a, b = q / 4, (q + 1) / 4
            z += pat[q] * (np.exp(-2j * np.pi * m * b) - np.exp(-2j * np.pi * m * a)) / (-2j * np.pi * m)
        return z

    M = 200000
    ms = np.arange(1, M + 1)
    terms = np.zeros(M)
    for sgn in (1, -1):
        mm = sgn * ms
        cw = sum(w[q] * (np.exp(-2j * np.pi * mm * (q + 1) / 4) - np.exp(-2j * np.pi * mm * q / 4)) for q in range(4))
        cv = sum(v[q] * (np.exp(-2j * np.pi * mm * (q + 1) / 4) - np.exp(-2j * np.pi * mm * q / 4)) for q in range(4))
        cw, cv = cw / (-2j * np.pi * mm), cv / (-2j * np.pi * mm)
        terms += np.real(-1j * np.sign(mm) * cw * np.conj(cv))
    four = float(terms.sum())
    G = float(mpmath.catalan)
    cH = 4 * G / math.pi ** 2
    ok = abs(four - cH) < 1e-4
    print(f"C Fourier: sum_m psi(m) (|m| <= {M}) = {four:.8f}, 4G/pi^2 = {cH:.8f}, diff {four - cH:.2e}")

    mpmath.mp.dps = 20

    def HW(x, N):
        tot = mpmath.mpf(0)
        for a in range(N):
            for q, sg in ((0, 1), (2, -1)):
                c, d = a + q / 4, a + (q + 1) / 4
                tot += sg * mpmath.log(abs((x - c) / (x - d)))
        return tot / mpmath.pi

    for N in [1, 2, 4]:
        val = mpmath.mpf(0)
        for b in range(N):
            for q, sg in ((1, 1), (3, -1)):
                c, d = b + q / 4, b + (q + 1) / 4
                val += sg * mpmath.quad(lambda x: HW(x, N), [c, d])
        err = float(val) - N * cH
        ok = ok and abs(err) <= 1.06
        print(f"C quadrature: N={N}: <HW,V> = {float(val):.10f}, <HW,V> - N c_H = {err:.6f} (|.| <= 1.06 required)")
    return ok


def check_D():
    ok = True
    for n in [10, 100, 10 ** 4, 10 ** 6]:
        inv_c = math.sqrt(math.pi) * math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2))
        logB = (n / 2) * math.log(math.pi) - math.lgamma(n / 2 + 1)
        ratio = 2 * inv_c * math.exp(-logB / n) / (n / math.sqrt(math.e))
        print(f"D n={n}: 2 c_n^-1 |B_n|^(-1/n) / (n/sqrt e) = {ratio:.6f}")
    for n in [2, 3, 4]:
        logB = (n / 2) * math.log(math.pi) - math.lgamma(n / 2 + 1)
        worst = 1e9
        for _ in range(200):
            A = RNG.normal(size=(n, n))
            th = RNG.normal(size=(100000, n))
            th /= np.linalg.norm(th, axis=1)[:, None]
            Mstar = np.abs(th @ A).sum(axis=1).mean()
            r = 1 / np.linalg.norm(np.linalg.inv(A), axis=1).max()
            worst = min(worst, Mstar / (2 * math.exp(-logB / n) * r))
        ok = ok and worst >= 0.99
        print(f"D n={n}: min over 200 random A of M*(AK) / (2|B|^(-1/n) r(AK)) = {worst:.4f} (must be >= 1 up to MC error)")
    return ok


def main():
    ok = True
    for name in ["S", "H"]:
        ok &= check_A(name, 3, 2500, exact11=True)
        ok &= check_A(name, 4, 1200, exact11=False)
    ok &= check_B()
    ok &= check_C()
    ok &= check_D()
    print("ALL CHECKS CONSISTENT" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
