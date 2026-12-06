"""D07: validate the optimized weight from d06 (q-form, sites j >= 1).
(1) fine phases at several base times; (2) truncation level umin; (3) random relative perturbations of (u, w, g);
(4) phase perturbations w_j = u_{j+1}(t + 1/2 + d); (5) the energy F = sqrt(2E) along the orbit and its decay.
"""
import sys
import numpy as np
import d06_zq as Z

wt = np.load(sys.argv[1] if len(sys.argv) > 1 else "d06_best.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
U, h, k = Z.U, Z.h, Z.k
nmax = U.shape[0] - k - 1


def chain_rhs_parts(u, w, g):
    ud = np.empty_like(u); wd = np.empty_like(w)
    ud[0] = 1.0 - u[0] * u[1]; wd[0] = g - w[0] * w[1]
    ud[1:-1] = u[:-2] ** 2 - u[1:-1] * u[2:]
    wd[1:-1] = w[:-2] ** 2 - w[1:-1] * w[2:]
    ud[-1] = u[-2] ** 2 - u[-1] ** 2; wd[-1] = w[-2] ** 2 - w[-1] ** 2
    return ud, wd


def eig_of_state(u, w, g, t, umin=1e-250):
    P = Z.prep_state(u, w, g, t, umin)
    return Z.maxeig(P, vals, k1, k2, q)[0]


print(f"weight: q={q:.4f} k1={k1:.4f} k2={k2:.4f}")
print("(1) fine phases (every snapshot, one half-period) at base times:")
for t0 in [10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 39.4]:
    ns = range(int(round(t0 / h)), min(int(round((t0 + 0.5) / h)), nmax))
    evs = [Z.maxeig(Z.prep(n), vals, k1, k2, q)[0] for n in ns]
    print(f"   t0={t0:5.1f}: max {max(evs): .5f}  min {min(evs): .5f}")

print("(2) truncation level umin (t0=30 phases, stride 5):")
for umin in [1e-60, 1e-100, 1e-150, 1e-200, 1e-250, 1e-290]:
    evs = [Z.maxeig(Z.prep(n, umin), vals, k1, k2, q)[0] for n in range(3000, 3050, 5)]
    print(f"   umin={umin:.0e}: max {max(evs): .5f}")

rng = np.random.default_rng(1)
print("(3) random relative perturbations u*(1+e*xi), xi uniform[-1,1] iid, 40 draws x 10 phases:")
for eps in [0.01, 0.03, 0.05, 0.1, 0.2]:
    worst = -np.inf
    for n in range(3000, 3050, 5):
        u0 = U[n, :-1].copy(); w0 = U[n + k, 1:].copy(); g0 = U[n + k, 0] ** 2
        for _ in range(40):
            u = u0 * (1 + eps * rng.uniform(-1, 1, u0.size))
            w = w0 * (1 + eps * rng.uniform(-1, 1, w0.size))
            g = g0 * (1 + eps * rng.uniform(-1, 1))
            worst = max(worst, eig_of_state(u, w, g, n * h))
    print(f"   eps={eps:.2f}: worst max eig {worst: .5f}")

print("(4) phase perturbation w_j = u_{j+1}(t+1/2+d):")
for dd in [-20, -10, -5, -2, 2, 5, 10, 20]:
    worst = -np.inf
    for n in range(3000, 3050, 2):
        u = U[n, :-1].copy(); w = U[n + k + dd, 1:].copy(); g = U[n + k + dd, 0] ** 2
        worst = max(worst, eig_of_state(u, w, g, n * h))
    print(f"   d={dd * h:+.2f}: worst max eig {worst: .5f}")

print("(5) F(t) = sqrt(sum_{j>=1} rho_j Z_j^2) along the orbit, Z from tail sums:")
W2 = U[k:, 1:] ** 2
U2 = U[:-k, :-1] ** 2
Zs = np.cumsum((W2 - U2)[:, ::-1], axis=1)[:, ::-1]
for t in [5, 10, 15, 20, 25, 30, 35, 39.5]:
    n = int(round(t / h))
    u = U[n, :-1]; w = U[n + k, 1:]
    J = np.where((u > 1e-250) & (w > 1e-250))[0].max()
    j = np.arange(1, J + 1)
    x = j - 2 * t
    phi, _ = Z.phi_eval(x, vals, k1, k2)
    a = u[1:J + 1] + w[1:J + 1]
    rho = np.exp(phi) * a ** (-q)
    F = np.sqrt(np.sum(rho * Zs[n, 1:J + 1] ** 2))
    print(f"   t={t:5.1f}: F={F:.3e}  |Z0|={abs(Zs[n, 0]):.2e}  sqrt(rho_1)={np.sqrt(rho[0]):.2e}  "
          f"min rho={rho.min():.2e}")
