"""Independent checks for the hostile audit of constructor_A (sqg-gradient-growth).

Single-threaded numpy/mpmath. Convention: theta_t + u.grad theta + Lambda theta = 0,
u = grad^perp Lambda^{-1} theta = (-d2 Lambda^{-1} theta, d1 Lambda^{-1} theta), on [0,2pi)^2.

Checks:
 (1) constants of Theorem 2 (c_D, alpha_1, alpha_2, m_0) and the radial integrals, by quadrature;
 (2) Theorem 3: Q, B and the t=0+ log-rate at all grid maximisers of |grad theta_0|, computed spectrally
     from the evolution equation (no use of the separable formulas);
 (3) the separable threshold M_1(c) for f = sin x + c cos 2x (formula and its minimum);
 (4) Theorem 2 pointwise inequalities on random trigonometric polynomials (D lower bound, strain bound).
"""
import numpy as np
import mpmath as mp


def constants():
    ln2 = mp.log(2)
    cD = 3 * ln2**2 / 14
    a1 = mp.sqrt(mp.mpf(2) / 3)
    a2 = 5 * ln2 / mp.pi
    m0 = (cD / (8 * a1 * mp.sqrt(a2))) ** (mp.mpf(2) / 3)
    # radial integrals with R = 1: int psi_R = 2 pi ln2, ||grad psi_R||_1 = 7 pi / 6
    chi = lambda r: 1 if r <= 1 else (2 - r if r <= 2 else 0)
    int_psi = 2 * mp.pi * (mp.quad(lambda r: (r - 1) / r**2, [1, 2]) + mp.quad(lambda r: 1 / r**2, [2, mp.inf]))
    dphi = lambda r: (3 / r**4 - 2 / r**3) if r < 2 else -3 / r**4
    grad_l1 = 2 * mp.pi * mp.quad(lambda r: abs(dphi(r)) * r, [1, 1.5, 2, mp.inf])
    # alpha_1: int kappa^2 chi^2 |y|^3 = pi * int_0^inf chi(r)^2 dr (rho = 1)
    k2 = mp.pi * (1 + mp.quad(lambda r: (2 - r) ** 2, [1, 2]))
    a1_check = mp.sqrt(2 * mp.pi * k2) / (2 * mp.pi)  # (1/2pi) sqrt(2pi D * k2 rho) / sqrt(D rho)
    # far part: 6 int_1^inf (1-chi)/r^2 dr + 4 int_1^2 dr/r
    far = 6 * (mp.quad(lambda r: (r - 1) / r**2, [1, 2]) + mp.quad(lambda r: 1 / r**2, [2, mp.inf])) + 4 * mp.log(2)
    a2_check = far / (2 * mp.pi)
    # optimisation in R: max_R (2 pi ln2 F^2 / R - (7 pi/3) F m / R^2) / (2 pi) with F = m = 1
    a, b = 2 * mp.pi * ln2, 7 * mp.pi / 3
    cD_check = (a**2 / (4 * b)) / (2 * mp.pi)
    print("Theorem 2 constants:")
    print(f"  c_D = {mp.nstr(cD, 12)}  (check via optimisation: {mp.nstr(cD_check, 12)})")
    print(f"  int psi_1 = {mp.nstr(int_psi, 12)}  vs 2 pi ln2 = {mp.nstr(2*mp.pi*ln2, 12)}")
    print(f"  ||grad psi_1||_1 = {mp.nstr(grad_l1, 12)}  vs 7pi/6 = {mp.nstr(7*mp.pi/6, 12)}")
    print(f"  alpha_1 = {mp.nstr(a1, 12)}  (check {mp.nstr(a1_check, 12)})")
    print(f"  alpha_2 = {mp.nstr(a2, 12)}  (check {mp.nstr(a2_check, 12)})")
    print(f"  m_0 = {mp.nstr(m0, 12)}")


def wavenumbers(N):
    k = np.fft.fftfreq(N, d=1.0 / N)
    k1, k2 = np.meshgrid(k, k, indexing="ij")
    kk = np.sqrt(k1**2 + k2**2)
    return k1, k2, kk


def spectral_fields(theta):
    N = theta.shape[0]
    k1, k2, kk = wavenumbers(N)
    th = np.fft.fft2(theta)
    inv = np.zeros_like(kk)
    inv[kk > 0] = 1.0 / kk[kk > 0]
    ifft = lambda a: np.real(np.fft.ifft2(a))
    g1, g2 = ifft(1j * k1 * th), ifft(1j * k2 * th)
    # u = (-d2 Lambda^{-1} theta, d1 Lambda^{-1} theta)
    uh1, uh2 = -1j * k2 * inv * th, 1j * k1 * inv * th
    du = {(i, j): ifft(1j * (k1 if j == 0 else k2) * (uh1 if i == 0 else uh2)) for i in range(2) for j in range(2)}
    Lg1, Lg2 = ifft(kk * 1j * k1 * th), ifft(kk * 1j * k2 * th)
    return g1, g2, du, Lg1, Lg2


def theorem3_rate(M, N=384):
    x = 2 * np.pi * np.arange(N) / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    f = lambda s: np.sin(s) + 0.25 * np.cos(2 * s)
    theta0 = 0.5 * M * (f(X1) - f(X2))
    g1, g2, du, Lg1, Lg2 = spectral_fields(theta0)
    G2 = g1**2 + g2**2
    # d/dt (1/2)|g|^2 = -sum_jk g_k d_k u_j g_j - g.Lambda g   (at points where grad|g|^2 = 0)
    stretch = -(g1 * (du[0, 0] * g1 + du[1, 0] * g2) + g2 * (du[0, 1] * g1 + du[1, 1] * g2))
    diss = -(g1 * Lg1 + g2 * Lg2)
    rate = (stretch + diss) / G2  # = d/dt log|g| at critical points of |g|^2
    gmax = G2.max()
    idx = np.argwhere(G2 >= gmax * (1 - 1e-12))
    pts = [(x[i] / np.pi, x[j] / np.pi, rate[i, j]) for i, j in idx]
    return np.sqrt(gmax), pts, theta0


