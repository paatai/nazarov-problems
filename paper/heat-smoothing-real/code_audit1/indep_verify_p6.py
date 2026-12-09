"""Paper audit 1: independent re-verification of the p = 6 certificates of Proposition G / Table 1.

For each cell, the candidate is regenerated with exact_p6_check.regenerate (fresh default_rng(11), as in the
certificate), converted to integers A_j exactly, and projected to G_j exactly as exact_p6_check.exact_check does.
Then, independently of the script's own checks:
  (1) the integer Krawtchouk table of the script is compared with a second computation (truncated power series
      (1-z)^j (1+z)^(n-j), updated by division by (1+z) and multiplication by (1-z));
  (2) tail-space membership of G is checked against monomials: sum_j C(n,j) G_j j^i == 0 for all i < d (exact);
      this does not use Krawtchouk polynomials at all;
  (3) the sixth-power sums are recomputed and compared, in exact integer arithmetic, with every bound quoted in the
      paper (six-digit bounds, the hostile audit's bounds, 10/26);
  (4) the exact ratio is printed to 30 digits, with sign changes, L^6-mass quantiles of G and of F0, the relative
      Krawtchouk moments of A (as log10), and SHA-256 hashes of A and G (determinism across runs).
Run single-threaded:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 indep_verify_p6.py CODE_DIR
"""
import os, sys, json, time, hashlib, math
from math import comb, lcm
from fractions import Fraction

CODE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/audit1-work/code"
sys.path.insert(0, CODE)
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402
from exact_p6_check import regenerate, int_krawtchouk  # noqa: E402

CELLS = [(100, 32, "W", "0.468976", "0.46898"), (200, 64, "W", "0.425939", "0.42594"),
         (400, 128, "W", "0.397732", "0.39774"), (800, 256, "W", "0.379138", "0.37914"),
         (1600, 512, "W", "0.36722", "0.3673"), (400, 96, "P", "0.373105", "10/26"),
         (800, 128, "P", "0.361404", "10/26")]


def kraw_series(n, d):
    """K[m][j] for m < d via truncated series of (1-z)^j (1+z)^(n-j)."""
    P = [comb(n, m) for m in range(d)]
    cols = [P[:]]
    for j in range(n):
        Q = [0] * d
        for m in range(d):
            Q[m] = P[m] - (Q[m - 1] if m else 0)
        P = [Q[m] - (Q[m - 1] if m else 0) for m in range(d)]
        cols.append(P[:])
    return [[cols[j][m] for j in range(n + 1)] for m in range(d)]


def log10_ratio(a, b):
    if a == 0:
        return float("-inf")
    return math.log10(abs(a)) - math.log10(abs(b))


def quantiles(mass, levels=(0.05, 0.25, 0.5, 0.75, 0.95)):
    tot = sum(mass)
    out, cum, k = [], 0, 0
    for j, x in enumerate(mass):
        cum += x
        while k < len(levels) and cum * 10 ** 6 >= int(levels[k] * 10 ** 6) * tot:
            out.append(j)
            k += 1
    return out


def less(num, den, c, d, sixth):
    cF = Fraction(c)
    if sixth:
        return num * cF.denominator ** 6 < den * (cF.numerator * d) ** 6
    return num * cF.denominator < den * cF.numerator * d


def run(n, d, mode, c6, chost):
    t0 = time.time()
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    me = [((-1) ** s * int(m), int(e)) for s, m, e, _ in (mp.mpf(x)._mpf_ for x in F0)]
    E0 = min(e for m, e in me if m)
    A = [m * 2 ** (e - E0) for m, e in me]
    K = int_krawtchouk(n, d)
    K2 = kraw_series(n, d)
    kraw_same = (K == K2)
    w = [comb(n, j) for j in range(n + 1)]
    dens = [2 ** n * comb(n, m) for m in range(d)]
    L = 1
    for x in dens:
        L = lcm(L, x)
    nums = [sum(w[j] * A[j] * K2[m][j] for j in range(n + 1)) for m in range(d)]
    rel_log10 = max(log10_ratio(nums[m], sum(w[j] * abs(A[j] * K2[m][j]) for j in range(n + 1))) for m in range(d))
    G = [A[j] * L - sum(nums[m] * (L // dens[m]) * K2[m][j] for m in range(d)) for j in range(n + 1)]
    assert any(G), "G is zero"
    # (2) monomial moments, independent of Krawtchouk
    pw = [1] * (n + 1)
    mono_ok = True
    for i in range(d):
        if sum(w[j] * G[j] * pw[j] for j in range(n + 1)) != 0:
            mono_ok = False
            break
        pw = [pw[j] * j for j in range(n + 1)]
    H = [n * G[j] - (j * G[j - 1] if j > 0 else 0) - ((n - j) * G[j + 1] if j < n else 0) for j in range(n + 1)]
    G6 = [g ** 6 for g in G]
    den6 = sum(w[j] * G6[j] for j in range(n + 1))
    mp.mp.dps = 80
    rec = dict(n=n, d=d, mode=mode, kraw_tables_agree=kraw_same, tail_by_monomials=mono_ok,
               rel_moment_log10=round(rel_log10, 1), float_ratio_over_d=fl)
    if mode == "W":
        num6 = sum(w[j] * H[j] ** 6 for j in range(n + 1))
        num, den = num6, 64 * den6
        ratio = mp.power(mp.mpf(num) / mp.mpf(den), mp.mpf(1) / 6) / d
        rec["less_than_sixdigit_" + c6] = less(num, den, c6, d, True)
        rec["less_than_hostile_" + chost] = less(num, den, chost, d, True)
        rec["less_than_sixdigit_minus_1e-6"] = less(num, den, str(Fraction(c6) - Fraction(1, 10 ** 6)), d, True)
    else:
        num = sum(w[j] * H[j] * G[j] ** 5 for j in range(n + 1))
        den = 2 * den6
        ratio = mp.mpf(num) / mp.mpf(den) / d
        rec["less_than_sixdigit_" + c6] = less(num, den, c6, d, False)
        rec["less_than_10/26"] = less(num, den, "10/26", d, False)
        rec["less_than_sixdigit_minus_1e-6"] = less(num, den, str(Fraction(c6) - Fraction(1, 10 ** 6)), d, False)
    rec["exact_ratio_over_d_30"] = mp.nstr(ratio, 30)
    rec["sign_changes_G"] = sum(1 for j in range(n) if G[j] * G[j + 1] < 0)
    rec["zeros_G"] = sum(1 for g in G if g == 0)
    rec["mass_quantiles_G_5_25_50_75_95"] = quantiles([w[j] * G6[j] for j in range(n + 1)])
    rec["sha256_A"] = hashlib.sha256(",".join(map(str, A)).encode()).hexdigest()[:16]
    rec["sha256_G"] = hashlib.sha256(",".join(map(str, G)).encode()).hexdigest()[:16]
    rec["bits_G_max"] = max(abs(g).bit_length() for g in G)
    rec["secs"] = round(time.time() - t0, 1)
    return rec


if __name__ == "__main__":
    for cell in CELLS:
        print(json.dumps(run(*cell)), flush=True)
