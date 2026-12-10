"""One-dimensional end-to-end check of the level-set chain behind R2/R3 (evidence only).

n = 1, K = [-1,1].  f >= 0 is a step function: value v_k on [k, k+1), k = 0..N-1, zero elsewhere.
For a level lam > 0 put G(t) = int_0^t (f - lam).  A closed interval [al, be] has average > lam iff
G(be) > G(al), so x lies in U = {M_1 f > lam} iff sup_{be >= x} G(be) > inf_{al <= x} G(al).
G is piecewise linear, so U is computed EXACTLY (up to rounding) as a finite union of intervals.
On a component (a, b) of U the coverage function is rho(y) = (1/2) log((b-a)^2/((y-a)(b-y)))
(R4 with n = 1, rescaled; S(c) is the largest centred interval inside [a, b]), and
||rho_U||_2^2 = (2 - pi^2/12)|U|.  For many levels we check
    (i)   kappa_1 int (f-lam)_+     <= int_U (f-lam)_+ rho_U       [rho_U >= kappa_1 = log 2 on U]
    (ii)  int_U (f-lam)_+ rho_U     <= int_U (lam-f)_+ rho_U       [averages over S(c) are <= lam]
    (iii) int_U (lam-f)_+ rho_U     <= ||rho_U||_2 ||(lam-f)_+ 1_U||_2,
and the integrated conclusion X(X-1) >= kappa_1^2/((p-1)^2 (2 - pi^2/12)), X = ||M_1 f||_p^p/||f||_p^p
(here A_{K,2} may be replaced by sqrt(2 - pi^2/12), the exact 1D value of ||rho_U||_2/|U|^(1/2)),
with ||M_1 f||_p^p = p int lam^(p-1) |U_lam| dlam by quadrature (tail |U_lam| ~ 2||f||_1/lam done exactly).
"""
import numpy as np

rng = np.random.default_rng(20261210)
KAPPA1 = np.log(2.0)
C1D = 2.0 - np.pi ** 2 / 12.0


def level_set(v, lam):
    """Exact components of {M_1 f > lam} for the step function with values v on [k, k+1)."""
    N = len(v)
    nodes = np.arange(N + 1, dtype=float)
    Gn = np.concatenate([[0.0], np.cumsum(v - lam)])
    past_min = np.minimum.accumulate(Gn)
    fut_max = np.maximum.accumulate(Gn[::-1])[::-1]
    comp = []  # complement pieces [lo, hi]
    gmax = fut_max[0]
    comp.append((-np.inf, -max(gmax, 0.0) / lam))  # t <= 0: G(t) = -lam t
    gmin = past_min[-1]
    comp.append((N + (Gn[-1] - min(gmin, Gn[-1])) / lam, np.inf))  # t >= N: G = Gn[-1] - lam (t-N)
    for k in range(N):
        s = v[k] - lam
        mp_ = past_min[k]        # min of G over (-inf, k]  (G decreasing on t <= 0)
        mf_ = fut_max[k + 1]     # max of G over [k+1, +inf) (G decreasing on t >= N)
        g0 = Gn[k]
        if s > 0:
            continue  # G strictly increasing inside the cell: interior points are in U
        if s == 0:
            if mf_ <= g0 <= mp_:
                comp.append((nodes[k], nodes[k + 1]))
            continue
        # s < 0: G(t) = g0 + s (t - k); need mf_ <= G(t) <= mp_
        t_hi = k + (mf_ - g0) / s   # G(t) >= mf_  <=>  t <= t_hi
        t_lo = k + (mp_ - g0) / s   # G(t) <= mp_  <=>  t >= t_lo
        lo, hi = max(k, t_lo), min(k + 1, t_hi)
        if lo <= hi:
            comp.append((lo, hi))
    comp.sort()
    merged = []
    for lo, hi in comp:
        if merged and lo <= merged[-1][1] + 1e-12:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return [(merged[i][1], merged[i + 1][0]) for i in range(len(merged) - 1)
            if merged[i + 1][0] - merged[i][1] > 1e-12]


