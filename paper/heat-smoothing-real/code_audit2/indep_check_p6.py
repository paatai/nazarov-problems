"""Paper auditor 2: independent exact re-check of the p = 6 certificates of Proposition G / Table 1.

The candidate F0 is regenerated with the paper's own code (code/exact_p6_check.regenerate, seed 11), because any
candidate that passes the exact test is a valid certificate.  Everything after that is re-implemented here:
  * exact integers A_j from the mpf mantissas/exponents (no rounding), checked to reproduce F0 exactly;
  * integer Krawtchouk values with divmod (every division in the recurrence asserted exact);
  * the exact projection G (same formula as the paper), then an INDEPENDENT tail test that does not use the
    Krawtchouk values at all: sum_j C(n,j) G_j j^m = 0 for all m < d (span{K_0..K_{d-1}} = polynomials of degree < d);
  * H = 2 Delta G by the symmetric formula, which is itself brute-forced on small cubes (small_cube_checks);
  * R = (||Delta G||_6/||G||_6)^6 and P = E[(Delta G)G^5]/E[G^6] as exact Fractions; digits of R^{1/6}/d by an
    integer 6th root, digits of P/d by integer division; comparison with every bound quoted in the paper.
Usage: python3 indep_check_p6.py            (all seven cells of Table 1 + small-cube checks)
"""
import os, sys, time, itertools, random
from math import comb, lcm, isqrt
from fractions import Fraction

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True
CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
sys.path.insert(0, os.path.abspath(CODE))
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402
from exact_p6_check import regenerate  # noqa: E402  (candidate generator only)


def iroot(x, k):
    """floor(x^(1/k)) for integer x >= 0."""
    if x < 2:
        return x
    r = int(round(float(mp.power(mp.mpf(x), mp.mpf(1) / k))))  # initial guess at current mp precision
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r


def krawtchouk_exact(n, dmax):
    K = [[1] * (n + 1)]
    if dmax > 1:
        K.append([n - 2 * j for j in range(n + 1)])
    for m in range(1, dmax - 1):
        row = []
        for j in range(n + 1):
            q, r = divmod((n - 2 * j) * K[m][j] - (n - m + 1) * K[m - 1][j], m + 1)
            assert r == 0, ("inexact Krawtchouk division", n, m, j)
            row.append(q)
        K.append(row)
    return K[:dmax]


def exact_ints(F0):
    me = []
    for x in F0:
        s, man, e, _ = mp.mpf(x)._mpf_
        me.append(((-1) ** s * int(man), int(e)))
    E0 = min(e for m, e in me if m)
    A = [m * 2 ** (e - E0) if m else 0 for m, e in me]
    # A_j * 2^E0 must reproduce F0(j) exactly
    for a, x in zip(A, F0):
        assert mp.ldexp(mp.mpf(a), E0) == x
    return A, E0


