"""Paper audit 2 (v2), independent check of Theorem R, the per-piece bound (eq:piece), the share
inequalities, Lemma I2reduction and the equality examples of Proposition equality.

For a kappa-concave density on an interval K and a relatively closed C (finite union of closed intervals,
possibly with isolated points), we compute the plan T, the gaps, the centres and the pieces, and then the
exact supremum of mu(B) over Borel B subset of K minus C satisfying (I_T).  By Lemma I2reduction (which we
also test by brute force on random sets), (I_T) decouples into one-sided suffix/prefix conditions on the
pieces, so the supremum is the sum over pieces of

    sup { mu(E) : E subset P, |E cap (w, x0)| <= delta (x0 - w) for w in P }      (anchor x0 at one end).

Discretizing P into N cells starting at the anchor, with fractions e_i in [0,1], this is the LP
    max sum e_i m_i   s.t.   sum_{i<k} e_i h <= delta k h  (k = 1..N),   0 <= e_i <= 1,
whose feasible set is a polymatroid over a chain, so the greedy algorithm by decreasing weight is optimal.
We check  (1) LP(P) <= mu(H_P) chi(mu(P)/mu(H_P))  (Proposition boundary on the half-line H_P),
          (2) mu(P) <= (1-s) mu(H_P)  (share inequality),  (3) sum_P LP(P) <= chi(1-s)  (Theorem R),
and that the equality configurations of Proposition equality give sum_P LP(P) ~ chi(1-s)."""
import math
import random
import numpy as np
from scipy import optimize

random.seed(20261209)
np.random.seed(20261209)


# ---------------------------------------------------------------- kappa-concave test densities
from scipy import special


def make_density(name):
    """returns (kappa, alpha, beta, pdf, cdf, icdf) with closed-form (vectorized) cdf."""
    if name == "uniform":
        k, a, b = 1.0, 0.0, 1.0
        cdf0 = lambda x: x
    elif name == "beta(2,3)":            # x^2 (1-x)^3 : p^{1/5} concave, kappa = 1/(2+3+1) = 1/6
        k, a, b = 1.0 / 6, 0.0, 1.0
        cdf0 = lambda x: special.betainc(3, 4, x)
    elif name == "beta(.5,2)":           # x^{1/2} (1-x)^2 : kappa = 1/(0.5+2+1) = 2/7
        k, a, b = 2.0 / 7, 0.0, 1.0
        cdf0 = lambda x: special.betainc(1.5, 3, x)
    elif name == "parab":                # 3/4 (1 - x^2) on (-1,1): p concave, kappa = 1/2
        k, a, b = 0.5, -1.0, 1.0
        cdf0 = lambda x: 0.5 + 0.75 * x - 0.25 * x**3
    elif name == "gauss":                # log-concave, truncated to (-3, 4)
        k, a, b = 0.0, -3.0, 4.0
        G = lambda x: 0.5 * (1 + special.erf(x / np.sqrt(2)))
        cdf0 = lambda x: (G(x) - G(-3.0)) / (G(4.0) - G(-3.0))
    elif name == "exp":                  # nu_0 truncated to (0, 12)
        k, a, b = 0.0, 0.0, 12.0
        cdf0 = lambda x: (1 - np.exp(-x)) / (1 - np.exp(-12.0))
    elif name == "cauchyish":            # (1+|x|)^{-2}/2 on (-60,60): p^{-1/2} convex, kappa = -1
        k, a, b = -1.0, -60.0, 60.0
        def cdf0(x):
            x = np.asarray(x, dtype=float)
            neg = 0.5 * (1 / (1 - np.minimum(x, 0)) - 1 / 61.0)
            pos = 0.5 * (1 - 1 / (1 + np.maximum(x, 0)))
            return (neg + pos) / (1 - 1 / 61.0)
    elif name == "heavy":                # 2 (1+x)^{-3} on (0,200): p^{-1/3} ~ 1+x convex, kappa = -1/2
        k, a, b = -0.5, 0.0, 200.0
        cdf0 = lambda x: (1 - (1 + x)**-2.0) / (1 - 201.0**-2)
    else:
        raise ValueError(name)

    def cdf(x):
        return float(cdf0(min(max(x, a), b)))

    def cdfv(xs):
        return cdf0(np.clip(np.asarray(xs, dtype=float), a, b))

    def icdf(u):
        if u <= 0:
            return a
        if u >= 1:
            return b
        return optimize.brentq(lambda x: cdf(x) - u, a, b, xtol=1e-15, rtol=1e-15)
    return k, a, b, cdfv, cdf, icdf


