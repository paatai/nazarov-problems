# Hostile audit G -- evidence only (not proof).
# Lemma B1: for the planar SDE dX = grad H(X) dt + sqrt2 dW (flat-top H), started at |y| > 1,
# tau_1 = T_{1/2}(Yhat) <= T_0(Yhat) with T_0 ~ (|y|^2/2)/(2 G_mu), mu = gamma/8.
# Checks by Euler-Maruyama in the plane (independent of the radial reduction):
#  (a) E tau_1 = (|y|^2 - 1)/(gamma/2 - 4)  (paper lem:arrival);
#  (b) empirical P(tau_1 <= s) >= P(G_mu >= |y|^2/(4s)) >= exp(-|y|^2/(4s));
#  (c) tau_1 + S, S ~ 1/(4 G_mu) independent, has the law of |y|^2/(4 G_mu) (strong Markov at T_{1/2}).
import numpy as np
from scipy import special, stats

rng = np.random.default_rng(20261210)
r1 = 2 ** -0.5


def gradH(x, g):
    rr = np.sqrt((x ** 2).sum(axis=1))
    Hp = np.where(rr >= 1, -g / (4 * rr), np.where(rr >= r1, -g * (rr ** 2 - r1 ** 2) / (2 * rr), 0.0))
    return (Hp / np.maximum(rr, 1e-300))[:, None] * x


def hit_times(g, y0, npaths, dt):
    x = np.zeros((npaths, 2))
    x[:, 0] = y0
    tau = np.full(npaths, np.nan)
    alive = np.ones(npaths, bool)
    t = 0.0
    while alive.any():
        idx = np.nonzero(alive)[0]
        xa = x[idx]
        xa = xa + gradH(xa, g) * dt + np.sqrt(2 * dt) * rng.standard_normal((len(idx), 2))
        x[idx] = xa
        t += dt
        hit = (xa ** 2).sum(axis=1) <= 1.0
        tau[idx[hit]] = t
        alive[idx[hit]] = False
        if t > 200:
            break
    return tau


for g, y0, dt in ((40.0, 4.0, 2e-4), (200.0, 8.0, 5e-5)):
    mu = g / 8
    tau = hit_times(g, y0, 20000, dt)
    nu = g / 2 - 4
    print(f"gamma={g:g}, |y|={y0}: E tau_1 MC = {np.nanmean(tau):.4f} (exact {(y0**2-1)/nu:.4f}), "
          f"missing {np.isnan(tau).sum()}")
    for s in np.quantile(tau, [0.01, 0.05, 0.2, 0.5, 0.8]):
        emp = np.mean(tau <= s)
        lowT0 = special.gammaincc(mu, y0 ** 2 / (4 * s))
        print(f"   s={s:.4f}: P_MC(tau_1<=s)={emp:.4f} >= P(T_0<=s)={lowT0:.4f} >= exp(-|y|^2/4s)={np.exp(-y0**2/(4*s)):.4f}")
    s4 = 4 * y0 ** 2 / g
    print(f"   s=4|y|^2/gamma={s4:.4f}: P_MC = {np.mean(tau <= s4):.4f} (claim >= 1/8)")
    S = 1 / (4 * rng.gamma(mu, 1.0, size=tau.size))
    T0 = tau + S
    ref = y0 ** 2 / (4 * rng.gamma(mu, 1.0, size=200000))
    ks = stats.ks_2samp(T0, ref)
    print(f"   KS(tau_1 + S vs |y|^2/(4G_mu)): D={ks.statistic:.4f}, p={ks.pvalue:.3f}  "
          f"(Euler bias O(sqrt dt) in the hitting time expected)")
