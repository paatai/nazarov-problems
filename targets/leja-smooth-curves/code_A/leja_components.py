# Curated by Paata Ivanisvili
# Numerical evidence (not used in any proof): Leja sequences on a C^infty arc and on a union of a
# curve and an arc. The capacity is computed by solving the equilibrium equation
#   int log|z(x)-z(y)| p(y) dy/(2 pi) = gamma = log cap,  int p dy/(2 pi) = 1  (per component weights),
# with the singular part log|e(x)-e(y)| (and log|e(x)-e(-y)| on arcs) treated exactly in Fourier space.
# Prints max_{m<=n} M_m, M_m = max_K log|w_m| - m*gamma, against log n.
import sys
import numpy as np

def s_matrix(n, arc):
    # matrix of f -> int s(x,y) f(y) dy/(2 pi) on the grid 2 pi j/n (trigonometric interpolation)
    th = 2 * np.pi * np.arange(n) / n
    l = np.fft.fftfreq(n, 1 / n)
    with np.errstate(divide="ignore"):
        mult = np.where(l == 0, 0.0, -0.5 / np.abs(np.where(l == 0, 1, l)))
    if arc:
        mult = 2 * mult  # on even functions, log|e(x)-e(-y)| acts like log|e(x)-e(y)|
    F = np.exp(-1j * np.outer(l, th))
    Finv = np.exp(1j * np.outer(th, l)) / n
    return th, (Finv @ (mult[:, None] * F)).real

def smooth_part(z1, th1, z2, th2, same, arc):
    D = np.abs(z1[:, None] - z2[None, :])
    if not same:
        return np.log(D)
    e1, e2 = np.exp(1j * th1), np.exp(1j * th2)
    S = np.abs(e1[:, None] - e2[None, :])
    if arc:
        S = S * np.abs(e1[:, None] - np.conj(e2)[None, :])
    n = len(th1)
    out = np.empty((n, n))
    mask = S > 1e-12
    out[mask] = np.log(D[mask] / S[mask])
    # diagonal / antidiagonal: average of neighbouring values in the row (smooth function)
    for i, j in zip(*np.where(~mask)):
        out[i, j] = 0.5 * (out[i, (j + 1) % n] + out[i, j - 1]) if mask[i, j - 1] and mask[i, (j + 1) % n] else np.nan
    bad = np.isnan(out)
    if bad.any():
        for i, j in zip(*np.where(bad)):
            out[i, j] = np.nanmean([out[i, (j + 2) % n], out[i, j - 2]])
    return out

def capacity(comps, n=256):
    data = []
    for zf, arc in comps:
        th, S = s_matrix(n, arc)
        data.append((th, zf(th), S, arc))
    N = len(comps)
    A = np.zeros((N * n + 1, N * n + 1)); rhs = np.zeros(N * n + 1)
    for a in range(N):
        for b in range(N):
            tha, za, Sa, arc = data[a]; thb, zb, _, _ = data[b]
            M = smooth_part(za, tha, zb, thb, a == b, arc) / n
            if a == b:
                M = M + Sa
            A[a * n:(a + 1) * n, b * n:(b + 1) * n] = M
    A[:-1, -1] = -1.0
    A[-1, :-1] = 1.0 / n
    rhs[-1] = 1.0
    if any(arc for _, arc in comps):
        # restrict arc components to even densities: symmetrize the unknown (least squares)
        pass
    sol = np.linalg.lstsq(A, rhs, rcond=None)[0]
    return sol[-1]

def leja(comps, gamma, nmax, G):
    ths = [2 * np.pi * np.arange(G) / G for _ in comps]
    Z = np.concatenate([zf(t) for (zf, _), t in zip(comps, ths)])
    U = np.zeros(Z.size); M = np.zeros(nmax)
    for m in range(nmax):
        i = 0 if m == 0 else int(np.argmax(U))
        M[m] = 0.0 if m == 0 else U[i] - m * gamma
        U += np.log(np.abs(Z - Z[i]) + 1e-300)
    return M

if __name__ == "__main__":
    nmax = int(sys.argv[1]); G = int(sys.argv[2])
    parab = lambda t: np.cos(t) + 0.4j * np.cos(t) ** 2          # C^infty arc (parabola piece)
    ell = lambda t: 3.0 + 0.8 * np.exp(1j * t) + 0.3 * np.exp(-1j * t)
    seg = lambda t: 2 * np.cos(t)
    tests = [("segment [-2,2] (cap 1)", [(seg, True)]), ("parabola arc", [(parab, True)]),
             ("parabola arc + ellipse", [(parab, True), (ell, False)])]
    for name, comps in tests:
        g128, g256 = capacity(comps, 128), capacity(comps, 256)
        M = leja(comps, g256, nmax, G)
        ks = [2 ** p for p in range(4, 20) if 2 ** p <= nmax]
        print(f"{name}: log cap = {g256:.10f} (n=128: {g128:.10f})")
        print("   " + "; ".join(f"n={k}: maxM={M[:k].max():.3f} ratio={M[:k].max() / np.log(k):.3f}" for k in ks))
        sys.stdout.flush()
