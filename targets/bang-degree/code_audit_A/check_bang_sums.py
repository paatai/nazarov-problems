"""Hostile audit A, target bang-degree: exact Bang sums (evidence only, not a proof).

N^(theta)_A(e^-L) = max{N >= 0 : sum_{L<j<=N} 1/A(j) < theta}, N_A = N^(e)_A.

Checks
  (a) A(j) = j/r: Lemma 4.1(c), e^{e/r} floor(L) - 1 <= N_A(e^-L) < e^{e/r}(floor(L)+1).
  (b) A(j) = j log(j+e): Cor. 4.9(iv) bounds m^{e^th} - 1 <= N^(th) < (m+1)^{e^{th+eta_m}}, eta_m = e/((m+1)log^2(m+1)),
      m = floor(L) >= 3; Lemma 4.1(d); the exponent log N^(kappa e)/log N^(e) -> e^{e(kappa-1)}.
  (c) A(j) = j log(j+e) loglog(j+e^e): loglog N^(th)(e^-L) - e^th loglog L -> 0 (slowly).

Partial sums F(n) = sum_{j<=n} f(j), f = 1/A, are float64 cumulative sums for n <= N0. Beyond N0 the Euler-Maclaurin
formula is used (error <= |f'(N0)|/12 < 1e-13), with the integral in u = log t: mpmath quadrature up to u = U1 and the
closed-form primitive beyond U1 (relative error of the integrand < e^{1-U1}).
"""
import math
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 25
N0 = 2_000_000
U1 = 60.0
E = math.e


class Weight:
    def __init__(self, kind, r=1.0):
        self.kind = kind
        j = np.arange(1, N0 + 1, dtype=np.float64)
        if kind == "an":
            fj = r / j
            self.g = lambda u: mp.mpf(r)  # f(e^u) e^u
            self.tail = lambda u0, u1: r * (u1 - u0)
        elif kind == "jlogj":
            fj = 1.0 / (j * np.log(j + E))
            self.g = lambda u: 1 / (u + mp.log1p(mp.e ** (1 - u)))
            self.tail = lambda u0, u1: math.log(u1 / u0)
        elif kind == "jlogjloglogj":
            fj = 1.0 / (j * np.log(j + E) * np.log(np.log(j + E ** E)))
            self.g = lambda u: 1 / ((u + mp.log1p(mp.e ** (1 - u)))
                                    * mp.log(u + mp.log1p(mp.e ** (mp.e - u))))
            self.tail = lambda u0, u1: math.log(math.log(u1) / math.log(u0))
        else:
            raise ValueError(kind)
        self.f_N0 = float(fj[-1])
        self.F = np.concatenate([[0.0], np.cumsum(fj)])
        a = math.log(N0)
        self.F_U1 = float(self.F[N0] + mp.quad(self.g, [a, 20, 40, U1]) - self.f_N0 / 2)

    def F_log(self, logN):
        """F(N) for N = e^logN > N0 (Euler-Maclaurin; the f(N)/2 term is < 1e-6 and kept only below U1)."""
        if logN <= U1:
            a = math.log(N0)
            fN = float(self.g(mp.mpf(logN))) * math.exp(-logN)
            return float(self.F[N0] + mp.quad(self.g, [a, logN]) + (fN - self.f_N0) / 2)
        return self.F_U1 + self.tail(U1, logN)

    def N_theta(self, L, theta):
        """(N, logN); N is the exact integer when N <= N0, else None and logN is the continuous root."""
        m = int(math.floor(L))
        F = self.F
        target = (F[m] if m <= N0 else self.F_log(math.log(m))) + theta
        if F[N0] >= target:
            n = int(np.searchsorted(F, target, side="left")) - 1  # largest n with F(n) < target
            return n, math.log(max(n, 1))
        lo, hi = math.log(N0), 2 * U1
        while self.F_log(hi) < target:
            hi *= 2
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if self.F_log(mid) < target:
                lo = mid
            else:
                hi = mid
            if hi - lo < 1e-12 * hi:
                break
        return None, lo


def main():
    out = []

    def p(s=""):
        print(s)
        out.append(s)
        sys.stdout.flush()

    p("== (a) A(j) = j/r: Lemma 4.1(c): e^{e/r}floor(L)-1 <= N_A(e^-L) < e^{e/r}(floor(L)+1) ==")
    for r in [0.5, 1.0, 2.0]:
        W = Weight("an", r)
        Ls = list(np.linspace(0, 60, 241)) + [100.0, 250.0, 1000.0]
        bad = 0
        for L in Ls:
            N, _ = W.N_theta(L, E)
            m = math.floor(L)
            bad += not (math.exp(E / r) * m - 1 <= N < math.exp(E / r) * (m + 1))
        N, _ = W.N_theta(1000.0, E)
        p(f"r={r}: {len(Ls)} values of L, violations = {bad}; N_A(e^-1000)/(1000 e^(e/r)) = {N / (1000 * math.exp(E / r)):.6f}")

    p()
    p("== (b) A(j) = j log(j+e): Cor. 4.9(iv) two-sided bounds (log scale) ==")
    W = Weight("jlogj")
    for theta in [E, 1.5 * E]:
        for L in [3, 5, 10, 20, 40, 80, 160, 640]:
            N, logN = W.N_theta(float(L), theta)
            m = math.floor(L)
            eta = E / ((m + 1) * math.log(m + 1) ** 2)
            low = math.exp(theta) * math.log(m)
            up = math.exp(theta + eta) * math.log(m + 1)
            logNp1 = math.log(N + 1) if N is not None else logN
            ok = (logNp1 >= low - 1e-9) and (logN < up)
            p(f"theta={theta:.4f} L={L:4d}: log N={logN:11.4f}  lower e^th log m={low:11.4f}  "
              f"upper e^(th+eta)log(m+1)={up:11.4f}  logN/logL={logN / math.log(L):7.4f} (e^th={math.exp(theta):.4f})  ok={ok}")

    p()
    p("== Lemma 4.1(d), A(j) = j log(j+e): log(N^(1.2e)/N^(e)) grows without bound ==")
    for L in [3, 10, 40, 160, 640]:
        _, l1 = W.N_theta(float(L), E)
        _, l2 = W.N_theta(float(L), 1.2 * E)
        p(f"L={L:4d}: log N^(1.2e) - log N^(e) = {l2 - l1:12.4f}")

    p()
    p("== Cor. 4.9(iv), A(j) = j log(j+e): log N^(kappa e)/log N^(e) -> e^{e(kappa-1)} ==")
    for kappa in [1.1, 1.5]:
        for L in [5, 40, 320, 10 ** 4, 10 ** 6]:
            _, la = W.N_theta(float(L), E)
            _, lb = W.N_theta(float(L), kappa * E)
            p(f"kappa={kappa}: L={L:8d}: ratio={lb / la:9.4f}   limit e^(e(kappa-1))={math.exp(E * (kappa - 1)):9.4f}")

    p()
    p("== (c) A(j) = j log(j+e) loglog(j+e^e): loglog N^(e) - e^e loglog L (should tend to 0, slowly) ==")
    W = Weight("jlogjloglogj")
    for L in [3, 5, 8, 12, 20, 40, 100, 1000, 10 ** 5]:
        N, logN = W.N_theta(float(L), E)
        diff = math.log(logN) - math.exp(E) * math.log(math.log(L))
        p(f"L={L:7d}: log N={logN:16.6g}   loglog N - e^e loglog L = {diff:9.4f}   "
          f"relative: loglog N/(e^e loglog L) = {math.log(logN) / (math.exp(E) * math.log(math.log(L))):8.4f}")

    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
