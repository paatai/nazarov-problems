# Curated by Paata Ivanisvili
# Numerical checks for blind_reconstruction_A.md (evidence only; no proof uses them).
# (1) exact identity Theta_zz = f psi_z, Delta Theta = 0 for psi = Re(1/F), Theta = -Im(phi^{-1})/(2M), 2f = F/phi', b = -i M g
# (2) duality: Re int V_zbar Theta_zz = (1/4) int Re(V_z) Delta Theta for compactly supported real Theta
# (3) structure lemma: Bloch norm of g and mean of cos T for the walk gamma_j = gamma_{j-1} + sigma q(gamma_{j-1}) e^{i N_j x}
import numpy as np
rng = np.random.default_rng(1)

# (1) finite differences in the physical variable z = phi(w); phi' = exp(b)
M = 7.0
co = [(1, 0.10 + 0.05j), (3, -0.04 + 0.06j), (8, 0.03 - 0.02j)]
g = lambda w: sum(c * np.exp(1j * k * w) for k, c in co)
gp = lambda w: sum(1j * k * c * np.exp(1j * k * w) for k, c in co)
b = lambda w: -1j * M * g(w)
xg, wg = np.polynomial.legendre.leggauss(60)
def phi(w, w0=2j):
    t = (xg + 1) / 2
    return w0 + (w - w0) * np.sum(wg / 2 * np.exp(b(w0 + (w - w0) * t)))
def inv(z, w):
    for _ in range(40):
        w = w - (phi(w) - z) / np.exp(b(w))
    return w
F0 = 1.3 * np.exp(0.6j)
F = lambda w: F0 * np.exp(g(w))
psi = lambda w: (1 / F(w)).real
The = lambda w: -w.imag / (2 * M)
err = 0
for _ in range(6):
    w = rng.uniform(0, 6) + 1j * rng.uniform(0.4, 1.2); z = phi(w); h = 2e-3 * abs(np.exp(b(w)))
    P = {(i, j): inv(z + h * (i + 1j * j), w) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    T = {k: The(v) for k, v in P.items()}; S = {k: psi(v) for k, v in P.items()}
    Txx = (T[1, 0] - 2 * T[0, 0] + T[-1, 0]) / h**2; Tyy = (T[0, 1] - 2 * T[0, 0] + T[0, -1]) / h**2
    Txy = (T[1, 1] - T[1, -1] - T[-1, 1] + T[-1, -1]) / (4 * h * h)
    Tzz = (Txx - Tyy - 2j * Txy) / 4; Sz = ((S[1, 0] - S[-1, 0]) - 1j * (S[0, 1] - S[0, -1])) / (4 * h)
    f = F(w) / (2 * np.exp(b(w)))
    err = max(err, abs(Tzz - f * Sz) / abs(Tzz), abs(Txx + Tyy) / abs(Tzz))
print('(1) max relative error of Theta_zz = f psi_z and of Delta Theta = 0: %.1e' % err)

# (2) duality on a grid (spectral derivatives, periodic box, functions with small support)
n = 256; s = np.linspace(-np.pi, np.pi, n, endpoint=False); X, Y = np.meshgrid(s, s, indexing='ij'); K = np.fft.fftfreq(n, 1 / n)
KX, KY = np.meshgrid(K, K, indexing='ij'); d = lambda f, k: np.fft.ifft2(1j * k * np.fft.fft2(f))
B = np.exp(-6 * (X**2 + Y**2)); Th = B * (X + 0.3 * Y * X + np.sin(2 * Y)); V = B * (np.cos(X - Y) + 1j * X * Y) + 0.2j * B * Y
dz = lambda f: (d(f, KX) - 1j * d(f, KY)) / 2; dzb = lambda f: (d(f, KX) + 1j * d(f, KY)) / 2
A1 = np.sum(dzb(V) * dz(dz(Th))).real; A2 = np.sum(dz(V).real * (4 * dz(dzb(Th))).real) / 4
print('(2) duality defect: %.1e (size %.1e)' % (abs(A1 - A2), abs(A1)))

# (3) structure lemma, moderate parameters
def walk(sig, steps, ratio, th0=np.pi / 4, C1=3.0, e=0.02):
    n = 2**21; x = 2 * np.pi * np.arange(n) / n; gam = np.zeros(n, complex); N = 4
    dist = lambda w: np.minimum(C1 - w.real, np.pi / 2 - e - np.abs(th0 + w.imag)); used = 0
    for _ in range(steps):
        gam = gam + sig * np.clip(dist(gam), 0, 1) * np.exp(1j * N * x); N = int(N * ratio); used += 1
        if N > n / 16: break
    c = np.fft.fft(gam) / n; k = np.fft.fftfreq(n, 1 / n); neg = np.abs(c[k < 0]).sum(); cc = np.where(k > 0, c, 0); bl = 0
    for y in np.geomspace(1e-5, 3, 60):
        bl = max(bl, y * np.abs(np.fft.ifft(1j * k * cc * np.exp(-np.maximum(k, 0) * y)) * n).max())
    T = th0 + gam.imag
    return used, bl, np.cos(T).mean(), gam.real.max(), abs(gam.mean()), neg
for sig, r in ((0.9, 5), (0.6, 4), (0.4, 3)):
    print('(3) sigma=%.1f: steps %d, sup y|g\'| = %.3f, mean cos T = %.3f (start %.3f), max Re g = %.2f, |mean| = %.1e, negative frequencies %.1e' % ((sig,) + (lambda t: (t[0], t[1], t[2], np.cos(np.pi / 4), t[3], t[4], t[5]))(walk(sig, 40, r))))
