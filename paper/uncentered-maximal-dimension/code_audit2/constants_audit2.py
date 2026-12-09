"""Paper audit 2 (N029, v1): independent numerical checks of the constants in main.tex.

Written from the statements in the paper only (no code from code/ is imported).  Output: constants_audit2.txt.
Sections:
  A. indicator bound 1 + C^{-p}/(p-1)            (Remark rem:indicator)
  B. rho(1_[0,1]) = (p+3)/(p+1), rho for Gaussian and e^{-|y|}  (Theorem C(c), Section 6)
  C. kappa_n(lambda): table values, bounds, second-order expansion, maximizer  (Theorem E(b), Section 8)
  D. thresholds remark expansion                  (Remark rem:thresholds)
  E. slab fraction >= 0.8165 for n <= 200, Chebyshev 1/2  (Theorem D(b))
  F. ball indicator radii R_t and R_p(1_B)        (Theorem D(c), Table tab:ball)
  G. slab ratio R_p/sqrt(n+2), C(p), R_2 at n=2   (Remark rem:slab, Section 7)
  H. cross-polytope threshold 1.3107              (Section 6)
  I. 1D near-extremizers E_{m,K} of the companion paper, exact level sets  (Theorem A relies on c(1,p) = p/(p-1))
"""
import math
import numpy as np
from scipy import integrate, optimize, special, stats

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


# ---------------------------------------------------------------- A
say("A. indicator bound")
for p in [1.2, 1.5, 2, 4]:
    for C in [1.0, 1.3, 2.0, 10.0]:
        num = integrate.quad(lambda t: p * t ** (p - 1) * max(1.0, 1.0 / (C * t)), 0, 1, points=[1 / C], limit=200)[0]
        say(f"  p={p} C={C}: integral={num:.12f}  1+C^-p/(p-1)={1 + C ** (-p) / (p - 1):.12f}")

# ---------------------------------------------------------------- B
say("B. rho(g) = sup_s ||m_s g||_p^p / ||g||_p^p")


def ms_norm_indicator(s, p, h=1e-3):
    # brute force: m_s g(y) = sup over intervals [a, a+s] containing y of |[a,a+s] cap [0,1]|/s, on a grid
    ys = np.arange(-s - 1e-9, 1 + s + 1e-9, h)
    a = np.linspace(-s, 1.0, 3001)  # left endpoints that can meet [0,1]
    ov = np.clip(np.minimum(a + s, 1) - np.maximum(a, 0), 0, None) / s
    # for each y, admissible a in [y-s, y]; use running max over a sliding window
    best = np.zeros_like(ys)
    for i, y in enumerate(ys):
        m = (a >= y - s) & (a <= y)
        best[i] = ov[m].max() if m.any() else 0.0
    return np.trapezoid(best ** p, ys)


for p in [1.5, 2.0, 4.0]:
    f = lambda s: -(1 + 2 * s / (p + 1) if s <= 1 else s ** (-p) * (2 * s - 1 + 2 / (p + 1)))
    r = optimize.minimize_scalar(f, bounds=(0.01, 20), method="bounded", options={"xatol": 1e-10})
    bf = max(ms_norm_indicator(s, p) for s in [0.5, 0.9, 1.0, 1.1, 2.0])
    say(f"  p={p}: max_s formula={-r.fun:.8f} at s={r.x:.6f}; (p+3)/(p+1)={(p + 3) / (p + 1):.8f}; brute force (s in .5,.9,1,1.1,2)={bf:.5f}")


def window_max(avg, k):
    # res[j] = max_{j-k <= i <= j} avg[i]: the window [x_i, x_i + s] contains x_j iff j-k <= i <= j
    from collections import deque
    n = len(avg) + k
    res = np.empty(n)
    dq = deque()
    for j in range(n):
        if j < len(avg):
            while dq and avg[dq[-1]] <= avg[j]:
                dq.pop()
            dq.append(j)
        while dq and dq[0] < j - k:
            dq.popleft()
        res[j] = avg[dq[0]] if dq else 0.0
    return res


