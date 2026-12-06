"""D09: check E'(t) = sum m_j Z_j^2 + 2 sum o_j Z_j Z_{j+1} + rho_1 a_1 Z_0 Z_1 (sites j >= 1) by central differences,
for the q-weight rho_j = exp(phi(x_j)) (u_j + w_j)^(-q). Also the bulk symbol rate and k1-dependence of the margin.
"""
import numpy as np
import d06_zq as Z

wt = np.load("d06_best.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
U, h, k = Z.U, Z.h, Z.k
W2 = U[k:, 1:] ** 2
U2 = U[:-k, :-1] ** 2
Zs = np.cumsum((W2 - U2)[:, ::-1], axis=1)[:, ::-1]
JW = 70


def energy_terms(n):
    t = n * h
    u = U[n, :-1]; w = U[n + k, 1:]; g = U[n + k, 0] ** 2
    J = np.where((u > 1e-60) & (w > 1e-60))[0].max()
    J = min(J, int(2 * t) + JW)
    P = Z.prep_state(u, w, g, t, 1e-300)
    sl = slice(0, J)
    x = P["x"][sl]; a = P["a"][sl]; b = P["b"][sl]
    phi, dphi = Z.phi_eval(x, vals, k1, k2)
    rho = np.exp(phi) * a ** (-q)
    zz = Zs[n, 1:J + 1]
    return t, rho, zz, a, b, dphi, P, J


def E_of(n, J):
    t = n * h
    u = U[n, :-1]; w = U[n + k, 1:]
    j = np.arange(1, J + 1)
    phi, _ = Z.phi_eval(j - 2 * t, vals, k1, k2)
    a = u[1:J + 1] + w[1:J + 1]
    return 0.5 * np.sum(np.exp(phi) * a ** (-q) * Zs[n, 1:J + 1] ** 2)


print("t, E'(fd), E'(formula), rel.err (truncated sums up to J; tail beyond J negligible)")
for t in [6.13, 10.37, 15.21, 20.09, 25.33, 7.77]:
    n = int(round(t / h))
    tt, rho, zz, a, b, dphi, P, J = energy_terms(n)
    ad = (P["ud"] + P["wd"])[:J]
    rhodot = rho * (-2 * dphi - q * ad / a)
    m = 0.5 * rhodot - rho * (a - b)
    o = 0.5 * (rho[1:] * a[1:] - rho[:-1] * b[:-1])
    Z0 = Zs[n, 0]
    form = np.sum(m * zz ** 2) + 2 * np.sum(o * zz[:-1] * zz[1:]) + rho[0] * a[0] * Z0 * zz[0]
    # truncation correction: the J-th equation couples to Z_{J+1}
    form_tr = form - rho[-1] * b[-1] * zz[-1] * Zs[n, J + 1]
    fd = (E_of(n + 1, J) - E_of(n - 1, J)) / (2 * h)
    print(f"  t={t:5.1f}: fd={fd: .6e} formula={form_tr: .6e} rel={abs(fd - form_tr) / abs(fd):.2e}  J={J}")

print("bulk symbol rate  gamma_bulk(k1) = 1 - k1 - 2 exp(-k1/2) + exp(k1/2):")
for kk in [0.1, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]:
    print(f"  k1={kk:.2f}: {1 - kk - 2 * np.exp(-kk / 2) + np.exp(kk / 2):.4f}")
print("front margin vs k1 (phases at t0=30, all snapshots):")
for kk in [0.2, 0.25, 0.3, 0.35, 0.45]:
    ev = max(Z.maxeig(Z.prep(nn), vals, kk, k2, q)[0] for nn in range(3000, 3050))
    print(f"  k1={kk:.2f}: max eig {ev: .5f}")
