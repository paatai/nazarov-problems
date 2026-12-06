"""Numerical sanity check (evidence only) for constructor_A.md, Theorem 9 (geometrically growing shell amplitudes).

Shell part only (clock removed, a = 0), Lambda_n = kappa^n:
  x(t) = sum_n kappa^n 2^{-n} Z(2^n (t-1) + 2) e_n,  g(t) = sum_n kappa^n 2^{-n} psi(2^n (t-1) + 2) e_n.
Theory (proof of Thm 9): for pairs with kappa^{2M} >= 2 the ratio ||g(s)-g(t)|| / ||x(s)-x(t)|| is at most
  B(kappa) = 2 sqrt(2) e^2 kappa^5 (m1/J) sqrt(1 - kappa^{-2}),
uniformly in the depth rho = max(|s-1|, |t-1|).  We print the max ratio per depth band and compare with B(kappa),
and check ||x'(t)|| ~ |t-1|^{-beta}, beta = log2(kappa).
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(1)


def psi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    out[m] = np.exp(-1.0 / (v[m] * (1.0 - v[m])))
    return out


def dpsi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    w = v[m]
    out[m] = np.exp(-1.0 / (w * (1.0 - w))) * (1.0 - 2.0 * w) / (w * (1.0 - w)) ** 2
    return out


J = quad(lambda v: np.exp(v) * float(psi(np.array([v]))[0]), 0, 1, epsabs=1e-14, epsrel=1e-13)[0]
vv = np.linspace(0, 1, 200001)
m1 = np.abs(dpsi(vv)).max()
tt = np.linspace(0, 1, 400001)
integrand = np.exp(tt) * psi(tt)
cum = np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(tt))])
Ztab = np.exp(-tt) * cum


def Z(tau):
    tau = np.asarray(tau, dtype=float)
    out = np.zeros_like(tau)
    m_ = (tau > 0) & (tau < 1)
    out[m_] = np.interp(tau[m_], tt, Ztab)
    m2 = tau >= 1
    out[m2] = J * np.exp(-tau[m2])
    return out


N = 50
n = np.arange(1, N + 1)
alpha = 2.0 ** (-n)


def X(t, kap):
    tau = (t[:, None] - 1.0) / alpha[None, :] + 2.0
    return (kap ** n * alpha)[None, :] * Z(tau)


def G(t, kap):
    tau = (t[:, None] - 1.0) / alpha[None, :] + 2.0
    return (kap ** n * alpha)[None, :] * psi(tau)


def dX(t, kap):
    tau = (t[:, None] - 1.0) / alpha[None, :] + 2.0
    return (kap ** n)[None, :] * (psi(tau) - Z(tau))


P = 30000
u = rng.uniform(1, 38, P)
s = 1.0 - 2.0 ** (-u)
kind = rng.integers(0, 3, P)
v = rng.uniform(1, 38, P)
w = rng.uniform(0, 12, P)
t = np.where(kind == 0, 1.0 - 2.0 ** (-v), np.where(kind == 1, 1.0 + 2.0 ** (-v), s + (1.0 - s) * 2.0 ** (-w)))
lo, hi = np.minimum(s, t), np.maximum(s, t)
keep = hi - lo > 0
lo, hi = lo[keep], hi[keep]
rho = np.maximum(np.abs(lo - 1.0), np.abs(hi - 1.0))

print(f"J = {J:.10f}, m1 = {m1:.6e}, m1/J = {m1 / J:.4f}")
for kap in [1.02, 1.05, 1.1, 1.19]:
    ratio = np.linalg.norm(G(lo, kap) - G(hi, kap), axis=1) / np.linalg.norm(X(lo, kap) - X(hi, kap), axis=1)
    B = 2 * np.sqrt(2) * np.e ** 2 * kap ** 5 * (m1 / J) * np.sqrt(1 - kap ** -2)
    Mneed = np.log(2) / (2 * np.log(kap))
    print(f"\nkappa = {kap}: beta = log2 kappa = {np.log2(kap):.4f}; bound B = {B:.3f}; "
          f"regime kappa^(2M)>=2 needs M >= {Mneed:.1f}")
    for k in range(2, 38, 6):
        band = (rho <= 2.0 ** (-k)) & (rho > 2.0 ** (-k - 6))
        if band.any():
            print(f"  rho in (2^-{k + 6}, 2^-{k}]: pairs = {band.sum():5d}, max ratio = {ratio[band].max():.4f}")
    hs = 2.0 ** (-np.arange(4, 37, 4))
    nx = np.linalg.norm(dX(1.0 - hs, kap), axis=1)
    print("  ||x'(1-h)|| * h^beta for h = 2^-4, 2^-8, ..., 2^-36:", np.array2string(nx * hs ** np.log2(kap), precision=4))