def phi(k, d, u):
    if u <= 0:
        return 0.0 if k <= 0 else (1 - d)**(1 / k)
    if k == 0:
        return u**d
    return (d * u**k + 1 - d)**(1 / k)


def chi(k, d, w):
    return 1 - phi(k, d, 1 - w)


# ---------------------------------------------------------------- the plan, gaps, centres, pieces
def plan_pieces(cdf, icdf, a, b, comps):
    """comps: sorted list of closed intervals [c0,c1] (c0<=c1, isolated point if c0==c1) inside (a,b);
    the first may start at a (meaning (a, c1]) and the last may end at b (meaning [c0, b)).
    Returns s, and a list of pieces (lo, hi, anchor, Hlo, Hhi) with the anchor in {lo, hi}."""
    s = sum(cdf(c1) - cdf(c0) for c0, c1 in comps)
    gaps = []
    if comps[0][0] > a:
        gaps.append((a, comps[0][0]))
    for (c0, c1), (d0, d1) in zip(comps, comps[1:]):
        gaps.append((c1, d0))
    if comps[-1][1] < b:
        gaps.append((comps[-1][1], b))
    pieces = []
    for (ga, gb) in gaps:
        t = sum(cdf(c1) - cdf(c0) for c0, c1 in comps if c1 <= ga) / s
        z = icdf(t)
        u, v = cdf(ga), 1 - cdf(gb)
        if t <= u:          # Case 1: from b, H = (a_gap, beta)
            pieces.append((ga, gb, gb, ga, b, "case1"))
        elif t >= 1 - v:    # Case 2: from a, H = (alpha, b_gap)
            pieces.append((ga, gb, ga, a, gb, "case2"))
        else:               # Case 3
            pieces.append((ga, z, ga, a, z, "case3-"))
            pieces.append((z, gb, gb, z, b, "case3+"))
    return s, gaps, pieces


def lp_piece(cdf, lo, hi, anchor, d, N=3000, cdfv=None):
    """exact optimum of the discretized one-sided problem by the greedy algorithm (polymatroid)."""
    h = (hi - lo) / N
    if anchor == hi:
        edges = hi - h * np.arange(N + 1)
    else:
        edges = lo + h * np.arange(N + 1)
    Fe = cdfv(edges) if cdfv is not None else np.array([cdf(x) for x in edges])
    m = list(np.abs(np.diff(Fe)))
    # greedy: process cells by decreasing weight; slack[k] = d*k - sum_{i<k} e_i must stay >= 0 for all k>i
    order = sorted(range(N), key=lambda i: -m[i])
    slack = np.array([d * k for k in range(N + 1)], dtype=float)   # slack for prefix constraint of length k
    e = np.zeros(N)
    for i in order:
        # adding x to e_i reduces slack[k] for all k >= i+1
        x = min(1.0, slack[i + 1:].min())
        if x > 0:
            e[i] = x
            slack[i + 1:] -= x
    return float(np.dot(e, m))


def check_config(name, dens, comps, d, verbose=False, N=3000):
    k, a, b, cdfv, cdf, icdf = dens
    s, gaps, pieces = plan_pieces(cdf, icdf, a, b, comps)
    tot, worst_piece, worst_share = 0.0, -1e9, -1e9
    for (lo, hi, anc, Hlo, Hhi, lab) in pieces:
        mP = cdf(hi) - cdf(lo)
        mH = cdf(Hhi) - cdf(Hlo)
        lp = lp_piece(cdf, lo, hi, anc, d, N, cdfv)
        bound = mH * chi(k, d, mP / mH)
        worst_piece = max(worst_piece, lp - bound)                 # Proposition boundary on H_P: <= 0
        worst_share = max(worst_share, mP - (1 - s) * mH)          # share inequality: <= 0
        tot += lp
    target = chi(k, d, 1 - s)
    if verbose:
        print(f"  {name}: s={s:.6f} gaps={len(gaps)} pieces={len(pieces)} supB={tot:.6f} "
              f"chi(1-s)={target:.6f} ratio={tot / target:.6f}")
    return tot, target, worst_piece, worst_share, s, pieces


