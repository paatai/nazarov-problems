"""Hostile audit A, adjudication of blind A on B10(a) (Prop. 5.4): evidence only, not a proof.

Degrees of f in C_A, L = log(1/||f||), m = floor(L):
  floor       n_f      = N_A(e^-L)          (sum over j > floor(L); NSV (1.6))
  ceiling     n^c_f    = N_A(e^-ceil(L))    (sum over j > ceil(L); Rainer's D_mu(||f||))
  fractional  n^fr_f   = max{N : (ceil(L)-L)/A(ceil L) + sum_{ceil(L)<j<=N} 1/A(j) < e}   (L not an integer)
B_f(x) = max_j |f^(j)(x)|/(e^j M_j).

Parts
  1. Theorem B as printed at n_f = 0: A(j) = j/e with f = 1/2 + 0.3x, and A = 1/e with f = 0.8 + 0.1x.
  2. The intermediate claim min B_f > e^{-n_f-1} of NSV's Claim 4.10 fails: A = 1/e, f = 0.99e^-2 (1 + x + x^2/2).
  3. Random polynomials in three classes: violations of min B_f > e^{-N-1} for N = floor, fractional, ceiling degree.
     (Grid minima of B_f are upper bounds for the true minima, so detected floor violations are genuine.)
  4. Floor and ceiling degrees are not comparable uniformly in gamma (blind's family); for that family, f with
     1 < L_f < 2 is nearly linear, so the floor form of the Remez estimate holds there by (4.1) with n = 1.
  5. Cauchy class A = j/r: ceiling <= 6 (floor + 1) on a grid of (r, L).
  6. A = j log(j+e): (N_A(e^-(m+1)) + 1)/(N_A(e^-m) + 1) stays bounded (so K_A < infinity).
"""
import math
import random
import sys

import mpmath as mp
import numpy as np
from numpy.polynomial import polynomial as P

E = math.e


def degree(Afun, L, kind="floor", cap=10 ** 6):
    """Bang degree of a function with log(1/||f||) = L, threshold e, weight Afun (A(j), j >= 1).
    Returns None if the degree exceeds cap."""
    m = math.floor(L)
    if kind == "ceil":
        m, s = math.ceil(L), 0.0
    elif kind == "frac" and L != math.floor(L):
        c = math.ceil(L)
        s = (c - L) / Afun(c)
        if s >= E:
            return m
        m = c
    else:
        s = 0.0
    N = m
    while N < cap:
        s += 1.0 / Afun(N + 1)
        if s >= E:
            return N
        N += 1
    return None


class FastDegree:
    """Same degrees as degree(), from precomputed partial sums S[n] = sum_{j<=n} 1/A(j), n <= cap."""

    def __init__(self, Avec_fun, cap):
        j = np.arange(1, cap + 1, dtype=np.float64)
        self.Afun = lambda k: float(Avec_fun(np.array([float(k)]))[0])
        self.S = np.concatenate([[0.0], np.cumsum(1.0 / Avec_fun(j))])
        self.cap = cap

    def _largest_below(self, m, target):
        if m > self.cap or self.S[self.cap] < target:
            return None
        return int(np.searchsorted(self.S, target, side="left")) - 1

    def __call__(self, L, kind="floor"):
        m = math.floor(L)
        if kind == "ceil":
            c = math.ceil(L)
            return self._largest_below(c, self.S[c] + E) if c <= self.cap else None
        if kind == "frac" and L != m:
            c = math.ceil(L)
            s0 = (c - L) / self.Afun(c)
            if s0 >= E:
                return m
            return self._largest_below(c, self.S[c] + E - s0)
        return self._largest_below(m, self.S[m] + E)


def sup_abs(coef, a=0.0, b=1.0):
    """Exact max of |p| on [a,b] for a polynomial with coefficients coef (increasing powers)."""
    pts = [a, b]
    if len(coef) > 2:
        for r in np.roots(P.polyder(coef)[::-1]):
            if abs(r.imag) < 1e-12 and a <= r.real <= b:
                pts.append(r.real)
    return max(abs(P.polyval(x, coef)) for x in pts)