def rho_general(g, p, L=12.0, h=2e-3):
    x = np.arange(-L, L, h)
    gx = g(x)
    G = np.concatenate([[0], np.cumsum(gx) * h])
    best = 0
    for s in np.linspace(0.2, 6, 59):
        k = int(round(s / h))
        avg = (G[k:] - G[:-k]) / (k * h)
        best = max(best, np.trapezoid(window_max(avg, k) ** p, dx=h) / np.trapezoid(gx ** p, dx=h))
    return best


say("  rho(Gaussian), p=2: %.4f" % rho_general(lambda x: np.exp(-x * x / 2), 2.0, L=10, h=4e-3))
say("  rho(exp(-|y|)), p=2: %.4f" % rho_general(lambda x: np.exp(-np.abs(x)), 2.0, L=14, h=4e-3))

# ---------------------------------------------------------------- C
say("C. kappa_n(lambda) = max_{lambda<=v<=1+lambda} v^{n-2}(n-(n-2)(v-lambda)^2)/2")


def kappa(n, lam):
    h = lambda v: 0.5 * v ** (n - 2) * (n - (n - 2) * (v - lam) ** 2)
    v = np.linspace(lam, 1 + lam, 20001)
    i = int(np.argmax(h(v)))
    lo, hi = v[max(i - 1, 0)], v[min(i + 1, len(v) - 1)]
    r = optimize.minimize_scalar(lambda t: -h(t), bounds=(lo, hi), method="bounded", options={"xatol": 1e-13})
    return max(-r.fun, h(v).max(), h(1 + lam)), r.x


for n in [3, 5, 10]:
    vals = [kappa(n, l)[0] for l in [0.01, 0.1, 0.3]]
    say(f"  n={n}: kappa(0.01,0.1,0.3) = " + ", ".join(f"{x:.4f}" for x in vals) + f";  (1.1)^n={1.1 ** n:.3f}")
worst_lo = worst_hi = worst_quad = -1e9
for n in range(3, 201):
    for lam in np.linspace(0, 1 / 6, 61):
        k = kappa(n, lam)[0]
        worst_lo = max(worst_lo, (1 + (n - 2) * lam) - k)
        worst_hi = max(worst_hi, k - math.exp((n - 2) * (lam + lam * lam)))
    for lam in np.linspace(0, 1 / (2 * n), 21):
        k = kappa(n, lam)[0]
        worst_quad = max(worst_quad, (k - 1 - (n - 2) * lam) - 2 * n * n * lam * lam, -(k - 1 - (n - 2) * lam))
say(f"  n=3..200, lambda in [0,1/6]: max(1+(n-2)lam - kappa) = {worst_lo:.3e} (<=0 ok); max(kappa - e^((n-2)(lam+lam^2))) = {worst_hi:.3e} (<=0 ok)")
say(f"  n=3..200, lambda in [0,1/(2n)]: max violation of 0 <= kappa-1-(n-2)lam <= 2n^2lam^2 : {worst_quad:.3e} (<=0 ok)")
for n in [3, 5, 10, 30]:
    lam = 1e-3
    k, vmax = kappa(n, lam)
    c2 = (k - 1 - (n - 2) * lam) / lam ** 2
    say(f"  n={n}: (kappa-1-(n-2)lam)/lam^2 at lam=1e-3: {c2:.4f}; predicted (n-2)(n^2-3n+1)/(2n) = {(n - 2) * (n * n - 3 * n + 1) / (2 * n):.4f}; "
        f"maximizer (v-1)/lam = {(vmax - 1) / lam:.4f} vs (n-1)/n = {(n - 1) / n:.4f}")
say("  n/2 (2/3)^(n-2) for n=3..8: " + ", ".join(f"{n / 2 * (2 / 3) ** (n - 2):.3f}" for n in range(3, 9)))

# ---------------------------------------------------------------- D
say("D. thresholds: 2(1-1/p)^(1/(np)) - 1 vs 1 - (2/(np)) log(p/(p-1))")
for p in [1.5, 2, 4]:
    for n in [10, 100, 1000]:
        a = 2 * (1 - 1 / p) ** (1 / (n * p)) - 1
        b = 1 - 2 / (n * p) * math.log(p / (p - 1))
        say(f"  p={p} n={n}: exact={a:.8f} first-order={b:.8f} diff*n^2={(a - b) * n * n:.4f}")
