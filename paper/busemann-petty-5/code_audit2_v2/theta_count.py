"""Independent check of the root facts of Remark rem:roots (Paper 95, version 2), by the argument principle.

    Q_k(nu) = F_k(nu) - c_k,   F_k(nu) = prod_{j<k} (nu + 2j + 1),   c_k = (2k+1)!!.

On the imaginary axis |F_k(iy)|^2 = prod_j (y^2 + (2j+1)^2) increases strictly in |y|, so |F_k(iy)| = c_k exactly at y = +-y_k,
and Q_k(iy) = 0 iff y = +-y_k and arg F_k(i y_k) = Theta_k := sum_j arctan(y_k/(2j+1)) lies in 2 pi Z.  If Theta_k is not in
2 pi Z, following arg Q_k(iy) for y from 0 to infinity (|F_k| < c_k on [0, y_k), |F_k| > c_k beyond) and closing by a large
half-circle gives
    #{roots of Q_k with Re nu > 0} = 1 + 2 * floor(Theta_k / (2 pi)).
Rigour: y_k^2 is bracketed by rationals a < y_k^2 < b by exact integer sign tests of prod_j (x + (2j+1)^2) - c_k^2 (increasing
in x > 0); Theta is increasing in y, so Theta_k lies in [Theta(sqrt a), Theta(sqrt b)], which is evaluated in multiprecision
interval arithmetic.  This uses neither Routh arrays nor Sturm sequences nor root finding.

Cross-check: high-precision numerical roots for selected k: the count of roots with Re > 0, the pair with
the largest real part other than 2, and simplicity (minimal distance between roots).

Run: python3 theta_count.py [KMAX] [KEXT] > theta_count.txt     (defaults 64 and 400; KEXT only for the extended scan)
"""
import sys
from fractions import Fraction

import mpmath as mp
from mpmath import iv

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 64
KEXT = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def dfact(k):
    c = 1
    for i in range(1, 2 * k + 2, 2):
        c *= i
    return c


def sign_G(k, x):
    """sign of prod_j (x + (2j+1)^2) - c_k^2 at a rational x = p/q, exactly."""
    p, q = x.numerator, x.denominator
    prod = 1
    for j in range(k):
        prod *= p + (2 * j + 1) ** 2 * q
    rhs = dfact(k) ** 2 * q ** k
    return (prod > rhs) - (prod < rhs)


def mpf_to_fraction(v):
    m, e = mp.mpf(v).man_exp
    return Fraction(int(m)) * (Fraction(2) ** e)


def bracket_yk2(k):
    """rationals a < y_k^2 < b, verified by exact sign tests."""
    mp.mp.dps = 80
    c2 = mp.mpf(dfact(k)) ** 2
    f = lambda x: mp.fsum(mp.log(x + (2 * j + 1) ** 2) for j in range(k)) - mp.log(c2)
    lo, hi = mp.mpf(0), mp.mpf(1)
    while f(hi) <= 0:
        lo, hi = hi, 2 * hi
    x0 = mp.findroot(f, (lo, hi), solver="anderson")
    rel = mp.mpf(10) ** -40
    a, b = mpf_to_fraction(x0 * (1 - rel)), mpf_to_fraction(x0 * (1 + rel))
    sa, sb = sign_G(k, a), sign_G(k, b)
    if not (sa < 0 < sb):
        raise RuntimeError(f"bracket failed for k={k}: signs {sa}, {sb}")
    return a, b


def theta_interval(k, a, b):
    iv.dps = 60
    ya = iv.sqrt(iv.mpf(a.numerator) / iv.mpf(a.denominator))
    yb = iv.sqrt(iv.mpf(b.numerator) / iv.mpf(b.denominator))
    lo = sum((iv.atan2(ya, iv.mpf(2 * j + 1)) for j in range(k)), iv.mpf(0))
    hi = sum((iv.atan2(yb, iv.mpf(2 * j + 1)) for j in range(k)), iv.mpf(0))
    return lo, hi  # Theta_k lies in [lo.a, hi.b]


def lower(x):
    return mp.make_mpf(x._mpi_[0])


def upper(x):
    return mp.make_mpf(x._mpi_[1])


def analyse(k):
    a, b = bracket_yk2(k)
    lo, hi = theta_interval(k, a, b)
    theta = iv.mpf([lower(lo), upper(hi)])
    twopi = iv.pi * 2
    q = theta / twopi
    m_lo, m_hi = int(mp.floor(lower(q))), int(mp.floor(upper(q)))
    tlo, thi = lower(theta), upper(theta)
    if m_lo != m_hi or lower(q) == m_lo:
        return dict(k=k, ok=False, tlo=tlo, thi=thi)
    m = m_lo
    dist_lo = min(lower(theta - twopi * m), lower(twopi * (m + 1) - theta))
    mp.mp.dps = 30
    return dict(k=k, ok=True, tlo=tlo, thi=thi, m=m, nplus=1 + 2 * m, dist=dist_lo,
                yk=mp.sqrt(mp.mpf(a.numerator) / a.denominator))


def numeric_roots(k):
    mp.mp.dps = 40 + 3 * k
    coeffs = [mp.mpf(1)]
    for j in range(k):
        new = [mp.mpf(0)] * (len(coeffs) + 1)
        for i, cf in enumerate(coeffs):
            new[i] += cf
            new[i + 1] += cf * (2 * j + 1)
        coeffs = new
    coeffs[-1] -= dfact(k)
    rts = mp.polyroots(coeffs, maxsteps=800, extraprec=30 * k)
    return rts


