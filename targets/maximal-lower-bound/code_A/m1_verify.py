"""Numerical checks of every step of the n=1 sharpness proof (constructor_A.md, Part I).
Evidence only; the proof is in constructor_A.md."""
import numpy as np
from hier import hier_set, densities, IntervalSet


def brute_M(S, x):
    """Direct evaluation of M_L 1_E, M_R 1_E at points x (in gaps or outside E)."""
    a, b, Fi, Fe = S.a, S.b, S.Fincl, S.Fexcl
    out_R = np.zeros_like(x)
    out_L = np.zeros_like(x)
    for t, xx in enumerate(x):
        k = np.searchsorted(b, xx)          # components j >= k lie to the right of xx
        Fx = Fi[k - 1] if k > 0 else 0.0    # mass left of xx (xx assumed outside E)
        if k < S.n:
            out_R[t] = np.max((Fi[k:] - Fx) / (b[k:] - xx))
        if k > 0:
            out_L[t] = np.max((Fx - Fe[:k]) / (xx - a[:k]))
    return out_L, out_R


def check_levels(m, K, rng):
    a, b = hier_set(m, K)
    S = IntervalSet(a, b)
    d = densities(m, K)
    rho = m / (m + 1.0)
    # (1) rising sun equalities |{M_R>s}| = |{M_L>s}| = |E|/s
    err_rs = 0.0
    for s in np.exp(rng.uniform(np.log(1e-3 * d[-1]), 0, 400)):
        t = S.level_measures(s)
        err_rs = max(err_rs, abs(t['R'] * s / S.E - 1), abs(t['L'] * s / S.E - 1))
    # (2) covering claim |A_s| >= |E|/d_i for s < rho d_{i-1} (t_0 := 1), and the level bound
    worst_cov = np.inf
    worst_bound = -np.inf
    for i in range(K + 1):
        top = 1.0 if i == 0 else rho * d[i - 1]
        bot = rho * d[i]
        for s in np.linspace(bot, top, 60, endpoint=False):
            t = S.level_measures(s)
            worst_cov = min(worst_cov, t['A'] / (S.E / d[i]))
            worst_bound = max(worst_bound, t['M'] / (2 * S.E / s - S.E / d[i]))
    # (3) exact level sets vs brute force on sample points
    gaps_lo, gaps_hi = b[:-1], a[1:]
    idx = rng.integers(0, len(gaps_lo), 300)
    x = gaps_lo[idx] + rng.uniform(0.001, 0.999, 300) * (gaps_hi[idx] - gaps_lo[idx])
    ML, MR = brute_M(S, x)
    mism = 0
    for s in [0.3, 0.6, 0.9, 0.99]:
        valsR = b - S.Fincl / s
        sufmin = np.minimum.accumulate(valsR[::-1])[::-1]
        k = np.searchsorted(b, x)
        cR = S.Fincl[k - 1] / s + sufmin[k]
        mism += np.sum((MR > s) != (x > cR))
    return err_rs, worst_cov, worst_bound, mism


def bound_B(p, m, K):
    rho = m / (m + 1.0)
    dK = densities(m, K)[-1]
    q = (rho * dK) ** (p - 1)
    return p / (p - 1) * (2 * q + (2 - rho) * (1 - q))


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    print('step checks: (m,K) | max rel err rising sun | min |A_s|/(|E|/d_i) | max mu/(bound) | brute mismatches')
    for (m, K) in [(1, 6), (2, 8), (4, 10), (9, 12)]:
        r = check_levels(m, K, rng)
        print((m, K), '| %.2e | %.6f | %.6f | %d' % r)
    print('\nratio ||M 1_E||_p^p/|E| vs proven bound B and target p/(p-1)')
    for (m, K) in [(4, 10), (9, 12), (16, 11)]:
        a, b = hier_set(m, K)
        S = IntervalSet(a, b)
        for p in [1.25, 2.0, 3.0, 5.0, 10.0]:
            val = S.lp_norm_p(p, nv=40001) / S.E
            print('m=%2d K=%2d p=%5.2f  ratio=%.6f  bound=%.6f  target=%.6f' %
                  (m, K, p, val, bound_B(p, m, K), p / (p - 1)))