for p in [1.5, 2, 4]:
    for n in [2, 10]:
        B = 5.0 ** n
        lam = optimize.brentq(lambda l: ((1 + l) / 2) ** (n * p) * (1 + 1 / ((p - 1) * B)) - 1, 0, 1)
        say(f"  IJN threshold, p={p} n={n} B=5^n: lambda*={lam:.10f}; 1 - 2/(np(p-1)B) = {1 - 2 / (n * p * (p - 1) * B):.10f}")

# ---------------------------------------------------------------- E
say("E. slab fraction P(|Z| < sqrt(2/(n+2))), Z = first coordinate of a uniform point of the unit n-ball")
fr = []
for n in range(1, 201):
    a2 = 2.0 / (n + 2)
    fr.append(special.betainc(0.5, (n + 1) / 2, min(a2, 1.0)))  # Z^2 ~ Beta(1/2, (n+1)/2)
fr = np.array(fr)
say(f"  min over n<=200: {fr.min():.6f} at n={int(np.argmin(fr)) + 1}; n=1: {fr[0]:.6f}; n=200: {fr[-1]:.6f}; limit 2Phi(sqrt2)-1={2 * stats.norm.cdf(math.sqrt(2)) - 1:.6f}")
say(f"  E Z^2 * (n+2) check n=7: {(n:=7) and special.beta(1.5, (n + 1) / 2) / special.beta(0.5, (n + 1) / 2) * (n + 2):.12f}")

# ---------------------------------------------------------------- F
say("F. ball indicator: R_t = sup{a+r : |B(a e1, r) cap B| > t |B(a e1, r)|}")


def tgrid(t0, m1=150, m2=220):
    # log-spaced in t on [t0, 1/2] and in -log(1-t) on [1/2, 1 - e^-34]: R_t stays large until t is very close to 1
    lo = np.exp(np.linspace(math.log(t0), math.log(0.5), m1))
    hi = 1 - np.exp(-np.linspace(math.log(2), 34, m2))[1:]
    return np.concatenate([lo, hi])


def capfrac(n, R, d):
    # volume fraction of {x1 >= d} in a ball of radius R (signed distance d from the centre)
    x = np.clip(d / R, -1, 1)
    v = 0.5 * special.betainc((n + 1) / 2, 0.5, 1 - x * x)
    return np.where(x >= 0, v, 1 - v)


def dens(n, a, r):
    # density of the unit ball B in B(a e1, r); lens volumes in units of omega_n
    a, r = np.broadcast_arrays(np.asarray(a, float), np.asarray(r, float))
    with np.errstate(all="ignore"):
        d1 = (a * a + 1 - r * r) / (2 * np.maximum(a, 1e-300))
        rn = np.exp(-n * np.log(r))
        lens = capfrac(n, 1.0, d1) * rn + capfrac(n, r, a - d1)
    inside = np.where(r <= 1, 1.0, rn)
    return np.where(a >= 1 + r, 0.0, np.where(a <= np.abs(1 - r), inside, lens))


def bisect_sup(fdens, t, lo, hi, it=70):
    # largest x in [lo, hi] with fdens(x) > t, for fdens non-increasing (vectorized over arrays lo, hi)
    for _ in range(it):
        mid = (lo + hi) / 2
        good = fdens(mid) > t
        lo, hi = np.where(good, mid, lo), np.where(good, hi, mid)
    return lo


def sup_over_r(fdens, t, rs, lo_of, hi_of):
    # R_t = sup over r of (largest admissible centre offset) + r; grid search plus bounded refinement
    lo, hi = lo_of(rs), hi_of(rs)
    ok = fdens(lo, rs) > t
    vals = np.where(ok, bisect_sup(lambda x: fdens(x, rs), t, lo, hi) + rs, -1.0)
    i = int(np.argmax(vals))

    def one(r):
        l, h = lo_of(np.array([r])), hi_of(np.array([r]))
        if not fdens(l, r) > t:
            return -1.0
        return float(bisect_sup(lambda x: fdens(x, r), t, l, h)[0] + r)
    res = optimize.minimize_scalar(lambda r: -one(r), bounds=(rs[max(i - 1, 0)], rs[min(i + 1, len(rs) - 1)]), method="bounded",
                                   options={"xatol": 1e-11})
    return max(vals[i], -res.fun)