def part1(p):
    p("== 1. Theorem B as printed fails at n_f = 0 ==")
    # A(j) = j/e: M_1 = 1/e, M_2 = 2/e^2; f = 1/2 + 0.3x.
    Lf = -math.log(0.8)
    n = degree(lambda j: j / E, Lf)
    p(f"A(j)=j/e, f=1/2+0.3x: |f'|=0.3 <= M_1={1 / E:.4f}; L_f={Lf:.4f}; n_f={n}; "
      f"||f||_[0,1]=0.80 > ||f||_[0,0.1]=0.53")
    Lf = -math.log(0.9)
    n = degree(lambda j: 1 / E, Lf)
    p(f"A=1/e,   f=0.8+0.1x:  |f'|=0.1 <= M_1={1 / E:.4f}; L_f={Lf:.4f}; n_f={n}; "
      f"||f||_[0,1]=0.90 > ||f||_[0,1/2]=0.85")


def part2(p):
    p("")
    p("== 2. Intermediate claim min B_f > e^{-n_f-1} (NSV, proof of Claim 4.10) fails ==")
    A = lambda j: 1 / E  # noqa: E731
    c = mp.mpf("0.99") * mp.e ** -2
    # f = c(1 + x + x^2/2); M_j = e^-j, so e^j M_j = 1 and B_f(x) = max(f, f', f'') = f(x) on [0,1].
    norms = [c * mp.mpf("2.5"), c * 2, c]          # ||f||, ||f'||, ||f''|| on [0,1]
    member = all(norms[j] <= mp.e ** -j for j in range(3))
    Lf = float(-mp.log(norms[0]))
    nf, nc, nfr = degree(A, Lf), degree(A, Lf, "ceil"), degree(A, Lf, "frac")
    xs = np.linspace(0, 1, 100001)
    cf = float(c)
    Bmin = min(np.maximum.reduce([cf * (1 + xs + xs ** 2 / 2), cf * (1 + xs), cf + 0 * xs]))
    p(f"f in C_A: {member} (||f^(j)|| = {[float(x) for x in norms]} vs e^-j); L_f = {Lf:.5f}")
    p(f"floor n_f = {nf}, fractional = {nfr}, ceiling = {nc}")
    p(f"min B_f = B_f(0) = {Bmin:.6f};  e^(-n_f-1) = {math.exp(-nf - 1):.6f}  -> claim fails: {Bmin <= math.exp(-nf - 1)}")
    p(f"fractional/ceiling forms: min B_f > e^(-{nfr}-1) = {math.exp(-nfr - 1):.6f}: {Bmin > math.exp(-nfr - 1)}")


def part3(p, trials=3000, seed=20261221):
    p("")
    p("== 3. Random polynomials: violations of min B_f > e^{-N-1} (N = None: degree > 2e6, no violation possible) ==")
    rng = random.Random(seed)
    classes = {
        "A=1/e": lambda j: 0 * j + 1 / E,
        "A=j (Cauchy, r=1)": lambda j: 1.0 * j,
        "A=j log(j+e)": lambda j: j * np.log(j + E),
    }
    xs = np.linspace(0, 1, 4001)
    for name, Avec in classes.items():
        fast = FastDegree(Avec, 2_000_000)
        A = fast.Afun
        M = [1.0]
        for j in range(1, 12):
            M.append(M[-1] * A(j))
        cnt = {"floor": 0, "frac": 0, "ceil": 0}
        nonint = 0
        for _ in range(trials):
            d = rng.randint(1, 6)
            x0 = rng.random()
            eps = math.exp(-rng.uniform(0, 7))
            a = [eps * rng.uniform(-1, 1) * E ** k * M[k] for k in range(d + 1)]
            # f(x) = sum a_k (x - x0)^k / k!, so B_f(x0) <= eps.
            coef = np.zeros(d + 1)
            for k, ak in enumerate(a):
                coef[: k + 1] += ak / math.factorial(k) * P.polypow([-x0, 1.0], k)[: k + 1]
            s = max(sup_abs(P.polyder(coef, j) if j else coef) / M[j] for j in range(d + 1))
            if s == 0:
                continue
            coef = coef / s * math.exp(-rng.uniform(0, 3))
            nrm = sup_abs(coef)
            Lf = -math.log(nrm)
            nonint += Lf != math.floor(Lf)
            ders = [coef] + [P.polyder(coef, j) for j in range(1, d + 1)]
            B = np.max([np.abs(P.polyval(xs, ders[j])) / (E ** j * M[j]) for j in range(d + 1)], axis=0)
            Bmin = float(B.min())
            for kind in cnt:
                N = fast(Lf, kind)
                if N is not None and Bmin <= math.exp(-N - 1):
                    cnt[kind] += 1
        p(f"{name:20s}: {trials} trials ({nonint} with L_f not an integer); violations: floor = {cnt['floor']}, "
          f"fractional = {cnt['frac']}, ceiling = {cnt['ceil']}")


