"""Numerical evidence for Theorem A (Section 3) and Lemma 10.1 of the paper.

A = diag(2^-n), n = 0..N (truncated at N = 40), alpha_n = 2^-n,
  x(t) = a e^-t e_0 + Lam sum_{n>=1} alpha_n Z(2^n (t-1) + 2) e_n,
  g(t) = (Ax)'(t) + x(t) = Lam sum_{n>=1} alpha_n psi(2^n (t-1) + 2) e_n,
with Lam = gamma0 a / (e m1).  The paper proves: chord ratio ||g(s)-g(t)|| / ||x(s)-x(t)|| <= gamma0;
||x(1 +- h) - x(1)|| >= c h sqrt(floor(log2 1/h)) with c = (1-e^-1) e^-2 Lam J;
Lam^2 J^2 e^-6 floor(log2 1/|t-1|) <= ||x'(t)||^2 <= a^2 + Lam^2 (M0^2 + J^2 (1 + log2 1/|t-1|));
||x(t)|| <= (1 + 1/(2 sqrt 3)) a e^-t; and (Lemma 10.1) for 1/2 <= s < 1 < ... the local chord bound
||g(s)-g(t)|| <= (e^2 m1/J) N(s)^(-1/2) ||x(s)-x(t)||, N(s) = floor(log2(1/(1-s))).
The script tests these inequalities on the truncated curve; it is evidence, not proof.
Run:  python3 check_thmA.py > check_thmA_output.txt
"""
import numpy as np

from bump import M0, J, Response, dpsi, m1, psi

rng = np.random.default_rng(20261206)
R = Response(1.0)
N = 40
n = np.arange(1, N + 1)
alpha = 2.0 ** (-n)
a = 0.5


def tau(t):
    return (np.asarray(t, dtype=float)[:, None] - 1.0) / alpha[None, :] + 2.0


def x_of(t, Lam):
    return np.hstack([a * np.exp(-np.asarray(t))[:, None], Lam * alpha[None, :] * R.Z(tau(t))])


def g_of(t, Lam):
    return np.hstack([np.zeros((len(t), 1)), Lam * alpha[None, :] * psi(tau(t))])


def dx_of(t, Lam):
    return np.hstack([-a * np.exp(-np.asarray(t))[:, None], Lam * R.dZ(tau(t))])


def dg_of(t, Lam):
    return np.hstack([np.zeros((len(t), 1)), Lam * dpsi(tau(t))])


def x_diff(s, t, Lam):
    """x(s) - x(t) without cancellation in the freely decaying modes."""
    d0 = -a * np.exp(-s) * np.expm1(-(t - s))
    return np.hstack([d0[:, None], Lam * alpha[None, :] * R.diff(tau(s), tau(t))])


