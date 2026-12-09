"""Auditor 2 (version 3): Lemma 11.5 (inequality (11.1)) and Proposition 11.6 (the potential argument).

(A) Exhaustive check of the per-section inequality behind (11.1) on the cyclic group Z/m (cells of length
    1/m): for EVERY subset G of Z/m, every partition of Z/m into N equal intervals of Mc = m/N cells, every
    threshold (white iff the interval contains at least k cells of G, k = 1..Mc, i.e. gamma in ((k-1)/Mc, k/Mc]),
    and every shift s = 0..Mc cells (s <= M tau), with W the white intervals, B the rest, Gt = G u W:
        |(Gt + s) \\ Gt| * Mc <= s |W| + 2 Mc |G n B|.
    For unions of cells the left side is piecewise linear in s with breakpoints at multiples of the cell
    length, and the right side is linear, so integer shifts suffice.
(B) Worst-case simulation of the recursion (11.2) of Proposition 11.6 in the variable L = log(12/x):
        lam(L) = max{Lam*, L - log 4, C_A' L^2, a1 + lam(L - log(1+g1)), a2 + lam(L - log(1+g2)),
                     C5 L^2 + lam(L - log 2)},  lam = Lam* for L < L*,
    with n = ceil(B L), g1 = c log n / n, g2 = c / n, a1 = C'' L log L, a2 = C'' L.  Arguments are rounded
    to the grid conservatively (towards larger lam) and lam is made non-decreasing, so the computed lam
    dominates the maximal solution.  Checked: lam <= F = Lam* + C6' L^3 with C6' = max{C_A', C5, 4BC''/(2.9c)},
    and the doubling bound lam(L) - lam(L - log 2) <= T + a' + a_max + K_nu log 2 of the proof.
    A toy B is used (the proof uses B only through BL <= n <= 2BL, g_i <= 1 and L >= 2e).
    Sensitivity control: with the unfixed case-(C) term K_C D(psi), log K_C = C5 L log L, psi = x(1+1/(4n))
    (the term that must not remain, audit fix M5), the bound lam <= F fails.
Run:  OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 scale_reduction.py
"""
import math
import sys

import numpy as np

ok_all = True

# ---------------------------------------------------------------------------------------------- (A)
for m in (12, 16):
    subsets = ((np.arange(2 ** m)[:, None] >> np.arange(m)[None, :]) & 1).astype(bool)
    pairs = viol = 0
    worst = 0.0
    for N in [d for d in range(1, m + 1) if m % d == 0]:
        Mc = m // N
        counts = subsets.reshape(-1, N, Mc).sum(axis=2)            # cells of G per interval
        for k in range(1, Mc + 1):
            white_iv = counts >= k
            W = np.repeat(white_iv, Mc, axis=1)
            Gt = subsets | W
            GB = (subsets & ~W).sum(axis=1)
            Wm = W.sum(axis=1)
            for s in range(0, Mc + 1):
                lhs = (np.roll(Gt, s, axis=1) & ~Gt).sum(axis=1) * Mc
                rhs = s * Wm + 2 * Mc * GB
                viol += int(np.sum(lhs > rhs))
                pairs += lhs.size
                pos = rhs > 0
                if pos.any():
                    worst = max(worst, float(np.max(lhs[pos] / rhs[pos])))
    ok = viol == 0
    ok_all &= ok
    print(("PASS" if ok else "FAIL") + " (11.1) per section, exhaustive on Z/%d: %d (G, N, threshold, s) cases, %d violations, max LHS/RHS = %.4f"
          % (m, pairs, viol, worst))