def Flog(t):
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    m = t > 0
    out[m] = t[m] * np.log(t[m]) - t[m]
    return out


def rho_integral(a, b, lo, hi):
    """int_lo^hi (1/2) log((b-a)^2/((y-a)(b-y))) dy for a <= lo <= hi <= b."""
    L = b - a
    return 0.5 * (2 * np.log(L) * (hi - lo) - (Flog(hi - a) - Flog(lo - a)) + (Flog(b - hi) - Flog(b - lo)))


def pieces(v, comps):
    """Split each component into pieces on which f is constant: yields (a, b, lo, hi, value)."""
    N = len(v)
    for a, b in comps:
        brk = [a] + [float(k) for k in range(int(np.ceil(a)), int(np.floor(b)) + 1) if a < k < b] + [b]
        for lo, hi in zip(brk[:-1], brk[1:]):
            mid = 0.5 * (lo + hi)
            k = int(np.floor(mid))
            val = v[k] if 0 <= k < N else 0.0
            yield a, b, lo, hi, val


def per_level(v, lam):
    comps = level_set(v, lam)
    U = sum(b - a for a, b in comps)
    lhs = KAPPA1 * np.sum(np.maximum(v - lam, 0.0))
    mid = right = neg2 = 0.0
    for a, b, lo, hi, val in pieces(v, comps):
        r = float(rho_integral(a, b, lo, hi))
        mid += max(val - lam, 0.0) * r
        right += max(lam - val, 0.0) * r
        neg2 += max(lam - val, 0.0) ** 2 * (hi - lo)
    cs = np.sqrt(C1D * U) * np.sqrt(neg2)
    return U, mid - lhs, right - mid, cs - right


def ratio_p(v, p, nlev=4000):
    """||M_1 f||_p^p / ||f||_p^p via p int lam^(p-1)|U_lam| dlam (geometric grid; exact-tail correction)."""
    vmax = v.max()
    l1 = v.sum()
    lam0 = 1e-3 * vmax
    lams = np.geomspace(lam0, vmax, nlev)
    Us = np.array([sum(b - a for a, b in level_set(v, l)) for l in lams])
    integrand = p * lams ** (p - 1) * Us
    body = np.trapezoid(integrand, lams)
    # below lam0: 0 <= |U_lam| <= N + 2||f||_1/lam (from the two unbounded complement pieces)
    tail_upper = len(v) * lam0 ** p + p * 2 * l1 * lam0 ** (p - 1) / (p - 1)
    return body / np.sum(v ** p), (body + tail_upper) / np.sum(v ** p)


if __name__ == "__main__":
    worst = np.array([np.inf, np.inf, np.inf])
    for trial in range(8):
        N = int(rng.integers(5, 40))
        v = rng.exponential(1.0, size=N) * (rng.random(N) < 0.8)
        if v.max() == 0:
            continue
        levels = np.linspace(0.01, 0.999, 120) * v.max()
        w = np.array([np.inf, np.inf, np.inf])
        for lam in levels:
            U, s1, s2, s3 = per_level(v, lam)
            w = np.minimum(w, [s1, s2, s3])
        worst = np.minimum(worst, w)
        line = "trial %d (N=%2d): min slack (i) %.3e (ii) %.3e (iii) %.3e" % (trial, N, *w)
        for p in [1.5, 2.0, 4.0]:
            X_lo, X_hi = ratio_p(v, p, nlev=800)
            t = KAPPA1 ** 2 / ((p - 1) ** 2 * C1D)
            line += " | p=%.1f X in [%.3f, %.3f], 1+t/(1+t)=%.3f, p/(p-1)=%.3f" % (p, X_lo, X_hi, 1 + t / (1 + t), p / (p - 1))
        print(line)
    print("overall min slack:", worst)
