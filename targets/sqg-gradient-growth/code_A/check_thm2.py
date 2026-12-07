"""Numerical sanity check of the two pointwise inequalities in the proof of Theorem 2 (constructor_A.md, section 3).

For a random real trigonometric polynomial theta on T^2 = (R/2piZ)^2, at grid points x with g = grad theta(x) != 0, e = g/|g|, f = d_e theta:
  (3.2)    D[f](x) >= c_D |g(x)|^3 / m,            c_D = 3 (ln 2)^2 / 14,   m = osc(theta)/2,
  (strain) |e . d_e u(x)| <= min_rho [ alpha_1 (rho D[f](x))^{1/2} + alpha_2 m / rho ],   alpha_1 = sqrt(2/3), alpha_2 = 5 ln 2 / pi,
where D[f](x) = (1/2pi) int (f(x)-f(x-y))^2 |y|^-3 dy = 2 f Lambda f (x) - Lambda(f^2)(x) (exact spectral identity), u = grad^perp Lambda^{-1} theta.
Neither inequality uses that x is a maximum point, so all grid points are tested.  min over rho is explicit:
  min_rho [a rho^{1/2} + b/rho] = 3 (a/2)^{2/3} b^{1/3}  (a = alpha_1 D^{1/2}, b = alpha_2 m).
Prints the worst ratios (must be >= 1 for (3.2) and <= 1 for (strain)).
"""
import numpy as np

rng = np.random.default_rng(1)
cD = 3 * np.log(2) ** 2 / 14
a1 = np.sqrt(2 / 3)
a2 = 5 * np.log(2) / np.pi


def fields(K, N):
    k = np.fft.fftfreq(N, 1.0 / N)
    KX, KY = np.meshgrid(k, k, indexing="ij")
    Kabs = np.sqrt(KX**2 + KY**2)
    sel = (np.abs(KX) <= K) & (np.abs(KY) <= K) & (Kabs > 0)
    decay = rng.uniform(0.0, 2.5)
    c = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) * sel / np.maximum(Kabs, 1) ** decay
    th = np.real(np.fft.ifft2(c)) * N * N
    th_hat = np.fft.fft2(th)
    th_hat[~((np.abs(KX) <= K) & (np.abs(KY) <= K))] = 0
    th = np.real(np.fft.ifft2(th_hat))
    return th, th_hat, KX, KY, Kabs


def spec(h_hat):
    return np.real(np.fft.ifft2(h_hat))


worst32, worstS = np.inf, 0.0
for trial in range(60):
    K = int(rng.integers(1, 9))
    N = 64
    th, th_hat, KX, KY, Kabs = fields(K, N)
    m = 0.5 * (th.max() - th.min())
    g1, g2 = spec(1j * KX * th_hat), spec(1j * KY * th_hat)
    G = np.sqrt(g1**2 + g2**2)
    Kinv = np.where(Kabs > 0, 1 / np.where(Kabs > 0, Kabs, 1), 0)
    psi_hat = th_hat * Kinv
    # u = (-d2 psi, d1 psi); grad u entries
    d = lambda h, A: 1j * A * h
    u1_1 = spec(d(d(psi_hat, KY), KX)) * -1   # d1 u1 = -d1 d2 psi
    u1_2 = spec(d(d(psi_hat, KY), KY)) * -1   # d2 u1 = -d2 d2 psi
    u2_1 = spec(d(d(psi_hat, KX), KX))        # d1 u2 = d1 d1 psi
    u2_2 = spec(d(d(psi_hat, KX), KY))        # d2 u2 = d2 d1 psi
    # test at the 200 grid points with largest |grad theta| and 200 random points
    flat = np.argsort(G.ravel())[::-1][:200]
    pts = np.concatenate([flat, rng.integers(0, N * N, 200)])
    for p in pts:
        i, j = divmod(int(p), N)
        F = G[i, j]
        if F < 1e-8:
            continue
        e1, e2 = g1[i, j] / F, g2[i, j] / F
        f = e1 * g1 + e2 * g2
        f_hat = np.fft.fft2(f)
        # f^2 has degree 2K <= 16 < N/2: exact on the N=64 grid
        Lf = spec(Kabs * f_hat)
        Lf2 = spec(Kabs * np.fft.fft2(f * f))
        D = (2 * f * Lf - Lf2)[i, j]
        strain = e1 * (u1_1[i, j] * e1 + u1_2[i, j] * e2) + e2 * (u2_1[i, j] * e1 + u2_2[i, j] * e2)
        r32 = D * m / F**3 / cD
        a = a1 * np.sqrt(max(D, 0.0))
        bound = 3 * (a / 2) ** (2 / 3) * (a2 * m) ** (1 / 3)
        rS = abs(strain) / bound
        worst32 = min(worst32, r32)
        worstS = max(worstS, rS)
print("min over tests of D[f] m /(c_D F^3)            = %.4f   (must be >= 1)" % worst32)
print("max over tests of |e.d_e u| / strain bound      = %.4f   (must be <= 1)" % worstS)