# ---------------------------------------------------------------------------------------------- (B)
def simulate(B, c, Cpp, C5, CA, Lam, Lmax, fixed=True, hfrac=0.05):
    Lstar = 2 * math.e
    nmax = math.ceil(B * Lmax)
    dmin = math.log(1 + c / nmax) if fixed else math.log(1 + 1 / (4 * nmax))
    h = hfrac * dmin
    K = int((Lmax - Lstar) / h) + 1
    Ls = Lstar + h * np.arange(K)
    lam = np.empty(K)

    def look(Lq, k):
        if Lq < Lstar:
            return Lam
        j = math.ceil((Lq - Lstar) / h - 1e-12)
        if j >= k:
            raise RuntimeError("grid too coarse")
        return lam[j]

    run = -np.inf
    for k in range(K):
        L = Ls[k]
        n = math.ceil(B * L)
        terms = [Lam, L - math.log(4), CA * L * L, C5 * L * L + look(L - math.log(2), k)]
        if fixed:
            g1, g2 = c * math.log(n) / n, c / n
            terms.append(Cpp * L * math.log(L) + look(L - math.log1p(g1), k))
            terms.append(Cpp * L + look(L - math.log1p(g2), k))
        else:
            terms.append(C5 * L * math.log(L) + look(L - math.log1p(1 / (4 * n)), k))
        run = max(run, max(terms))
        lam[k] = run
    return Ls, lam


def check_reduction(B, c, Cpp, C5, CA, Lam, Lmax):
    Ls, lam = simulate(B, c, Cpp, C5, CA, Lam, Lmax)
    C6 = max(CA, C5, 4 * B * Cpp / (2.9 * c))
    F = Lam + C6 * Ls ** 3
    di3 = float(np.max(lam / F))
    # doubling bound of the proof: lam(L) - lam(L - log 2) <= T + a' + a_max + K_nu log 2
    worst = -np.inf
    Lstar = Ls[0]
    h = Ls[1] - Ls[0]
    idx = np.arange(0, Ls.size, max(1, Ls.size // 20000))
    for k in idx:
        L = Ls[k]
        Lq = L - math.log(2)
        prev = Lam if Lq < Lstar else lam[int(math.floor((Lq - Lstar) / h))]   # floor: smaller lam(2nu), stricter test
        T = max(Lam, L - math.log(4), CA * L * L)
        bound = T + C5 * L * L + Cpp * L * math.log(L) + 4 * B * Cpp / c * L * L * math.log(2)
        worst = max(worst, (lam[k] - prev) / bound)
    return di3, worst, C6


params = [
    dict(B=20, c=1.0, Cpp=3.0, C5=4.0, CA=2.0, Lam=1.0, Lmax=30.0),
    dict(B=20, c=0.25, Cpp=1.0, C5=40.0, CA=60.0, Lam=5.0, Lmax=20.0),
    dict(B=40, c=0.5, Cpp=10.0, C5=1.0, CA=1.0, Lam=0.0, Lmax=20.0),
]
for P in params:
    di3, dbl, C6 = check_reduction(**P)
    ok = di3 <= 1 and dbl <= 1
    ok_all &= ok
    print(("PASS" if ok else "FAIL") + " Prop 11.6 worst-case recursion %s: max lam/(Lam*+C6'L^3) = %.4f (C6' = %.1f); "
          "max [lam(L)-lam(L-log2)]/(T+a'+a_max+K_nu log2) = %.4f" % (P, di3, C6, dbl))

# sensitivity control: the unfixed term K_C D(psi) breaks the L^3 bound
P = params[0]
Ls, lam = simulate(P["B"], P["c"], P["Cpp"], P["C5"], P["CA"], P["Lam"], 30.0, fixed=False)
C6 = max(P["CA"], P["C5"], 4 * P["B"] * P["Cpp"] / (2.9 * P["c"]))
r = lam / (P["Lam"] + C6 * Ls ** 3)
ok = r.max() > 1
ok_all &= ok
print(("PASS" if ok else "FAIL") + " control: with the unfixed case-(C) term (log K_C = C5 L log L, gain 1/(4n)) the bound fails: "
      "max lam/(Lam*+C6'L^3) = %.3f at L = %.1f" % (r.max(), Ls[int(np.argmax(r))]))

print("ALL PASS" if ok_all else "SOME FAIL")
sys.exit(0 if ok_all else 1)
