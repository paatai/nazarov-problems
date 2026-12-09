"""Exact integer re-check of constructor_A's symmetric (W) upper bounds at p = 6 (even integer).

For a cell (n, d): regenerate the optimiser as code_A/verify_sym.py does (fresh seed 11, same starts, mpmath at
0.31n+40 digits) and take the exact binary rationals of the mpf values F0(j) = man_j 2^{e_j}, put over the common
denominator 2^{-min e} to get integers A_j (no rounding).  Remove the L^2(Bin(n,1/2)) components along the exact
integer Krawtchouk polynomials K_0..K_{d-1} (mutually orthogonal, sum_j C(n,j) K_m(j)^2 = 2^n C(n,m)) with a common
denominator L = lcm_m 2^n C(n,m):
    G_j = A_j L - sum_m num_m (L / (2^n C(n,m))) K_m(j),   num_m = sum_j C(n,j) A_j K_m(j),
so F = G / (2^{-min e} L) is EXACTLY a symmetric tail function of level d (asserted).
(A first version rounded F0 to 40 significant digits relative to max|F0|; that is too coarse at n = 400: the
residual moments ~1e-22 produce an edge-dominated correction and an exact ratio 0.994 d -- an artefact of this
script, not of code_A.  Output of that run is kept at the top of exact_p6_check.out.)  With H_j = 2 (Delta G)(j) =
n G_j - j G_{j-1} - (n-j) G_{j+1}:
    (||Delta F||_6 / ||F||_6)^6 = R = sum_j C(n,j) H_j^6 / (64 sum_j C(n,j) G_j^6)    (exact integers).
The claimed bound W_6(n,d)/d <= c is confirmed rigorously iff R < (c d)^6 (integer comparison).
Mode P (cell suffix ":P", optimiser of code_A's obj_poincare): checks exactly E[(Delta F)F^5] / E[F^6] < c d, i.e. that
(C1) at rate c d fails at t -> 0+ for the exact tail function F.
Usage: python exact_p6_check.py n:d:c[:P] [...]     (c may be a fraction, e.g. 10/26)
"""
import sys, json, time
from math import comb, lcm
from fractions import Fraction
import numpy as np
import mpmath as mp

sys.path.insert(0, "/workspace/targets/heat-smoothing-real/code_A")
from hs_common import krawtchouk_values  # noqa: E402
from sym_u import SymU, obj_ratio, obj_poincare, run_starts, starts_for, accurate_Q  # noqa: E402


def int_krawtchouk(n, dmax):
    K = [[1] * (n + 1)]
    if dmax > 1:
        K.append([n - 2 * j for j in range(n + 1)])
    for m in range(1, dmax - 1):
        K.append([((n - 2 * j) * K[m][j] - (n - m + 1) * K[m - 1][j]) // (m + 1) for j in range(n + 1)])
    return K[:dmax]


def regenerate(n, d, p, rng, mode="W"):
    S = SymU(n, d, p, krawtchouk_values(n))
    if mode == "W":
        val, u = run_starts(obj_ratio(S, S.M, +1), starts_for(S, rng))
        fl = float(np.exp(val)) / d
    else:
        val, u = run_starts(obj_poincare(S), starts_for(S, rng))
        fl = float(val) / d
    v = S.proj(u)
    Qm = accurate_Q(n, d, p, as_mp=True)
    vm = np.array([mp.mpf(float(x)) for x in v], dtype=object)
    v0 = vm.copy()
    for q in Qm:
        v0 = v0 - mp.fsum(q * vm) * q
    pm = mp.mpf(p)
    F0 = [v0[j] / mp.power(mp.binomial(n, j) / mp.power(2, n), 1 / pm) for j in range(n + 1)]
    return fl, F0


def exact_check(n, d, c, mode="W"):
    t0 = time.time()
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    me = [((-1) ** s * int(m), int(e)) for s, m, e, _ in (mp.mpf(x)._mpf_ for x in F0)]
    E0 = min(e for m, e in me if m)
    A = [m << (e - E0) if m >= 0 else -((-m) << (e - E0)) for m, e in me]
    K = int_krawtchouk(n, d)
    w = [comb(n, j) for j in range(n + 1)]
    dens = [2 ** n * comb(n, m) for m in range(d)]
    L = 1
    for x in dens:
        L = lcm(L, x)
    nums = [sum(w[j] * A[j] * K[m][j] for j in range(n + 1)) for m in range(d)]
    rel = max((abs(nums[m]) / max(1, sum(w[j] * abs(A[j] * K[m][j]) for j in range(n + 1))) for m in range(d)),
              default=0.0)
    G = [A[j] * L - sum(nums[m] * (L // dens[m]) * K[m][j] for m in range(d)) for j in range(n + 1)]
    for m in range(d):
        assert sum(w[j] * G[j] * K[m][j] for j in range(n + 1)) == 0, "not in tail space"
    H = [n * G[j] - (j * G[j - 1] if j > 0 else 0) - ((n - j) * G[j + 1] if j < n else 0) for j in range(n + 1)]
    cF = Fraction(c)
    mp.mp.dps = 60
    if mode == "W":
        num6 = sum(w[j] * H[j] ** 6 for j in range(n + 1))
        den6 = 64 * sum(w[j] * G[j] ** 6 for j in range(n + 1))
        ok = num6 * cF.denominator ** 6 < den6 * (cF.numerator * d) ** 6
        ratio = mp.power(mp.mpf(num6) / mp.mpf(den6), mp.mpf(1) / 6) / d
    else:
        # P = E[(Delta F) F^5] / E[F^6] = sum w H G^5 / (2 sum w G^6); (C1) at rate c d needs P >= c d.
        numP = sum(w[j] * H[j] * G[j] ** 5 for j in range(n + 1))
        denP = 2 * sum(w[j] * G[j] ** 6 for j in range(n + 1))
        ok = numP * cF.denominator < denP * cF.numerator * d
        ratio = mp.mpf(numP) / mp.mpf(denP) / d
    sign_changes = sum(1 for j in range(n) if G[j] * G[j + 1] < 0)
    return dict(n=n, d=d, p=6, mode=mode, float_ratio_over_d=fl, exact_ratio_over_d=mp.nstr(ratio, 15),
                claimed_bound=str(cF), rigorous_less_than_bound=bool(ok), rel_moment_of_rounded_F0=float(rel),
                sign_changes=sign_changes, secs=round(time.time() - t0, 1))


if __name__ == "__main__":
    for cell in sys.argv[1:]:
        parts = cell.split(":")
        mode = parts[3] if len(parts) > 3 else "W"
        print(json.dumps(exact_check(int(parts[0]), int(parts[1]), parts[2], mode)), flush=True)
