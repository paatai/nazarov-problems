"""Curated by Paata Ivanisvili

Test of Theorem 2, item 6 (n = 1) without a grid in the set or in the condition.  K = (0,1), B = finite union of intervals [b_i,e_i),
A = K minus B.  All minimizations are over ONE real parameter, the slope s of a log-affine density e^{sx}.

Put Phi(P,a,b) = P + a - P^delta (P+a+b)^{1-delta}.  Then
   d/dP Phi = 1 - delta R^{delta-1} - (1-delta) R^delta <= 0,  R = P/(P+a+b);   d/da Phi = 1 - (1-delta) R^delta > 0;   d/db Phi < 0.
Condition (6.1) for a log-affine nu on [y,z] is Phi >= 0 with P = nu([x,z]), a = nu(A cap [y,x)), b = nu(B cap [y,x)).
 - P grows with z:            it is enough to take z = 1.
 - y in A: move y to the right to the next interval of B (a decreases);  y in B: move y to the left end b_i (b increases).
   So it is enough to take y = b_i < x.  (Log-affine nu are enough by localization, for fixed nu([x,z]).)
 - If [x,x') is contained in A, the condition at x implies the condition at x' (P decreases, and what is removed from P is added to a).
   So in every gap of B the set D_* is one interval [p,q]; p and q are found by bisection.
The inequality mu(A) >= mu(D_*)^delta for a log-affine mu on [a0,b0] is Phi >= 0 with P = mu(D_*), a = mu(A minus D_*), b = mu(B).
By the same signs it is enough to take a0 = left end, b0 = right end of an interval of B or of D_*: finitely many cases.

The program prints Phi/(a+b) relative to P ("margin"); it must be >= 0 up to rounding, and 0 is attained (equality in (6.1) at p, q).
"""
import sys
import numpy as np

T = np.linspace(-13.0, 13.0, 209)                                    # s = sinh(t): |s| up to 2.2e5


def logmass(p, q, s):
    """log of int_p^q e^{sx} dx, q > p, vector s"""
    d = q - p
    small = np.abs(s) * d < 1e-8
    s1 = np.where(small, 1.0, s)
    big = np.where(s > 0, s * q, s * p) + np.log(-np.expm1(-np.abs(s1) * d) / np.abs(s1))
    return np.where(small, s * (p + q) / 2 + np.log(d), big)


def total(segs, s):
    """log of the mass of a union of disjoint segments"""
    out = np.full(s.shape, -np.inf)
    for p, q in segs:
        if q > p:
            out = np.logaddexp(out, logmass(p, q, s))
    return out


def margin(P, a, b, s, delta):
    """same sign as Phi: Phi/(P r), r = (a+b)/P, for small r; log(P+a) - delta log P - (1-delta) log(P+a+b) for large r"""
    lp, la, lb = total(P, s), total(a, s), total(b, s)
    lr = np.logaddexp(la, lb) - lp
    ra, r = np.exp(np.minimum(la - lp, 50)), np.exp(np.minimum(lr, 50))
    with np.errstate(divide="ignore", invalid="ignore"):
        fine = (ra - np.expm1((1 - delta) * np.log1p(r))) / r
    coarse = np.logaddexp(0, la - lp) - (1 - delta) * np.logaddexp(0, lr)
    tiny = np.exp(la - np.logaddexp(la, lb)) - (1 - delta)          # limit r -> 0
    return np.where(lr < -34, tiny, np.where(lr < 2, fine, coarse))


def smin(P, a, b, delta):
    """minimum over s: grid in t, then repeated zoom at the three lowest local minima"""
    f = lambda t: margin(P, a, b, np.sinh(t), delta)
    v = f(T)
    loc = [i for i in range(len(T)) if (i == 0 or v[i] <= v[i - 1]) and (i == len(T) - 1 or v[i] <= v[i + 1])]
    best, arg = float(v.min()), float(np.sinh(T[int(v.argmin())]))
    for i in sorted(loc, key=lambda i: v[i])[:3]:
        lo, hi = T[max(i - 1, 0)], T[min(i + 1, len(T) - 1)]
        for _ in range(9):
            t = np.linspace(lo, hi, 13); w = f(t); k = int(w.argmin())
            if w[k] < best:
                best, arg = float(w[k]), float(np.sinh(t[k]))
            lo, hi = t[max(k - 1, 0)], t[min(k + 1, 12)]
    return best, arg