def certify(n, d, mode, bounds):
    t0 = time.time()
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    A, E0 = exact_ints(F0)
    w = [comb(n, j) for j in range(n + 1)]
    K = krawtchouk_exact(n, d)
    dens = [2 ** n * comb(n, m) for m in range(d)]
    L = 1
    for x in dens:
        L = lcm(L, x)
    nums = [sum(w[j] * A[j] * K[m][j] for j in range(n + 1)) for m in range(d)]
    G = [A[j] * L - sum(nums[m] * (L // dens[m]) * K[m][j] for m in range(d)) for j in range(n + 1)]
    assert any(G), "G is zero"
    # independent tail test: power moments
    t = [w[j] * G[j] for j in range(n + 1)]
    u = t[:]
    bad = 0
    for m in range(d):
        if sum(u) != 0:
            bad += 1
        u = [u[j] * j for j in range(n + 1)]
    # the level-d moment must be nonzero for a genuine level-d function (not needed for the proof)
    lev_d = sum(u) != 0
    H = [n * G[j] - (j * G[j - 1] if j > 0 else 0) - ((n - j) * G[j + 1] if j < n else 0) for j in range(n + 1)]
    out = dict(n=n, d=d, mode=mode, tail_moment_failures=bad, level_d_moment_nonzero=lev_d,
               bits_G=max(abs(g).bit_length() for g in G))
    if mode == "W":
        num = sum(w[j] * H[j] ** 6 for j in range(n + 1))
        den = 64 * sum(w[j] * G[j] ** 6 for j in range(n + 1))
        R = Fraction(num, den)                       # (||Delta G||_6/||G||_6)^6
        digits = 15
        root = iroot(num * 10 ** (6 * digits) // den, 6)  # floor(10^digits * R^{1/6})
        # R^{1/6}/d in [root, root+1) / (d 10^digits)
        lo = Fraction(root, d * 10 ** digits)
        hi = Fraction(root + 1, d * 10 ** digits)
        out["ratio_over_d_in"] = (f"{float(lo):.15f}", f"{float(hi):.15f}")
        for b in bounds:
            c = Fraction(b)
            out[f"< {b}"] = R < (c * d) ** 6
    else:
        num = sum(w[j] * H[j] * G[j] ** 5 for j in range(n + 1))
        den = 2 * sum(w[j] * G[j] ** 6 for j in range(n + 1))
        P = Fraction(num, den)                       # E[(Delta G) G^5] / E[G^6]
        digits = 15
        q = (num * 10 ** digits) // (den * d)
        out["ratio_over_d_in"] = (f"{q / 10 ** digits:.15f}", f"{(q + 1) / 10 ** digits:.15f}")
        out["numerator_positive"] = num > 0
        for b in bounds:
            c = Fraction(b)
            out[f"< {b}"] = P < c * d
    sc = sum(1 for j in range(n) if G[j] * G[j + 1] < 0)
    out["sign_changes"] = sc
    out["float_ratio_over_d"] = fl
    out["secs"] = round(time.time() - t0, 1)
    return out


def small_cube_checks():
    """Brute force on {-1,1}^n: symmetric Delta formula, Krawtchouk = sum_{|S|=m} w_S, tail membership of G."""
    rng = random.Random(5)
    msgs = []
    for n in range(1, 11):
        pts = list(itertools.product((1, -1), repeat=n))
        F = [Fraction(rng.randint(-50, 50), rng.randint(1, 9)) for _ in range(n + 1)]
        f = {x: F[sum(1 for a in x if a == -1)] for x in pts}
        ok = True
        for x in pts:
            j = sum(1 for a in x if a == -1)
            lap = sum((f[x] - f[x[:i] + (-x[i],) + x[i + 1:]]) / 2 for i in range(n))
            Hj = n * F[j] - (j * F[j - 1] if j > 0 else 0) - ((n - j) * F[j + 1] if j < n else 0)
            ok &= (2 * lap == Hj)
        K = krawtchouk_exact(n, n + 1)
        okK = True
        for x in pts[:: max(1, len(pts) // 64)]:
            j = sum(1 for a in x if a == -1)
            for m in range(n + 1):
                s = sum(np.prod([x[i] for i in S]) if S else 1 for S in itertools.combinations(range(n), m))
                okK &= (int(s) == K[m][j])
        msgs.append(f"n={n}: symmetric Delta formula {'OK' if ok else 'FAIL'}, Krawtchouk=sum_|S|=m w_S {'OK' if okK else 'FAIL'}")
    # full pipeline on a small cube: random integer A, exact projection as in the paper, Walsh coefficients by brute force
    for (n, d) in [(8, 3), (10, 4), (9, 5)]:
        pts = list(itertools.product((1, -1), repeat=n))
        A = [rng.randint(-10 ** 6, 10 ** 6) for _ in range(n + 1)]
        w = [comb(n, j) for j in range(n + 1)]
        K = krawtchouk_exact(n, d)
        dens = [2 ** n * comb(n, m) for m in range(d)]
        L = 1
        for x in dens:
            L = lcm(L, x)
        nums = [sum(w[j] * A[j] * K[m][j] for j in range(n + 1)) for m in range(d)]
        G = [A[j] * L - sum(nums[m] * (L // dens[m]) * K[m][j] for m in range(d)) for j in range(n + 1)]
        worst = 0
        for m in range(n + 1):
            for S in itertools.combinations(range(n), m):
                c = sum(G[sum(1 for a in x if a == -1)] * int(np.prod([x[i] for i in S]) if S else 1) for x in pts)
                if m < d and c != 0:
                    worst += 1
        msgs.append(f"pipeline n={n}, d={d}: Walsh coefficients with |S|<d that are nonzero = {worst}")
    return msgs


if __name__ == "__main__":
    for line in small_cube_checks():
        print(line, flush=True)
    cells = [
        (100, 32, "W", ["0.468976", "0.46898"]),
        (200, 64, "W", ["0.425939", "0.42594"]),
        (400, 128, "W", ["0.397732", "0.39774"]),
        (800, 256, "W", ["0.379138", "0.37914"]),
        (1600, 512, "W", ["0.36722", "0.3673", "0.367220"]),
        (400, 96, "P", ["0.373105", "10/26"]),
        (800, 128, "P", ["0.361404", "10/26"]),
    ]
    for n, d, mode, bounds in cells:
        print(certify(n, d, mode, bounds), flush=True)