def Rt_ball(n, t, nr=400):
    rs = np.exp(np.linspace(math.log(0.02), math.log(max(5.0, 1.05 * t ** (-1.0 / n))), nr))
    return sup_over_r(lambda a, r: dens(n, a, r), t, rs, lambda r: np.where(r < 1, 1 - r, 0.0), lambda r: 1 + r)


tab = {1: (3.000, 19.000), 5: (1.5724, 2.4954), 20: (1.4504, 1.7274), 80: (1.4231, 1.5387), 320: (1.4164, 1.4702)}
for n, (r2, r10) in tab.items():
    say(f"  n={n}: R_1/2={Rt_ball(n, 0.5):.4f} (paper {r2}), R_1/10={Rt_ball(n, 0.1):.4f} (paper {r10})")
for n, paper in [(1, (5.001, 3.000, 1.671)), (5, (24.5, 10.95, 4.23)), (20, (2.29e4, 4.47e3, 554)), (80, (4.5e16, 4.4e14, 1.3e12))]:
    ts = tgrid(1e-12)
    Rn = np.array([Rt_ball(n, t, nr=200) ** n for t in ts])
    vals = [np.trapezoid(p * ts ** (p - 1) * Rn, ts) + ts[0] ** p * Rn[0] * p / (p - 1) for p in [1.5, 2.0, 4.0]]
    say(f"  n={n}: R_p(1_B) at p=1.5,2,4 = " + ", ".join(f"{v:.4g}" for v in vals) + f"  (paper {paper})")

# ---------------------------------------------------------------- G
say("G. slab: R_t = sup{c+r : P(|c + r V| <= 1/2) > t}, lim R_p = 2 int_0^1 p t^(p-1) R_t dt")


def cdfV(n, v):
    v = np.clip(v, -1, 1)
    return 0.5 + 0.5 * np.sign(v) * special.betainc(0.5, (n + 1) / 2, v * v)


def slab_dens(n, c, r):
    return cdfV(n, (0.5 - c) / r) - cdfV(n, (-0.5 - c) / r)


def Rt_slab(n, t, nr=300):
    fV0 = 1 / special.beta(0.5, (n + 1) / 2)  # density of V at 0; P(|c+rV|<=1/2) <= fV0/r
    rs = np.exp(np.linspace(math.log(0.01), math.log(2 * fV0 / t + 10), nr))
    return sup_over_r(lambda c, r: slab_dens(n, c, r), t, rs, lambda r: np.zeros_like(r), lambda r: r + 0.5)


def slab_ratio(n, ps):
    ts = tgrid(1e-8)
    R = np.array([Rt_slab(n, t) for t in ts])
    return [2 * (np.trapezoid(p * ts ** (p - 1) * R, ts) + ts[0] ** p * R[0] * p / (p - 1)) for p in ps]


say(f"  sanity n=1 (intervals), p=2: {slab_ratio(1, [2.0])[0]:.4f} (exact 3)")
for n, paper in [(10, (2.2115, 1.4063, 0.8377)), (100, (2.2242, 1.4054, 0.8226)), (800, (2.2264, 1.4059, 0.8211))]:
    v = slab_ratio(n, [1.5, 2.0, 4.0])
    say(f"  n={n}: R_p/sqrt(n+2) at p=1.5,2,4 = " + ", ".join(f"{x / math.sqrt(n + 2):.4f}" for x in v) + f"  (paper {paper})")
v2 = slab_ratio(2, [2.0])[0]
say(f"  n=2: R_2(slab, discs) = {v2:.4f} (paper 2.98 < 3)")
for p, paper in [(1.5, 2.2278), (2.0, 1.4065), (4.0, 0.8186)]:
    Cp = integrate.quad(lambda t: p * t ** (p - 1) / stats.norm.ppf((1 + t) / 2), 0, 1, limit=400)[0]
    say(f"  C({p}) = {Cp:.4f} (paper {paper})")