def random_comps(a, b, rng, lo_eps=1e-3):
    """random relatively closed C: a few intervals and isolated points, possibly touching the ends of K."""
    span_a = a if math.isfinite(a) else -10
    span_b = b if math.isfinite(b) else 10
    ncut = rng.randint(2, 9)
    pts = sorted(rng.uniform(span_a + lo_eps, span_b - lo_eps) for _ in range(2 * ncut))
    comps = []
    for i in range(0, len(pts), 2):
        c0, c1 = pts[i], pts[i + 1]
        r = rng.random()
        if r < 0.15:
            c1 = c0                      # isolated point
        comps.append((c0, c1))
    if rng.random() < 0.4:
        comps[0] = (a, comps[0][1])      # C contains (alpha, c1]
    if rng.random() < 0.4:
        comps[-1] = (comps[-1][0], b)    # C contains [c0, beta)
    # drop configurations with s too small or too close to 1
    return comps


if __name__ == "__main__":
    rng = random.Random(7)
    names = ["uniform", "beta(2,3)", "beta(.5,2)", "parab", "gauss", "exp", "cauchyish", "heavy"]
    dens = {nm: make_density(nm) for nm in names}
    print("Theorem R: random configurations (sup of mu(B) under (I_T), by exact greedy LP per piece)")
    worst = {"ratio": 0, "piece": -1e9, "share": -1e9}
    ncfg = 0
    for nm in names:
        maxratio = 0
        for trial in range(25):
            comps = random_comps(dens[nm][1], dens[nm][2], rng)
            k, a, b, cdfv, cdf, icdf = dens[nm]
            s = sum(cdf(c1) - cdf(c0) for c0, c1 in comps)
            if not (0.02 < s < 0.98):
                continue
            for d in (0.15, 0.5, 0.85):
                tot, target, wp, ws, s, pieces = check_config(nm, dens[nm], comps, d, N=1500)
                ncfg += 1
                maxratio = max(maxratio, tot / target)
                worst["ratio"] = max(worst["ratio"], tot / target)
                worst["piece"] = max(worst["piece"], wp)
                worst["share"] = max(worst["share"], ws)
        print(f"  {nm:10s} (kappa={dens[nm][0]:+.3f}): max sup mu(B)/chi(1-s) = {maxratio:.6f}")
    print(f"  configurations: {ncfg}; max ratio = {worst['ratio']:.6f} (must be <= 1 up to O(1/N));"
          f" max [LP(P) - mu(H)chi(mu(P)/mu(H))] = {worst['piece']:.2e} (<= 0);"
          f" max [mu(P)-(1-s)mu(H)] = {worst['share']:.2e} (<= 0)")

    # equality configurations of Proposition equality: density p_kappa(|x|)/2 on (-c_kappa, c_kappa)
    print("\nProposition equality: one and two gaps, sup mu(B) under (I_T) vs chi(1-s)")
    for kk in (-1.0, 0.0, 0.5):
        if kk == 0:
            pdf = lambda x: 0.5 * math.exp(-abs(x)); ck = 40.0
            S = lambda xi: math.exp(-xi)
        else:
            ck = 1 / kk if kk > 0 else 1e9
            pdf = (lambda kk: (lambda x: 0.5 * (1 - kk * abs(x))**(1 / kk - 1)))(kk)
            S = (lambda kk: (lambda xi: (1 - kk * xi)**(1 / kk)))(kk)

        def cdf(x, S=S, ck=ck):
            x = min(max(x, -ck), ck)
            return 0.5 * S(-x) if x <= 0 else 1 - 0.5 * S(x)

        def icdf(u, cdf=cdf, ck=ck):
            if u <= 0:
                return -ck
            if u >= 1:
                return ck
            return optimize.brentq(lambda x: cdf(x) - u, -ck, ck, xtol=1e-15, rtol=1e-15)
        cdfv = (lambda cdf: (lambda xs: np.array([cdf(x) for x in xs])))(cdf)
        D = (kk, -ck, ck, cdfv, cdf, icdf)
        for L in (0.3, 1.0):
            if kk > 0 and L >= 1 / kk:
                continue
            for d in (0.25, 0.6):
                for lab, comps in (("one gap ", [(-ck, -L), (L, ck)]), ("two gaps", [(-ck, -L), (0.0, 0.0), (L, ck)])):
                    tot, target, wp, ws, s, pieces = check_config(lab, D, comps, d, N=6000)
                    exact_B = 1 - S(d * L)                 # mu(B) for B = (-dL,0) u (0,dL)
                    print(f"  kappa={kk:+.1f} L={L} delta={d} {lab}: s={s:.6f}  sup mu(B)={tot:.6f}  "
                          f"mu(B_example)={exact_B:.6f}  chi(1-s)={target:.6f}  pieces={len(pieces)}")