def separable_threshold():
    cs = np.linspace(0.05, 0.6, 5501)
    out = []
    for c in cs:
        s = (1 - np.sqrt(1 + 128 * c * c)) / (16 * c)
        # osc f for f = s + c(1-2 s^2), s in [-1,1]
        ss = np.linspace(-1, 1, 200001)
        fv = ss + c * (1 - 2 * ss**2)
        osc = fv.max() - fv.min()
        # check the global max of f'^2 = (1-s^2)(1-4cs)^2 is at s_*
        h = (1 - ss**2) * (1 - 4 * c * ss) ** 2
        hs = (1 - s**2) * (1 - 4 * c * s) ** 2
        ok = hs >= h.max() * (1 - 1e-9)
        Q = -s - 2 * c * (1 - 2 * s * s)  # = -|d| f(xi)
        B = (1 - 8 * c * s) / (1 - 4 * c * s)
        out.append((c, osc * B / Q, ok, Q, -s / 2))
    out = np.array(out, dtype=float)
    i = np.argmin(out[:, 1])
    j = np.argmin(abs(out[:, 0] - 0.25))
    print("Separable threshold M_1(c) for f = sin x + c cos 2x:")
    print(f"  M_1(1/4) = {out[j,1]:.6f} (32/3 = {32/3:.6f}); Q(1/4) = {out[j,3]:.6f} = -s*/2 = {out[j,4]:.6f}")
    print(f"  min over c in [0.05,0.6]: M_1 = {out[i,1]:.4f} at c = {out[i,0]:.4f}; global-max check ok: {bool(out[i,2])}")


def D_and_strain_random(nsamp=40, K=6, N=64, seed=1):
    rng = np.random.default_rng(seed)
    cD = 3 * np.log(2) ** 2 / 14
    a1, a2 = np.sqrt(2 / 3), 5 * np.log(2) / np.pi
    k1, k2, kk = wavenumbers(N)
    inv = np.zeros_like(kk)
    inv[kk > 0] = 1 / kk[kk > 0]
    ifft = lambda a: np.real(np.fft.ifft2(a))
    worstD, worstS = np.inf, 0.0
    for n in range(nsamp):
        slope = rng.uniform(0, 3)
        th = np.zeros((N, N), complex)
        mask = (np.abs(k1) <= K) & (np.abs(k2) <= K) & (kk > 0)
        th[mask] = (rng.normal(size=mask.sum()) + 1j * rng.normal(size=mask.sum())) / kk[mask] ** slope
        theta = ifft(th)
        th = np.fft.fft2(theta)  # hermitian-symmetrised
        g1, g2 = ifft(1j * k1 * th), ifft(1j * k2 * th)
        G = np.sqrt(g1**2 + g2**2)
        i, j = np.unravel_index(np.argmax(G), G.shape)
        F = G[i, j]
        e = np.array([g1[i, j], g2[i, j]]) / F
        m = 0.5 * (theta.max() - theta.min())
        fh = 1j * (e[0] * k1 + e[1] * k2) * th  # f = d_e theta
        fx = ifft(fh)
        Lf = ifft(kk * fh)
        Lf2 = ifft(kk * np.fft.fft2(fx**2))  # f^2 has degree <= 2K*... ; N=64 > 4K+... avoids aliasing for K=6 (deg f^2 <= 12 per coord)
        D = 2 * fx[i, j] * Lf[i, j] - Lf2[i, j]  # D[f](x0) = 2 f Lambda f - Lambda f^2
        worstD = min(worstD, D * m / (cD * F**3))
        # e . d_e u = -e^perp . (R1 f, R2 f), R_j = i k_j / |k|
        R1f, R2f = ifft(1j * k1 * inv * fh), ifft(1j * k2 * inv * fh)
        S = -(-e[1] * R1f[i, j] + e[0] * R2f[i, j])
        rho = np.sqrt(a2 * m) / (a1 * F)
        bound = a1 * np.sqrt(rho * D) + a2 * m / rho
        worstS = max(worstS, abs(S) / bound)
    print(f"Theorem 2 inequalities on {nsamp} random trig. polynomials (degree <= {K}):")
    print(f"  min D[f](x0) m/(c_D F^3) = {worstD:.3f} (must be >= 1)")
    print(f"  max |e.d_e u(x0)| / (alpha_1 (rho D)^(1/2) + alpha_2 m/rho) = {worstS:.3f} (must be <= 1)")


if __name__ == "__main__":
    mp.mp.dps = 30
    constants()
    print()
    for M in [8, 32 / 3, 12, 16, 32]:
        F, pts, _ = theorem3_rate(M)
        rates = ", ".join(f"({a:.4f}pi,{b:.4f}pi): {r:+.10f}" for a, b, r in pts)
        print(f"Theorem 3, M = {M:.4f}: ||grad theta_0|| = {F:.10f} (exact {M/2*np.sqrt(27/8):.10f}); rates at maximisers: {rates}; "
              f"formula M/8-4/3 = {M/8-4/3:+.10f}")
    print()
    separable_threshold()
    print()
    D_and_strain_random()
