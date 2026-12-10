"""Paper audit 1 (version 2): independent exact check of the root data of Q_k (Remark 5.24, Proposition 5.20).

Q_k(nu) = prod_{j<k} (nu + 2j + 1) - (2k+1)!!,  k = 1..KMAX (default 64).

For every k the script computes, with code that shares nothing with the stored programs:
  (A) the number of roots with Re nu > 0 from the Hurwitz minors Delta_1..Delta_k, computed exactly by
      fraction-free (Bareiss) elimination of the integer Hurwitz matrix; the count is the number of sign changes
      of a_0, Delta_1, Delta_2/Delta_1, ..., Delta_k/Delta_{k-1}; a zero minor is reported (none occurs);
  (B) the same number from the argument principle along the imaginary axis: if Theta_k is not in 2*pi*Z, it is
      1 + 2*floor(Theta_k / (2*pi)), where y_k > 0 solves prod_{j<k} (y^2 + (2j+1)^2) = ((2k+1)!!)^2 and
      Theta_k = sum_{j<k} arctan(y_k / (2j+1)); computed with 60 digits;
  (C) exact gcd(U, V) over Q, where Q_k(iy) = U(y) + i V(y): degree 0 means no purely imaginary root;
  (D) exact gcd(Q_k, Q_k') over Q: degree 0 means all roots are simple;
  (E) real-root isolation by Descartes' rule of signs: the real roots and their location.
Also: the monotonicity of y_k and Theta_k for k <= KMON (default 3000) and the bound y_k^2 < 8(k+1) used in the
audit's proof that Theta_k increases; and 50-digit roots for k = 11, 12, 55, 56 (simultaneous iteration).

Run: python3 roots_exact_audit1.py [KMAX] [KMON] > roots_exact_audit1.txt
"""
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 64
KMON = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
mp.mp.dps = 60
nu, y = sp.symbols("nu y")


def dfact_odd(k):
    """(2k+1)!! = 1*3*...*(2k+1)."""
    r = 1
    for j in range(k + 1):
        r *= 2 * j + 1
    return r


def q_coeffs(k):
    """Integer coefficients of Q_k, highest degree first."""
    c = [1]
    for j in range(k):
        a = 2 * j + 1
        nc = [0] * (len(c) + 1)
        for i, ci in enumerate(c):
            nc[i] += ci
            nc[i + 1] += a * ci
        c = nc
    c[-1] -= dfact_odd(k)
    return c


def hurwitz_minors(a):
    """Leading principal minors of the Hurwitz matrix of a_0 x^d + ... + a_d, by Bareiss elimination."""
    d = len(a) - 1

    def coef(m):
        return a[m] if 0 <= m <= d else 0

    M = [[coef(2 * (j + 1) - (i + 1)) for j in range(d)] for i in range(d)]
    minors = []
    prev = 1
    for p in range(d):
        piv = M[p][p]
        minors.append(piv)
        if piv == 0:
            return minors, False
        for i in range(p + 1, d):
            for j in range(p + 1, d):
                M[i][j] = (M[i][j] * piv - M[i][p] * M[p][j]) // prev
            M[i][p] = 0
        prev = piv
    return minors, True


def rhp_count_hurwitz(a):
    minors, ok = hurwitz_minors(a)
    if not ok:
        return None, minors
    seq = [Fraction(a[0]), Fraction(minors[0])]
    for i in range(1, len(minors)):
        seq.append(Fraction(minors[i], minors[i - 1]))
    changes = sum(1 for u, v in zip(seq, seq[1:]) if (u > 0) != (v > 0))
    return changes, minors


def theta(k):
    """y_k and Theta_k with 60 digits; the equation is written as sum_j log(1 + y^2/(2j+1)^2) = 2 log(2k+1)."""
    target = 2 * mp.log(2 * k + 1)

    def F(yy):
        return mp.fsum(mp.log1p((yy / (2 * j + 1)) ** 2) for j in range(k)) - target

    lo, hi = mp.mpf(0), mp.mpf(2 * k + 1)
    while F(hi) < 0:
        hi *= 2
    yk = mp.findroot(F, (lo, hi), solver="anderson")
    th = mp.fsum(mp.atan(yk / (2 * j + 1)) for j in range(k))
    return yk, th


def theta_fast(k, y0):
    """The same in double precision (Newton from y0), for the monotonicity scan."""
    aj = np.arange(k, dtype=float) * 2 + 1
    target = 2 * np.log(2 * k + 1)
    yy = y0
    for _ in range(100):
        F = np.log1p((yy / aj) ** 2).sum() - target
        dF = (2 * yy / (aj ** 2 + yy ** 2)).sum()
        step = F / dF
        yy -= step
        if abs(step) < 1e-15 * max(1.0, yy):
            break
    return yy, np.arctan(yy / aj).sum()


def dist_2piZ(t):
    r = t / (2 * mp.pi)
    return abs(r - mp.nint(r)) * 2 * mp.pi