def part4(p):
    p("")
    p("== 4. Blind's family: A(1)=A(2)=0.3, A(j)=0.3(j/2)^3 (2<=j<=J), A(j)=A(J)j/J (j>=J); f = e^-1.5 ==")
    for J in (10, 30, 100, 300):
        def A(j, J=J):
            if j <= 2:
                return 0.3
            if j <= J:
                return 0.3 * (j / 2) ** 3
            return 0.3 * (J / 2) ** 3 * j / J
        nf = degree(A, 1.5)
        SJ = sum(1 / A(j) for j in range(3, J + 1))
        cJ = J / A(J)
        # ceiling: sum_{3<=j<=N} 1/A(j) < e; for N > J the tail is c_J (H_N - H_J).
        if SJ >= E:
            logNc = math.log(degree(A, 2.0))
        else:
            mp.mp.dps = 30
            target = mp.harmonic(J) + (E - SJ) / cJ      # H_N < target
            logNc = float(target - mp.euler)             # H_N = log N + gamma + O(1/N)
        g_pl = 0.0
        for j in range(1, 3 * J):
            a0, a1 = A(j), A(j + 1)
            g_pl = max(g_pl, j * (a1 - a0) / a0, (j + 1) * (a1 - a0) / a1)
        p(f"J={J:4d}: floor degree = {nf}; ceiling degree = e^{logNc:.2f}; sum_(3..J) 1/A = {SJ:.4f}; "
          f"gamma(piecewise linear) = {g_pl:.4f}")
    M2 = 0.3 * 0.3
    p(f"f with 1 < L_f < 2 in this family: m_2 = M_2/2 = {M2 / 2:.4f} < e^-2/2 = {math.exp(-2) / 2:.4f} < ||f||/2, "
      f"so (4.1) with n = 1 gives ||f|| <= 2 (2e/|E|) ||f||_E")


def part5(p):
    p("")
    p("== 5. Cauchy class A = j/r: ceiling vs floor ==")
    mp.mp.dps = 40
    worst, worst_at = 0.0, None
    for r in (0.05, 0.1, 0.2, 0.3, 0.5, 1, 2, 3, 5, 10, 30, 100):
        cache = {}

        def N_int(m, r=r):
            if m in cache:
                return cache[m]
            Hm = mp.harmonic(m)
            lo, hi = m, int(math.exp(E / r) * (m + 1)) + 2
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if r * (mp.harmonic(mid) - Hm) < E:
                    lo = mid
                else:
                    hi = mid
            cache[m] = lo
            return lo

        for k in range(1, 361):
            L = k / 6 + 1e-9 * (k % 6 == 0)
            nf, nc = N_int(math.floor(L)), N_int(math.ceil(L))
            ratio = nc / (nf + 1)
            if ratio > worst:
                worst, worst_at = ratio, (r, round(L, 3), nf, nc)
    p(f"max ceiling/(floor+1) over r in [0.05,100], L in (0,60] = {worst:.4f} at (r, L, floor, ceiling) = {worst_at}; "
      f"bound 6 holds: {worst <= 6}")


def part6(p):
    p("")
    p("== 6. A = j log(j+e): (N_A(e^-(m+1)) + 1)/(N_A(e^-m) + 1) ==")
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from check_bang_sums import Weight
    W = Weight("jlogj")

    def logNp1(m):
        N, logN = W.N_theta(float(m), E)
        return math.log(N + 1) if N is not None else logN

    rows = []
    for m in [0, 1, 2, 3, 4, 5, 7, 10, 15, 20, 30, 50, 100, 300, 1000, 10 ** 4, 10 ** 5]:
        rows.append((m, math.exp(logNp1(m + 1) - logNp1(m))))
    for m, ratio in rows:
        p(f"m={m:6d}: ratio = {ratio:12.4f}")
    p(f"max over listed m = {max(r for _, r in rows):.4f} (tends to 1 as m grows)")


def main():
    out = []

    def p(s=""):
        print(s)
        out.append(s)
        sys.stdout.flush()

    parts = [part1, part2, part3, part4, part5, part6]
    chosen = [int(a) for a in sys.argv[1:]] or list(range(1, 7))
    for k in chosen:
        parts[k - 1](p)
    if len(chosen) == 6:
        with open(__file__.replace(".py", "_out.txt"), "w") as fh:
            fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
