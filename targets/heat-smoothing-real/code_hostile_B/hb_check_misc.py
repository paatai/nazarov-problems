"""Hostile audit B: checks of Proposition 3.2 (steps (a)-(c)), Remark (ii), Lemma 7.1, Corollary 3.1, 6.3/6.4 identities,
and the second-variation formula at characters (constructor_B.md item 8).
Usage: nice -n 10 python3 hb_check_misc.py [P32 R2 L71 C31 S6 SV]
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import math
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln
from scipy.linalg import eigh, expm
from hb_common import popcounts, wht, flips, coeffs, from_coeffs, dirichlet, sum_inf_p, lap, normp_p

rng = np.random.default_rng(777)


def nrm(h, q):
    return np.mean(np.abs(h) ** q) ** (1 / q)


def rand_poly(n, k, size=1):
    pc = popcounts(n)
    c = np.zeros((size, 1 << n))
    msk = pc <= k
    c[:, msk] = rng.standard_normal((size, msk.sum())) * rng.uniform(0.2, 2.0, size=(size, 1))
    return wht(c)


def P32():
    print("== Proposition 3.2 ==")
    qs = [1.05, 1.25, 4 / 3, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 6.0]
    # (a) one-coordinate Clarkson  ||E_i h||^r + ||D_i h||^r <= ||h||^r, random arbitrary h, plus adversarial on n=3
    for q in qs:
        r = max(q, q / (q - 1))
        mx = 0.0
        for n in [2, 3, 5, 7]:
            fl = flips(n)
            H = rng.standard_normal((300, 1 << n)) * np.exp(rng.standard_normal((300, 1)))
            H[:100] = np.sign(H[:100]) * np.abs(H[:100]) ** 3  # heavier tails
            for h in H:
                for i in range(n):
                    E = (h + h[fl[i]]) / 2
                    Dd = (h - h[fl[i]]) / 2
                    mx = max(mx, (nrm(E, q) ** r + nrm(Dd, q) ** r) / nrm(h, q) ** r)
        # adversarial
        n = 3
        fl = flips(n)

        def negf(h):
            E = (h + h[fl[0]]) / 2
            Dd = (h - h[fl[0]]) / 2
            return -(nrm(E, q) ** r + nrm(Dd, q) ** r) / nrm(h, q) ** r

        adv = max(-minimize(negf, rng.standard_normal(8), method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-10, "fatol": 1e-14}).fun
                  for _ in range(20))
        print(f"(a) q={q:.4f} r={r:.4f}: max (||E_ih||^r+||D_ih||^r)/||h||^r random = {mx:.8f}, adversarial(n=3) = {adv:.8f}  (claim <= 1)")
    # (b) ||Delta h||_q >= n (1 - (1 - eta^{r/q})^{1/r}) ||h||_q for every h (no degree assumption needed)
    for q in qs:
        r = max(q, q / (q - 1))
        worst = np.inf
        for n in [2, 4, 6, 8]:
            fl = flips(n)
            for t in range(200):
                h = rng.standard_normal(1 << n) if t % 2 else rand_poly(n, rng.integers(0, n + 1))[0]
                hn = nrm(h, q)
                tt = np.array([nrm((h - h[fl[i]]) / 2, q) / hn for i in range(n)])
                eta = np.mean(tt**q)
                lower = n * (1 - (1 - eta ** (r / q)) ** (1 / r)) * hn
                worst = min(worst, nrm(lap(h, fl), q) - lower)
        print(f"(b) q={q:.4f}: min over random h of ||Delta h||_q - n(1-(1-eta^(r/q))^(1/r))||h||_q = {worst:.3e}  (claim >= 0)")
    # (c) pointwise |D_i g|^m <= |D_i (g^m)|
    for m in [3, 5, 7]:
        mx = 0.0
        for n in [3, 6, 9]:
            fl = flips(n)
            G = rng.standard_normal((200, 1 << n))
            for g in G:
                for i in range(n):
                    a = np.abs((g - g[fl[i]]) / 2) ** m
                    b = np.abs((g**m - g[fl[i]] ** m) / 2)
                    msk = a > 1e-300
                    mx = max(mx, np.max(a[msk] / b[msk]))
        print(f"(c) m={m}: max |D_ig|^m/|D_i g^m| = {mx:.8f}  (claim <= 1)")
    # (d) illustration of the transfer at small n: q=4/3 -> mq=4 (m=3); hypothesis constant estimated by local search
    n, K0 = 9, 3
    q, m = 4 / 3, 3
    r = max(q, q / (q - 1))
    pc = popcounts(n)
    fl = flips(n)
    best = 0.0
    msk = pc <= K0

    def negL(c):
        cc = np.zeros(1 << n); cc[msk] = c
        h = wht(cc)
        return -nrm(lap(h, fl), q) / nrm(h, q)

    for _ in range(12):
        best = max(best, -minimize(negL, rng.standard_normal(msk.sum()), method="L-BFGS-B").fun)
    c_hyp = 1 - best / n
    pred = (1 - c_hyp**r) ** (q / r)
    msk1 = pc <= 1

    def negI(c):
        cc = np.zeros(1 << n); cc[msk1] = c
        g = wht(cc)
        return -sum_inf_p(g, fl, m * q) / n / normp_p(g, m * q)

    act = max(-minimize(negI, rng.standard_normal(msk1.sum()), method="L-BFGS-B").fun for _ in range(12))
    print(f"(d) n={n}, q=4/3, K0=3: local-search max ||Delta h||_q/(n||h||_q) = {best:.4f} (so c <= {c_hyp:.4f}); "
          f"Prop 3.2 then predicts (1/n)sum||D_ig||_4^4/||g||_4^4 <= {pred:.4f} on P^9_1 (valid only if c is the true constant); "
          f"local-search max found = {act:.4f}")


def R2():
    print("== Remark (ii) arithmetic ==")
    bad = 0
    for p in np.linspace(3.0001, 400, 200000):
        lo, hi = p / 3, p
        m = math.floor(lo) + 1
        if m % 2 == 0:
            m += 1
        if not (m < hi and 1 < p / m < 3):
            bad += 1
    print(f"every p in (3,400] (200000 grid points) is m q with m odd, q in (1,3): failures = {bad}")
    bad2 = 0
    for p in np.linspace(3.0001, 400, 200000):
        ok = any(1 < p / m <= 2 for m in range(1, int(p) + 2, 2))
        bad2 += not ok
    print(f"every p in (3,400] is m q with m odd, q in (1,2]: failures = {bad2}")
    bad3 = 0
    for _ in range(3000):
        a = rng.uniform(1.0, 5.0)
        b = a + rng.uniform(0.01, 3.0)
        m0 = math.floor(2 * a / (b - a)) + 1
        if m0 % 2 == 0:
            m0 += 1
        for p in np.linspace(m0 * a + 1e-9, m0 * a + 50 * b, 400):
            if not any(a < p / m < b for m in range(m0, int(p / a) + 3, 2)):
                bad3 += 1
                break
    print(f"(a,b) -> (m0 a, inf) claim, 3000 random intervals: failures = {bad3}")


def kraw_orthonormal(n, K):
    j = np.arange(n + 1, dtype=float)
    V = np.zeros((K + 1, n + 1))
    V[0] = 1.0
    if K >= 1:
        V[1] = (n - 2 * j) / math.sqrt(n)
    for m in range(1, K):
        V[m + 1] = ((n - 2 * j) * V[m] - math.sqrt(m * (n - m + 1)) * V[m - 1]) / math.sqrt((m + 1) * (n - m))
    return V


def L71():
    print("== Lemma 7.1: mass of |f|^p outside |sum x_i| < s, s = sqrt(2n(a_p k + lam)/b_p), bound 2 e^{-lam} ==")
    for n in [200, 400]:
        j = np.arange(n + 1)
        logw = gammaln(n + 1) - gammaln(j + 1) - gammaln(n - j + 1) - n * math.log(2)
        w = np.exp(logw)
        for p in [1.25, 1.5, 2.0, 3.0, 4.0, 6.0]:
            if p >= 2:
                a, b = p / 2 * math.log(2 * p - 1), 0.5
            else:
                a, b = (4 - p) / 2 * math.log(3), 1 - p / 4
            for k in [1, 2, 4, 8, 16]:
                for lam in [1.0, 3.0]:
                    s = math.sqrt(2 * n * (a * k + lam) / b)
                    A = np.abs(n - 2 * j) >= s
                    if not A.any():
                        print(f"n={n} p={p} k={k} lam={lam}: window covers the whole cube (s={s:.1f} > n), trivial")
                        continue
                    V = kraw_orthonormal(n, k)
                    if p == 2.0:
                        MA = (V[:, A] * w[A]) @ V[:, A].T
                        frac = eigh(MA, eigvals_only=True)[-1]
                    else:
                        def negfrac(c):
                            G = c @ V
                            tot = np.sum(w * np.abs(G) ** p)
                            out = np.sum(w[A] * np.abs(G[A]) ** p)
                            return -out / tot
                        frac = 0.0
                        starts = [rng.standard_normal(k + 1) for _ in range(6)]
                        # kernel-type starts concentrated at the edge j=0 and inside A
                        j0s = [0, int(np.flatnonzero(A)[len(np.flatnonzero(A)) // 4])]
                        for j0 in j0s:
                            starts.append(V[:, j0].copy())
                        for c0 in starts:
                            res = minimize(negfrac, c0, method="L-BFGS-B")
                            frac = max(frac, -res.fun)
                    print(f"n={n} p={p:4.2f} k={k:2d} lam={lam}: s={s:6.1f}, max outside fraction found = {frac:.3e}, bound 2e^-lam = {2 * math.exp(-lam):.3e}"
                          f"{'  VIOLATION' if frac > 2 * math.exp(-lam) else ''}")


def C31():
    print("== Corollary 3.1 (p=6): ||Delta f|| >= lam ||f||, E[(Delta f) f^5] >= lam E f^6, semigroup, on real f in T^n_d ==")
    p, m = 6, 3
    for n in [6, 8, 10]:
        pc = popcounts(n)
        fl = flips(n)
        for d in range(n - 2, n + 1):
            k = n - d
            lam = n - n ** (1 - 1 / p) * min(m * k, n) ** (1 / p)
            msk = pc >= d

            def ratio_W(c):
                cc = np.zeros(1 << n); cc[msk] = c
                f = wht(cc)
                return nrm(lap(f, fl), p) / nrm(f, p)

            def ratio_P(c):
                cc = np.zeros(1 << n); cc[msk] = c
                f = wht(cc)
                return np.mean(lap(f, fl) * f**5) / np.mean(f**6)

            mW = min(minimize(ratio_W, rng.standard_normal(msk.sum()), method="L-BFGS-B").fun for _ in range(8))
            mP = min(minimize(ratio_P, rng.standard_normal(msk.sum()), method="L-BFGS-B").fun for _ in range(8))
            # semigroup on random tails, exact matrix exponential on Walsh side
            worst = -np.inf
            for _ in range(30):
                cc = np.zeros(1 << n); cc[msk] = rng.standard_normal(msk.sum())
                f = wht(cc)
                for t in [0.01, 0.05, 0.2, 1.0]:
                    ft = wht(cc * np.exp(-t * pc))
                    worst = max(worst, nrm(ft, p) / (math.exp(-lam * t) * nrm(f, p)))
            print(f"n={n:2d} d={d:2d} k={k}: lam={lam:.4f}; local-search min ||Df||/||f|| = {mW:.4f}, min Poincare quotient = {mP:.4f}, "
                  f"max ||e^-tD f||/(e^-lam t ||f||) = {worst:.4f}  (claims: >= lam, >= lam, <= 1)")


def S6():
    print("== Section 6.3 / 6.4 ==")
    for p in [2.0, 2.5, 3.0, 4.0, 5.5, 6.0, 9.0]:
        mx = 0.0
        for n in [3, 5, 8]:
            fl = flips(n)
            for t in range(150):
                g = rng.standard_normal(1 << n) if t % 2 else rand_poly(n, rng.integers(1, n + 1))[0]
                Ep = np.mean(lap(g, fl) * np.sign(g) * np.abs(g) ** (p - 1))
                mx = max(mx, sum_inf_p(g, fl, p) / Ep)
                # reflection identity n||g||^p - E_p(g) = E_p(w_[n] g)
        print(f"6.3 p={p}: max sum_i||D_ig||_p^p / E[(Delta g) phi_(p-1)(g)] = {mx:.6f} (claim <= 1)")
    err = 0.0
    for n in [3, 5, 8]:
        fl = flips(n)
        wn = 1.0 - 2 * (popcounts(n) % 2)
        for t in range(50):
            g = rand_poly(n, rng.integers(1, n + 1))[0]
            for p in [3.0, 6.0]:
                Ep = lambda h: np.mean(lap(h, fl) * np.sign(h) * np.abs(h) ** (p - 1))
                err = max(err, abs(n * np.mean(np.abs(g) ** p) - Ep(g) - Ep(wn * g)) / (n * np.mean(np.abs(g) ** p)))
            # 6.4 identities
            k = int(max(popcounts(n)[np.abs(coeffs(g)) > 1e-9]))
            s1 = sum(np.mean(((g + g[fl[i]]) / 2) ** 2 * ((g - g[fl[i]]) / 2) ** 2) for i in range(n))
            if s1 > k / 2 * np.mean(g**4) * (1 + 1e-9):
                print("6.4 bound VIOLATED", n, k)
            for i in range(n):
                E = (g + g[fl[i]]) / 2
                Dd = (g - g[fl[i]]) / 2
                err = max(err, abs(np.mean(g**4) - np.mean(E**4 + 6 * E**2 * Dd**2 + Dd**4)) / np.mean(g**4))
    print(f"6.3 reflection identity and 6.4 identity E g^4 = E[E^4+6E^2D^2+D^4]: max rel. error = {err:.2e}; 6.4 bound checked")


def SV():
    print("== Second variation at characters: ratio = 1 - t^2 p(p-1)/(2k) sum_{i in S}||D_i u||_2^2 + o(t^2) ==")
    for (n, k, p) in [(6, 2, 3.0), (6, 3, 4.0), (8, 3, 6.0), (7, 4, 10.0)]:
        pc = popcounts(n)
        fl = flips(n)
        S = (1 << k) - 1  # S = {0..k-1}
        wS = 1.0 - 2 * (popcounts(n)[np.arange(1 << n) & S] % 2) if False else 1.0 - 2 * (np.array([bin(x & S).count('1') for x in range(1 << n)]) % 2)
        # admissible u: w_S u of degree <= k  <=>  u in w_S P_k
        cc = np.zeros(1 << n)
        msk = pc <= k
        cc[msk] = rng.standard_normal(msk.sum())
        u = wS * wht(cc)
        u = u - u.mean()
        u = u / np.max(np.abs(u))
        Q = sum(np.mean(((u - u[fl[i]]) / 2) ** 2) for i in range(k))
        for t in [1e-2, 1e-3, 1e-4]:
            g = wS * (1 + t * u)
            R = sum_inf_p(g, fl, p) / (k * normp_p(g, p))
            pred = 1 - t**2 * p * (p - 1) / (2 * k) * Q
            print(f"n={n} k={k} p={p}: t={t:.0e}  (1-R)/t^2 = {(1 - R) / t**2:.6f}  predicted {p * (p - 1) / (2 * k) * Q:.6f}")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["P32", "R2", "L71", "C31", "S6", "SV"]
    for P in parts:
        globals()[P]()
        sys.stdout.flush()
