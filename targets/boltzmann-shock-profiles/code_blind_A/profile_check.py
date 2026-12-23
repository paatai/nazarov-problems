# Curated by Paata Ivanisvili
# Finite velocity BGK system in the setting of Theorem 2 (evidence only; the proofs are in blind_reconstruction_A.md).
# Velocities xi_k (symmetric grid, xi_k != 0) times a radial grid for |v'| (d >= 2), weights w_k, phi = (1, xi, |v|^2), M = w exp(alpha.phi) with exact
# discrete moments.  The stationary problem xi f' = M[f]-f is solved by relaxation in time with implicit upwind transport and inflow data M_-, M_+.
# Checked: constancy of the fluxes, monotonicity of the entropy flux H(x), and the bounds (c): rho >= j/a, T_xi = u(a-u), T <= a^2/4.
import numpy as np, sys
def grid(d, Xi, n, m):
    h = 2 * Xi / n; xi = -Xi + h * (np.arange(n) + .5)
    if d == 1: return xi, np.zeros(n), np.full(n, h)
    s = Xi * (np.arange(m) + .5) / m; ws = s**(d - 2) * Xi / m * {2: 2., 3: 2 * np.pi}[d]
    X, S = np.meshgrid(xi, s, indexing="ij"); W = h * np.broadcast_to(ws, X.shape); return X.ravel(), S.ravel()**2, W.ravel()
def alpha_of(W, phi, w, a0):                       # Newton for sum w exp(a.phi) phi = W, vectorised in x
    a = a0.copy()
    for _ in range(60):
        E = w * np.exp(a @ phi.T); r = E @ phi - W; Hs = np.einsum("xk,ki,kj->xij", E, phi, phi); da = np.linalg.solve(Hs, r[..., None])[..., 0]
        st = np.minimum(1, 1 / (1e-300 + np.max(np.abs(da), axis=1)))[:, None]; a -= st * da
        if np.max(np.abs(r)) < 1e-12: break
    return a
def run(d, mach, nx=400, L=30., n=60, m=16, steps=6000):
    T1 = 1.; u1 = mach * np.sqrt((d + 2) / d * T1); r1 = 1.; a = u1 + T1 / u1; b = u1**2 + (d + 2) * T1; u2 = b / ((d + 1) * u1); T2 = u2 * (a - u2); r2 = r1 * u1 / u2
    Xi = max(u1 + 4.5, u2 + 5 * np.sqrt(T2)); xi, s2, w = grid(d, Xi, n, m); phi = np.stack([np.ones_like(xi), xi, xi**2 + s2], 1)
    A = lambda r, u, T: np.array([np.log(r / (2 * np.pi * T)**(d / 2)) - u * u / (2 * T), u / T, -1 / (2 * T)])
    def fluxJ(al): return (w * xi * np.exp(phi @ al)) @ phi
    a1 = A(r1, u1, T1); J = fluxJ(a1); a2 = A(r2, u2, T2)
    for _ in range(50):                            # exact second discrete Maxwellian with the same discrete flux
        E = w * np.exp(phi @ a2); r = (E * xi) @ phi - J; a2 = a2 - np.linalg.solve((phi.T * (E * xi)) @ phi, r)
    dx = 2 * L / nx; x = -L + dx * (np.arange(nx) + .5); th = 1 / (1 + np.exp(-x)); al = a1 * (1 - th)[:, None] + a2 * th[:, None]
    F1, F2 = w * np.exp(phi @ a1), w * np.exp(phi @ a2); f = F1 * (1 - th)[:, None] + F2 * th[:, None]; dt = .5; pos = xi > 0
    for it in range(steps):
        M = w * np.exp(al @ phi.T); g = f + dt * M; c = dt * np.abs(xi) / dx; new = np.empty_like(f); den = 1 + dt + c
        prev = F1[pos]
        for i in range(nx): prev = (g[i, pos] + c[pos] * prev) / den[pos]; new[i, pos] = prev
        prev = F2[~pos]
        for i in range(nx - 1, -1, -1): prev = (g[i, ~pos] + c[~pos] * prev) / den[~pos]; new[i, ~pos] = prev
        res = np.max(np.abs(new - f)); f = new; al = alpha_of(f @ phi, phi, w, al)
        if res < 1e-10: break
    rho = f.sum(1); j = J[0]; p = J[1]; aa = p / j; u = (f @ xi) / rho; Txi = (f @ xi**2) / rho - u * u; T = ((f @ (xi**2 + s2)) / rho - u * u) / d
    mom = lambda F: (F.sum(), (F @ xi) / F.sum()); r2, ud = mom(F2); T2 = ((F2 @ (xi**2 + s2)) / r2 - ud**2) / d; rm, um = mom(F1); T1 = ((F1 @ (xi**2 + s2)) / rm - um**2) / d; a = aa   # discrete end states
    flux = lambda q: np.array([(f[i, pos] * q[pos]).sum() + (f[i + 1, ~pos] * q[~pos]).sum() for i in range(nx - 1)])   # upwind numerical flux
    fl = [flux(xi), flux(xi**2), flux(xi * (xi**2 + s2))]; H = flux(np.ones_like(xi)) * 0
    e = f * np.log(f / w); H = np.array([(e[i, pos] * xi[pos]).sum() + (e[i + 1, ~pos] * xi[~pos]).sum() for i in range(nx - 1)])
    print("d=%d Mach %.1f: steps %d, residual %.0e, flux variation %.0e, max increase of H %.0e, H: %.3f -> %.3f" % (d, mach, it + 1, res, max(np.ptp(q) / abs(q.mean()) for q in fl), max(0, np.max(np.diff(H))), H[0], H[-1]))
    print("      min rho a/j = %.4f, max |T_xi-u(a-u)| = %.0e, max T/(a^2/4) = %.4f, T_+/(a^2/4) = %.4f, min T/T_- = %.4f, max rho/rho_+ = %.4f" % ((rho * aa / j).min(), np.max(np.abs(Txi - u * (aa - u))), T.max() / (aa * aa / 4), T2 / (a * a / 4), T.min() / T1, rho.max() / r2), flush=True)
if __name__ == "__main__":
    sel = sys.argv[1] if len(sys.argv) > 1 else "1"
    if sel == "1": [run(1, ma) for ma in (1.5, 3.)]
    else: [run(3, ma, nx=160, L=12., n=36, m=9, steps=1500) for ma in (1.5, 3.)]
