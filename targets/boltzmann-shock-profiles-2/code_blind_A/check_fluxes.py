# Curated by Paata Ivanisvili
# Checks (evidence only) of the integrated inequalities (3.3) and (3.6) of blind_reconstruction_A.md.
# F is a finite sum of uniform measures on rings {xi = xi_i, |v_perp| = r_i} with weights m_i, scaled to
# j = P = 1.  All sums over pairs and the means over sigma are computed by quadrature (no Monte Carlo):
#   E_sigma[psi(|v'|^2)+psi(|v'_*|^2)] = int_{-1}^1 psi(A+Bx)dx,
#   E_sigma[xi'chi(|v'|^2)+xi'_*chi(|v'_*|^2)] = c_xi int_{-1}^1 (1+Rx/|c|)chi(A+Bx)dx.
import numpy as np

rng = np.random.default_rng(3)
gx, gw = np.polynomial.legendre.leggauss(48)
naz = 16
az = 2 * np.pi * (np.arange(naz) + 0.5) / naz


def theta(z, N):
    return N * z / (N + z)


def lam(z, N):
    return N * z**2 / (N + z) ** 2


def phi(z, N):
    return z**2 / (N + z)


def chi(z, N):
    y = z / N
    return np.sqrt(N) * (y**1.5 / (1 + y) + 4 * (np.sqrt(y) - np.arctan(np.sqrt(y))))


def rings(kind):
    n = 60
    if kind == 0:        # bulk and a tail with density like |v|^(-p), p between 5.2 and 7
        p = rng.uniform(5.2, 7.0)
        s = np.concatenate([np.abs(rng.normal(size=n // 2)) + 0.05, 10 ** np.linspace(0, 3, n // 2)])
        m = np.concatenate([np.ones(n // 2), s[n // 2:] ** (3 - p)])
    elif kind == 1:      # cold dense gas and few fast particles
        s = np.concatenate([10 ** rng.uniform(-3, -1, n // 2), 10 ** rng.uniform(0, 2.5, n // 2)])
        m = np.concatenate([10 ** rng.uniform(0, 3, n // 2), s[n // 2:] ** (-2.6)])
    else:                # random speeds and weights, second moment of every shell bounded
        s = 10 ** rng.uniform(-2, 3, n)
        m = rng.random(n) * np.minimum(1, s ** (-2.4))
    c = rng.uniform(-1, 1, n) if rng.random() < 0.5 else np.clip(rng.uniform(-0.2, 1.2, n), -1, 1)
    return s * c + 0.3, s * np.sqrt(1 - c**2), m


worst33, worst36, used = -9.0, 0.0, 0
for trial in range(400):
    xi, r, m = rings(trial % 3)
    j0, P0 = (m * xi).sum(), (m * xi**2).sum()
    if j0 <= 0:
        continue
    a = P0 / j0
    xi, r, m = xi / a, r / a, m * a / j0
    rho = m.sum()
    z = xi**2 + r**2
    m2, m52 = (m * z).sum(), (m * z**1.25).sum()
    if m2 > 50:
        continue
    used += 1
    dot = xi[:, None, None] * xi[None, :, None] + r[:, None, None] * r[None, :, None] * np.cos(az)
    A = np.broadcast_to(((z[:, None] + z[None, :]) / 2)[..., None], dot.shape)
    w = np.sqrt(np.maximum(2 * A - 2 * dot, 0))
    c = np.sqrt(np.maximum(2 * A + 2 * dot, 0)) / 2
    B = c * w
    cxi = ((xi[:, None] + xi[None, :]) / 2)[..., None]
    pair = (m[:, None] * m[None, :])[..., None] / naz
    arg = A[..., None] + B[..., None] * gx
    ratio = np.where(c > 1e-12, w / 2 / np.maximum(c, 1e-12), 0)[..., None]
    for N in (30.0, 300.0, 3000.0, 30000.0):
        gain = (gw * theta(arg, N)).sum(-1)
        J = gain - theta(z, N)[:, None, None] - theta(z, N)[None, :, None]
        dY = (pair * w * J).sum() / (2 * rho)
        good = (m * np.sqrt(z) * lam(z, N)).sum()
        worst33 = max(worst33, (good / 24 - dY) * N / (m52**2 / rho + m2**2.5))
        for M in (N * 1.5, N * 30):
            ch = lambda y: chi(y, N) - chi(y, M)
            g = cxi * (gw * (1 + ratio * gx) * ch(arg)).sum(-1)
            L = g - (xi * ch(z))[:, None, None] - (xi * ch(z))[None, :, None]
            coll = (pair * w * L).sum() / (2 * rho)
            main = -(m * xi * (phi(z, N) - phi(z, M))).sum()
            bound = (m * (z**2 + z**1.5) / (N + z)).sum() * (1 + m2)
            worst36 = max(worst36, abs(coll - main) / bound)
print(f"{used} densities with j=P=1, m_2 <= 50; N = 30 ... 30000, M = 1.5N, 30N")
print(f"(3.3): max of N*(int|v|Lam_N F/24 - Y_N')/(m_{{5/2}}^2/rho + m_2^(5/2)) = {worst33:.3f}   (must be bounded above)")
print(f"(3.6): max of |Err|/[(1+m_2) int (z^2+z^(3/2))/(N+z) F] = {worst36:.3f}   (must be bounded)")

M_ok = []
for u in (0.7, 0.9, 0.99):   # Maxwellian with j = P = 1 : Y_N' = 0 must hold for equilibrium
    T = u * (1 - u)
    gz, hw = np.polynomial.hermite_e.hermegauss(24)
    lz, lw = np.polynomial.laguerre.laggauss(16)
    X, Rr = np.meshgrid(u + np.sqrt(T) * gz, np.sqrt(2 * T * lz), indexing="ij")
    W = np.outer(hw / hw.sum(), lw) / u
    xi, r, m = X.ravel(), Rr.ravel(), W.ravel()
    keep = m > 1e-9
    xi, r, m = xi[keep], r[keep], m[keep]
    z = xi**2 + r**2
    dot = xi[:, None, None] * xi[None, :, None] + r[:, None, None] * r[None, :, None] * np.cos(az)
    A = np.broadcast_to(((z[:, None] + z[None, :]) / 2)[..., None], dot.shape)
    w = np.sqrt(np.maximum(2 * A - 2 * dot, 0))
    B = np.sqrt(np.maximum(2 * A + 2 * dot, 0)) / 2 * w
    N = 1.0
    gain = np.zeros(dot.shape)
    for x, wt in zip(gx, gw):
        gain += wt * theta(A + B * x, N)
    J = gain - theta(z, N)[:, None, None] - theta(z, N)[None, :, None]
    dY = ((m[:, None] * m[None, :])[..., None] / naz * w * J).sum() / (2 * m.sum())
    M_ok.append(f"u={u}: Y_1'={dY:+.1e} (loss scale {(m * np.sqrt(z) * lam(z, N)).sum():.2e})")
print("Maxwellians (quadrature error only): " + ";  ".join(M_ok))