# ---------------------------------------------------------------- H
say("H. cross-polytope: rho* = 1 / min_g E|X - g U|, X ~ Exp(1), U ~ U[0,1]")
gfun = lambda g: g / 2 - 1 + 2 * (1 - math.exp(-g)) / g
r = optimize.minimize_scalar(gfun, bounds=(0.1, 5), method="bounded", options={"xatol": 1e-12})
say(f"  min at gamma={r.x:.6f}, value={r.fun:.8f}, threshold rho*={1 / r.fun:.6f} (paper 1.3107)")

# ---------------------------------------------------------------- I
say("I. companion near-extremizers E_{m,K} on the line: exact |{M 1_E > t}| via one-sided rising sun")


def build_E(m, K):
    a = np.array([0.0]); L = 1.0
    for _ in range(K):
        a = np.concatenate([a, a + L + L / m]); L = L * (2 + 1 / m)
    return a, a + 1.0, L


def levelset_measure(a, b, t):
    # E = union of [a_j, b_j] (sorted, disjoint, gaps > 0); G(x) = |E cap (-inf,x]| - t x
    F_b = np.cumsum(b - a)
    Gb = F_b - t * b                      # G at right endpoints (local maxima of G)
    Ga = (F_b - (b - a)) - t * a          # G at left endpoints (local minima of G)
    gaps = a[1:] - b[:-1]
    # M_R shadow in gap j (between b_j and a_{j+1}): x > b_j + (G(b_j) - Mright_j)/t, Mright_j = max_{k>j} G(b_k)
    Mright = np.maximum.accumulate(Gb[::-1])[::-1][1:]
    lenR = np.clip(gaps - (Gb[:-1] - Mright) / t, 0, gaps)
    # M_L shadow in gap j: x < a_{j+1} - (Mleft_j - G(a_{j+1}))/t ... G(x) > min_{a<x} G = Mleft_j = min_{k<=j} G(a_k)
    Mleft = np.minimum.accumulate(Ga)[:-1]
    # left part of gap j: G(x) = G(b_j) - t (x - b_j) > Mleft_j  iff  x < b_j + (G(b_j) - Mleft_j)/t
    lenL = np.clip((Gb[:-1] - Mleft) / t, 0, gaps)
    inside = np.minimum(gaps, lenR + lenL).sum()
    # left tail: G(x) = -t x for x < a_0, shadowed by M_R iff -t x < max_k G(b_k)
    tail_left = max(0.0, a[0] + Gb.max() / t)
    # right tail: x > b_last, G(x) = F_tot - t x; shadowed by M_L iff G(x) > min_k G(a_k)
    Gmin = min(Ga.min(), 0.0)
    tail_right = max(0.0, (F_b[-1] - t * b[-1] - Gmin) / t)
    return F_b[-1] + inside + tail_left + tail_right


def ratio_E(m, K, ps, nt=3000):
    a, b, L = build_E(m, K)
    E = b[-1] - a[0] - (a[1:] - b[:-1]).sum()
    us = np.linspace(math.log(1e-12), 0, nt)
    meas = np.array([levelset_measure(a, b, math.exp(u)) for u in us])
    res = []
    for p in ps:
        res.append((np.trapezoid(p * np.exp(p * us) * meas, us) + math.exp(p * us[0]) * meas[0] * p / (p - 1)) / E)
    return res, E, L


a, b, L = build_E(1, 0)
say(f"  sanity: single interval, p=2: ratio={ratio_E(1, 0, [2.0])[0][0]:.5f} (exact (p+1)/(p-1)=3)")
for (m, K) in [(2, 10), (3, 14), (4, 16), (6, 18)]:
    for p in [1.5, 2.0, 4.0]:
        (r,), E, L = ratio_E(m, K, [p])
        lo = p / (p - 1) * (1 + math.exp(-(p - 1) * K / (2 * m)) / p)
        hi = p / (p - 1) * (1 + 1 / (m + 1) + math.exp(-(p - 1) * K / (2 * m + 1)))
        say(f"  m={m} K={K} p={p}: ratio={r:.5f}; companion bounds [{lo:.5f}, {hi:.5f}]; p/(p-1)={p / (p - 1):.4f}, (p+1)/(p-1)={(p + 1) / (p - 1):.4f}")

open(__file__.replace(".py", ".txt"), "w").write("\n".join(out) + "\n")