def cond_left(x, B, delta):
    """min over i, s of the margin of (6.1) at x, orientation y = b_i < x < z = 1"""
    out = 9.0
    for b, e in B:
        if b >= x:
            continue
        inside = [(p, min(q, x)) for p, q in B if b <= p < x]
        free, y = [], b
        for p, q in inside:
            free.append((y, p)); y = q
        free.append((y, x))
        out = min(out, smin([(x, 1.0)], free, inside, delta)[0])
    return out


def mirror(B):
    return sorted((1 - e, 1 - b) for b, e in B)


def dstar(B, delta, tol=0.0):
    """components [p,q] of D_* in the gaps of B"""
    B = sorted(B); M = mirror(B)
    ends = [0.0] + [v for iv in B for v in iv] + [1.0]
    out = []
    for g in range(0, len(ends), 2):
        lo, hi = ends[g], ends[g + 1]
        if hi <= lo:
            continue

        def threshold(cond, lo, hi):
            """smallest x in (lo,hi) with cond >= 0 (cond is monotone), or None"""
            if cond(hi - 1e-13 * (hi - lo)) < tol:
                return None
            a, b = lo, hi
            for _ in range(60):
                m = (a + b) / 2
                if m <= a or m >= b:
                    break
                a, b = (a, m) if cond(m) >= tol else (m, b)
            return b
        p = lo if g == 0 else threshold(lambda x: cond_left(x, B, delta), lo, hi)
        q = 0.0 if g == len(ends) - 2 else threshold(lambda x: cond_left(x, M, delta), 1 - hi, 1 - lo)
        if p is not None and q is not None and p < 1 - q:
            out.append((p, 1 - q))
    return out


def worst(B, D, delta):
    """min over supports [a0,b0] and slopes of the margin of mu(A) >= mu(D)^delta"""
    B = sorted(B)
    best = (9.0, None)
    cut = lambda segs, a, b: [(max(p, a), min(q, b)) for p, q in segs if min(q, b) > max(p, a)]
    used = sorted(B + D)
    for a in sorted(set(p for p, q in used)):
        for b in sorted(set(q for p, q in used)):
            if b <= a:
                continue
            P, Bb = cut(D, a, b), cut(B, a, b)
            if not P or not Bb:
                continue
            free, y = [], a
            for p, q in sorted(P + Bb):
                free.append((y, p)); y = max(y, q)
            free.append((y, b))
            v, s = smin(P, free, Bb, delta)
            if v < best[0]:
                best = (v, (a, b, s))
    return best


def random_B(rng, kmax):
    k = int(rng.integers(1, kmax + 1))
    c = np.sort(rng.uniform(0, 1, 2 * k)); w = rng.uniform(0.02, 1, k) ** rng.choice((1, 3))
    return [(float(c[2 * i]), float(c[2 * i] + w[i] * (c[2 * i + 1] - c[2 * i]))) for i in range(k)]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print("instances on which the earlier grid test gave quotients below 1:")
    old = [(0.4993, [(0.0787, 0.11), (0.3265, 0.5298)]), (0.5800, [(0.2177, 0.2772), (0.4811, 0.5023)]),
           (0.7198, [(0.122, 0.2455), (0.2909, 0.3084), (0.345, 0.3459)]),
           (0.5265950523681465, [(0.1655879283572318, 0.3671092907736496), (0.9322375527597296, 0.9577420374334298)])]
    for delta, B in old:
        D = dstar(B, delta); v, arg = worst(B, D, delta)
        print(f"   delta={delta:.4f} B={[(round(a, 4), round(b, 4)) for a, b in B]}: A^sharp={[(round(a, 6), round(b, 6)) for a, b in D]}, min margin {v:.2e} at (a0,b0,s)={tuple(round(q, 4) for q in arg)}", flush=True)
    rng = np.random.default_rng(777)
    lowest, count, eq = 9.0, 0, 0
    for it in range(n):
        delta = float(rng.uniform(0.05, 0.95)); B = random_B(rng, 5)
        D = dstar(B, delta)
        if not D:
            continue
        v, arg = worst(B, D, delta); count += 1; eq += abs(v) < 1e-9
        if v < lowest:
            lowest = v; print(f"   random set {it}: delta={delta:.4f}, {len(B)} intervals, min margin {v:.3e}", flush=True)
    print(f"{count} random sets with 1-5 intervals: smallest margin {lowest:.3e}; |min margin| < 1e-9 (equality attained) for {eq} of them")