def sample_pairs(P):
    pts = np.concatenate([rng.uniform(0, 3, P), 1 - 2.0 ** (-rng.uniform(0, 36, P)),
                          1 + 2.0 ** (-rng.uniform(0, 36, P // 3)),
                          1 - 2.0 ** (-rng.integers(1, 36, P // 3)) * (1 + 2.0 ** (-rng.uniform(1, 30, P // 3)))])
    s = rng.choice(pts, P)
    t = rng.choice(pts, P)
    lo, hi = np.minimum(s, t), np.maximum(s, t)
    keep = hi - lo > 1e-15
    return lo[keep], hi[keep]


print(f"profile: M0 = {M0:.10e}, m1 = {m1:.10e}, J = {J:.10e}, m1/J = {m1 / J:.6f}")
for gamma0 in [0.25, 1.0]:
    Lam = gamma0 * a / (np.e * m1)
    print(f"\n=== gamma0 = {gamma0}, a = {a}, Lam = {Lam:.6e}, N = {N} modes ===")

    # 1) the equation (Ax)' + x = g, by central differences (tests the tabulated response)
    ts = np.concatenate([rng.uniform(0.02, 2.5, 300), [0.3, 0.6, 0.9, 0.99, 1.01, 1.2]])
    h = 1e-6 * np.minimum(1.0, np.abs(ts - 1.0) + 1e-3)
    Ad = (x_of(ts + h, Lam) - x_of(ts - h, Lam)) * np.concatenate([[1.0], alpha])[None, :] / (2 * h[:, None])
    res = np.linalg.norm(Ad + x_of(ts, Lam) - g_of(ts, Lam), axis=1) / (a + Lam)
    print(f"max relative residual of (Ax)' + x - g at {len(ts)} times: {res.max():.2e}")

    # 2) chord ratio, including the pairs (s, infinity)
    lo, hi = sample_pairs(60000)
    num = np.linalg.norm(g_of(lo, Lam) - g_of(hi, Lam), axis=1)
    den = np.linalg.norm(x_diff(lo, hi, Lam), axis=1)
    ratio = num / den
    s_inf = rng.uniform(0, 3, 5000)
    ratio_inf = np.linalg.norm(g_of(s_inf, Lam), axis=1) / np.linalg.norm(x_of(s_inf, Lam), axis=1)
    print(f"max chord ratio over {len(lo)} pairs: {ratio.max():.6f};  over {len(s_inf)} pairs (s, infinity): "
          f"{ratio_inf.max():.6f};  proved bound gamma0 = {gamma0}")

    # 3) increments at t = 1 (the last column omits the clock mode e_0, which dominates at accessible scales)
    c = (1 - np.exp(-1)) * np.exp(-2) * Lam * J
    print("  h        ||x(1-h)-x(1)||/h   ||x(1+h)-x(1)||/h   c sqrt(floor(log2 1/h))   shell part of ||x(1-h)-x(1)||/h")
    one = np.array([1.0])
    for k in [1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 36]:
        hh = 2.0 ** (-k)
        dvec = x_diff(np.array([1 - hh]), one, Lam)
        dm = np.linalg.norm(dvec) / hh
        dp = np.linalg.norm(x_diff(one, np.array([1 + hh]), Lam)) / hh
        print(f"  2^-{k:<3d}  {dm:.6e}       {dp:.6e}       {c * np.sqrt(np.floor(np.log2(1 / hh))):.6e}"
              f"              {np.linalg.norm(dvec[0, 1:]) / hh:.6e}")

    # 4) ||x'(t)||^2 against the two bounds
    print("  |t-1|    ||x'(1-h)||^2    ||x'(1+h)||^2    lower bound      upper bound")
    worst_lo, worst_hi = np.inf, 0.0
    for k in range(1, 37):
        hh = 2.0 ** (-k)
        v = np.linalg.norm(dx_of(np.array([1 - hh, 1 + hh]), Lam), axis=1) ** 2
        lb = Lam**2 * J**2 * np.exp(-6) * np.floor(np.log2(1 / hh))
        ub = a**2 + Lam**2 * (M0**2 + J**2 * (1 + np.log2(1 / hh)))
        worst_lo = min(worst_lo, v.min() / lb)
        worst_hi = max(worst_hi, v.max() / ub)
        if k in (1, 4, 8, 16, 24, 32, 36):
            print(f"  2^-{k:<3d}  {v[0]:.6e}     {v[1]:.6e}     {lb:.6e}     {ub:.6e}")
    print(f"  over |t-1| = 2^-k, k = 1..36: min ||x'||^2 / lower bound = {worst_lo:.3f} (>= 1),"
          f" max ||x'||^2 / upper bound = {worst_hi:.3f} (<= 1)")

    # 5) size
    tt = np.concatenate([np.linspace(0, 6, 6001), 1 - 2.0 ** (-np.arange(1, 37))])
    nx = np.linalg.norm(x_of(tt, Lam), axis=1) * np.exp(tt)
    print(f"max ||x(t)|| e^t = {nx.max():.6f};  proved bound (1 + 1/(2 sqrt 3)) a = {(1 + 1 / (2 * np.sqrt(3))) * a:.6f}")

    # 6) Lemma 10.1: pairwise local chord bound, and the size of the jet D(x(t)) = g'(t) (x) x'(t) / ||x'(t)||^2
    lo2 = 1 - 2.0 ** (-rng.uniform(1, 36, 60000))
    hi2 = np.where(rng.random(60000) < 0.5, lo2 + (1 - lo2) * 2.0 ** (-rng.uniform(0, 12, 60000)),
                   1 + 2.0 ** (-rng.uniform(0, 36, 60000)))
    ok = hi2 - lo2 > 1e-15
    lo2, hi2 = lo2[ok], hi2[ok]
    Ns = np.floor(np.log2(1 / (1 - lo2)))
    r2 = np.linalg.norm(g_of(lo2, Lam) - g_of(hi2, Lam), axis=1) / np.linalg.norm(x_diff(lo2, hi2, Lam), axis=1)
    bnd = np.exp(2) * m1 / J / np.sqrt(Ns)
    print(f"Lemma 10.1: max over {len(lo2)} pairs with 1/2 <= s < 1 of ratio / ((e^2 m1/J) N(s)^-1/2) = "
          f"{(r2 / bnd).max():.4f} (<= 1)")
    print("  m0    max chord ratio, s in [1-2^-m0, 1)    bound (e^2 m1/J) m0^-1/2    max ||D(x(t))||, t in [1-2^-m0, 1)")
    for m0 in [1, 2, 4, 8, 16, 24, 32]:
        sel = lo2 >= 1 - 2.0 ** (-m0)
        tj = 1 - 2.0 ** (-rng.uniform(m0, 36, 4000))
        if not sel.any():
            continue
        Dn = np.linalg.norm(dg_of(tj, Lam), axis=1) / np.linalg.norm(dx_of(tj, Lam), axis=1)
        print(f"  {m0:<4d}  {r2[sel].max():.6f}                              {np.exp(2) * m1 / J / np.sqrt(m0):.4f}"
              f"                     {Dn.max():.6f}")