print(f"Q_k(nu) = prod_(j<k)(nu+2j+1) - (2k+1)!!, k = 1..{KMAX}")
print("columns: k, n, (A) #Re>0 from Hurwitz minors (exact), (B) 1+2floor(Theta_k/2pi), Theta_k, dist(Theta_k,2piZ),")
print("         (C) deg gcd(U,V) [0 = no imaginary root], (D) deg gcd(Q,Q') [0 = simple roots], (E) real roots")
mins = []
allok = True
for k in range(1, KMAX + 1):
    a = q_coeffs(k)
    nR, minors = rhp_count_hurwitz(a)
    yk, th = theta(k)
    dist = dist_2piZ(th)
    nB = 1 + 2 * int(mp.floor(th / (2 * mp.pi)))
    P = sp.Poly(a, nu, domain="ZZ")
    d = len(a) - 1
    ucoef, vcoef = {}, {}
    for m, am in enumerate(a):
        e = d - m
        if e % 2 == 0:
            ucoef[e] = am * (-1) ** (e // 2)
        else:
            vcoef[e] = am * (-1) ** ((e - 1) // 2)
    Ure = sp.Poly.from_dict({(e,): c for e, c in ucoef.items()}, y, domain="QQ")
    Vim = sp.Poly.from_dict({(e,): c for e, c in vcoef.items()}, y, domain="QQ")
    gUV = sp.gcd(Ure, Vim).degree()
    gQ = sp.gcd(P, P.diff(nu)).degree()
    ivs = P.intervals()
    reals = []
    for (lo, hi), mult in ivs:
        reals.append((Fraction(int(lo.p), int(lo.q)), Fraction(int(hi.p), int(hi.q)), mult))
    has2 = any(lo <= 2 <= hi for lo, hi, m in reals) and P.eval(2) == 0
    others = [(lo, hi) for lo, hi, m in reals if not (lo <= 2 <= hi)]
    others_below = all(hi < -1 for lo, hi in others)
    n_expected_others = 1 if k % 2 == 0 else 0
    real_ok = has2 and others_below and len(others) == n_expected_others and all(m == 1 for _, _, m in reals)
    ok = (nR == nB) and gUV == 0 and gQ == 0 and real_ok
    allok &= ok
    mins.append((dist, k))
    rr = "2" + ("" if not others else ", one in (%.4f, %.4f)" % (float(others[0][0]), float(others[0][1])))
    print(f"k={k:3d} n={2*k+2:3d} (A) {nR} (B) {nB} Theta={mp.nstr(th, 12):>16s} dist={mp.nstr(dist, 6):>9s} "
          f"(C) {gUV} (D) {gQ} (E) {rr} {'ok' if ok else 'MISMATCH'}", flush=True)
mins.sort()
print(f"min dist(Theta_k, 2piZ) over k <= {KMAX}: {mp.nstr(mins[0][0], 6)} at k = {mins[0][1]}; next {mp.nstr(mins[1][0], 6)} at k = {mins[1][1]}")
print("all checks consistent for k <= %d: %s" % (KMAX, allok))

print("\nMonotonicity (double precision, Newton): y_k and Theta_k for k = 1..%d" % KMON)
prev_y, prev_t = None, None
mono = True
bound = True
first_cross = {}
yk = 2.0
for k in range(1, KMON + 1):
    yk, th = theta_fast(k, max(yk, 1.0))
    if k >= 2 and yk * yk >= 8 * (k + 1):
        bound = False
    if prev_y is not None and not (yk > prev_y and th > prev_t):
        mono = False
        print("  NOT monotone at k =", k)
    m = int(np.floor(th / (2 * np.pi)))
    if m not in first_cross:
        first_cross[m] = k
    prev_y, prev_t = yk, th
print(f"  y_k and Theta_k strictly increasing for k <= {KMON}: {mono}; y_k^2 < 8(k+1) for 2 <= k <= {KMON}: {bound}")
print("  first k with floor(Theta_k/2pi) = m (so 1+2m roots with Re nu > 0):",
      ", ".join(f"m={m}: k={kk}" for m, kk in sorted(first_cross.items())))
print(f"  Theta_{KMON} = {prev_t:.10g}, y_{KMON} = {prev_y:.10g}")

print("\n50-digit roots (simultaneous iteration) with largest real part other than 2:")
mp.mp.dps = 60
for k in (11, 12, 55, 56):
    a = q_coeffs(k)
    roots = mp.polyroots([mp.mpf(c) for c in a], maxsteps=400, extraprec=600)
    roots = sorted(roots, key=lambda r: -mp.re(r))
    others = [r for r in roots if abs(r - 2) > mp.mpf(10) ** -30]
    top = [r for r in others if mp.im(r) > 0][:2]
    print(f"  k={k}: " + "; ".join(f"{mp.nstr(mp.re(r), 9)} +- {mp.nstr(mp.im(r), 9)}i" for r in top)
          + f"; #roots with Re>0 = {sum(1 for r in roots if mp.re(r) > 0)}")