def main():
    out = sys.stdout
    print("Part 1. Rigorous argument-principle count, k = 1..%d (n = 2k+2 <= %d)" % (KMAX, 2 * KMAX + 2), file=out)
    print(" k    n   y_k (20 digits)          Theta_k/(2 pi) in             #Re>0  dist(Theta_k, 2piZ) >=", file=out)
    allok = True
    rows = {}
    for k in range(1, KMAX + 1):
        r = analyse(k)
        rows[k] = r
        if not r["ok"]:
            allok = False
            print(f"{k:2d} {2*k+2:4d}   UNDECIDED  Theta in [{mp.nstr(r['tlo'], 25)}, {mp.nstr(r['thi'], 25)}]", file=out)
            continue
        twopi = 2 * mp.pi
        print(f"{k:2d} {2*k+2:4d}   {mp.nstr(r['yk'], 20):>22}  [{mp.nstr(r['tlo']/twopi, 15)}, {mp.nstr(r['thi']/twopi, 15)}]"
              f"   {r['nplus']}     {mp.nstr(r['dist'], 6)}", file=out)
    print(f"all k <= {KMAX} decided: {allok}", file=out)
    groups = {}
    for k in range(1, KMAX + 1):
        groups.setdefault(rows[k]["nplus"], []).append(k)
    for npl, ks in sorted(groups.items()):
        print(f"  #roots with Re>0 = {npl}: k = {ks[0]}..{ks[-1]} ({len(ks)} values, contiguous: {ks == list(range(ks[0], ks[-1]+1))})", file=out)
    dmin = min((rows[k]["dist"], k) for k in range(1, KMAX + 1))
    print(f"  no root of Q_k on iR for k <= {KMAX}; min over k of dist(Theta_k, 2piZ) >= {mp.nstr(dmin[0], 6)} at k = {dmin[1]}", file=out)
    print(f"  k <= 11: only nu = 2 has Re >= 0: {all(rows[k]['nplus'] == 1 for k in range(1, 12))}", file=out)

    print("\nPart 2. High-precision numerical roots for selected k", file=out)
    for k in [2, 3, 4, 11, 12, 30, 55, 56, 64]:
        if k > KMAX:
            continue
        rts = numeric_roots(k)
        mp.mp.dps = 30
        npos = sum(1 for z in rts if mp.re(z) > 0)
        others = [z for z in rts if abs(z - 2) > mp.mpf(10) ** -10]
        top = max(others, key=lambda z: (mp.re(z), mp.im(z))) if others else None
        mind = min(abs(rts[i] - rts[j]) for i in range(len(rts)) for j in range(i + 1, len(rts))) if len(rts) > 1 else None
        npos_pairs = sorted({(mp.nstr(mp.re(z), 9), mp.nstr(abs(mp.im(z)), 9)) for z in others if mp.re(z) > 0})
        print(f"k={k:2d}: #Re>0 = {npos} (argument principle: {rows[k]['nplus']}); "
              f"largest Re other than 2: {mp.nstr(mp.re(top), 9)} +- {mp.nstr(abs(mp.im(top)), 9)}i; "
              f"min root separation {mp.nstr(mind, 4) if mind is not None else '-'}", file=out)
        if npos_pairs:
            print(f"      roots other than 2 with Re>0 (Re, |Im|): {npos_pairs}", file=out)

    print("\nPart 3. Bound behind the simplicity of all roots: sup over [-(2k-1), -1] of |F_k| <= 2^k (k-1)! < c_k", file=out)
    ok3 = True
    for k in range(1, KMAX + 1):
        bound = 2 ** k
        for i in range(1, k):
            bound *= i
        ok3 &= bound < dfact(k)
    print(f"  2^k (k-1)! < (2k+1)!! for all k <= {KMAX}: {ok3} (true for every k: the ratio is k * prod_i (2i+1)/(2i) > k)", file=out)
    worst = 0
    mp.mp.dps = 30
    for k in range(1, KMAX + 1):
        npts = 4000
        for t in range(npts + 1):
            nu = -1 - (2 * k - 2) * mp.mpf(t) / npts
            val = mp.fprod(abs(nu + 2 * j + 1) for j in range(k)) / dfact(k)
            worst = max(worst, val)
    print(f"  sampled max of |F_k|/c_k on [-(2k-1), -1], k <= {KMAX}: {mp.nstr(worst, 6)} (< 1)", file=out)

    if KEXT > KMAX:
        print(f"\nPart 4. Extended scan (information only), k = {KMAX+1}..{KEXT}", file=out)
        changes = []
        prev = rows[KMAX]["nplus"]
        dmin_ext = (mp.inf, None)
        undecided = []
        for k in range(KMAX + 1, KEXT + 1):
            r = analyse(k)
            if not r["ok"]:
                undecided.append(k)
                continue
            if r["nplus"] != prev:
                changes.append((k, r["nplus"]))
                prev = r["nplus"]
            if r["dist"] < dmin_ext[0]:
                dmin_ext = (r["dist"], k)
        print(f"  undecided k: {undecided}", file=out)
        print(f"  #Re>0 changes at (k, new count): {changes}", file=out)
        print(f"  min dist(Theta_k, 2piZ) over k = {KMAX+1}..{KEXT}: >= {mp.nstr(dmin_ext[0], 6)} at k = {dmin_ext[1]}", file=out)


if __name__ == "__main__":
    main()
