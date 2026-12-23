# Curated by Paata Ivanisvili
"""Independent checks for Section 7.

1. Normalisation: D_{N,k} = lambda_N(k) H_{N,k}/|S^{N-1}| (Lieb's constant) gives equality for phi_0.
2. Lemma 7.1 / (M)_{N,k}, N/k integer, for sums of Gaussian functions (closed form of R_chi, no symmetry), N = 2, 4.
3. Corollary 7.2 for planar sets: N=2, k=1, l=2, A = square, rectangle, two discs, L-shaped set:
   for l=2 int R^2 = int m_chi^2, with m_chi computed from the covariogram (no Fourier transform).
4. (M)_{N,k} in the range N/2<k<N where the paper leaves it open: random search with sums of Gaussian functions (N=2).
"""
import numpy as np
from math import lgamma, pi, exp, log, gamma
from scipy.special import roots_legendre
rng = np.random.default_rng(5)
lam = lambda n, z: exp((n / 2 - z) * log(pi) + lgamma(z / 2) - lgamma((n - z) / 2))
H = lambda N, k: exp(k / 2 * log(pi) + lgamma((N - k) / 2) - lgamma(N - k / 2) + (k / N - 1) * (lgamma(N / 2) - lgamma(N)))
area = lambda N: 2 * pi ** (N / 2) / gamma(N / 2)
D = lambda N, k: lam(N, k) * H(N, k) / area(N)


def phi0_check():
    for N, k in [(1, .5), (2, 1), (2, 1.5), (3, 1), (3, 2), (4, 2), (4, 3), (6, 2)]:
        # hat phi_0(r) = c int t^{(N-k)/2-1} exp(-t-pi^2 r^2/t) dt ; R = int r^{k-1} hat^2 dr; do both integrals by Gauss rules
        a = (2 * N - k) / 2
        x, w = roots_legendre(1200)
        t = np.exp(40 * np.sinh(1.2 * x)); wt = w * 40 * 1.2 * np.cosh(1.2 * x) * t
        c = pi ** (N / 2) / gamma(a)
        r = np.exp(40.0 * np.sinh(1.3 * x) - 1); wr = w * 40 * 1.3 * np.cosh(1.3 * x) * r
        m = c * np.array([(wt * t ** ((N - k) / 2 - 1) * np.exp(np.maximum(-t - pi ** 2 * s * s / t, -700))).sum() for s in r])
        R = (wr * r ** (k - 1) * m ** 2).sum()
        nrm = (area(N) * gamma(N / 2) ** 2 / (2 * gamma(N))) ** (2 / (2 * N / (2 * N - k)))   # ||phi_0||_p^2, int (1+|w|^2)^{-N}
        print(f"1  N={N}, k={k}: R(phi_0)/(D ||phi_0||_p^2) = {R / (D(N, k) * nrm):.9f}")


def gauss_sum(N, k, m, shift=0.7, aniso=0.7):
    """chi = sum c_i exp(-pi (x-a_i)^T Q_i (x-a_i)); returns a function for R_chi(e) and one for chi"""
    c = rng.uniform(0.2, 1, m); a = shift * rng.normal(size=(m, N)); Q = []
    for i in range(m):
        U = np.linalg.qr(rng.normal(size=(N, N)))[0]; Q.append(U @ np.diag(np.exp(aniso * rng.normal(size=N) + rng.normal() * 0.5)) @ U.T)
    Qi = [np.linalg.inv(q) for q in Q]; d = [np.linalg.det(q) ** -0.5 for q in Q]
    from scipy.special import hyp1f1

    def R(e):
        s = 0
        for i in range(m):
            for j in range(m):
                A = pi * (np.einsum('...i,ij,...j->...', e, Qi[i] + Qi[j], e)); b = 2 * pi * (e @ (a[i] - a[j]))
                # int_0^inf r^{k-1} exp(-A r^2) cos(b r) dr = Gamma(k/2)/2 A^{-k/2} 1F1(k/2;1/2;-b^2/(4A))
                s = s + c[i] * c[j] * d[i] * d[j] * gamma(k / 2) / 2 * A ** (-k / 2) * hyp1f1(k / 2, 0.5, -b * b / (4 * A))
        return s

    def chi(x):
        return sum(c[i] * np.exp(-pi * np.einsum('...i,ij,...j->...', x - a[i], Q[i], x - a[i])) for i in range(m))
    return R, chi


def M_ratio_2d(k, m, **kw):
    N = 2; R, chi = gauss_sum(N, k, m, **kw)
    th = 2 * pi * np.arange(256) / 256; e = np.stack([np.cos(th), np.sin(th)], -1)
    left = (R(e) ** (N / k)).mean() ** (k / N)
    g = np.linspace(-9, 9, 361); X = np.stack(np.meshgrid(g, g, indexing='ij'), -1)
    p = 2 * N / (2 * N - k); nrm = ((chi(X) ** p).sum() * (g[1] - g[0]) ** 2) ** (2 / p)
    return left / (D(N, k) * nrm)


def cor72():
    n = 700; g = np.linspace(-2, 2, n); h = g[1] - g[0]; X, Y = np.meshgrid(g, g, indexing='ij')
    sets = {"square": (abs(X) < .5) & (abs(Y) < .5), "rectangle 1:4": (abs(X) < 1) & (abs(Y) < .25),
            "two discs": ((X - .8) ** 2 + Y ** 2 < .16) | ((X + .8) ** 2 + (Y - .3) ** 2 < .16),
            "L-shape": ((abs(X) < .8) & (abs(Y + .6) < .2)) | ((abs(X + .6) < .2) & (abs(Y) < .8)),
            "ellipse 1:3": X ** 2 / 9 * 9 + Y ** 2 * 9 < 1.0, "disc": X ** 2 + Y ** 2 < .6}
    from scipy.ndimage import map_coordinates
    for name, S in sets.items():
        f = S.astype(float); F = np.fft.fft2(f, (2 * n, 2 * n)); cov = np.fft.fftshift(np.fft.ifft2(abs(F) ** 2).real) * h * h
        A = f.sum() * h * h; th = pi * (np.arange(720) + .5) / 720; r = (np.arange(1500) + .5) * (4 / 1500)
        P = np.array([n + np.outer(np.cos(th), r) / h, n + np.outer(np.sin(th), r) / h])
        m = map_coordinates(cov, P, order=1).sum(axis=1) * (4 / 1500)      # k=1, N=2: int a_chi(r theta) r^0 dr
        val = (m ** 2).mean()
        # disc of area A: m = int_0^{2R} a(r) dr = 8R^3/3 ... by scaling from the exact value int_0^2 (2acos(r/2)-r/2 sqrt(4-r^2)) dr = 8/3
        ball = (8 / 3 * (A / pi) ** 1.5) ** 2
        print(f"3  {name:14s}: ratio left/right of (7.5) = {val / ball:.4f}")


if __name__ == "__main__":
    phi0_check()
    for k in (1.0,):
        r = [M_ratio_2d(k, int(rng.integers(1, 5))) for _ in range(300)]
        print(f"2  (M)_(2,{k}): max ratio over 300 Gaussian sums {max(r):.5f} (must be <= 1)")
    for k in (0.8, 0.5, 2 / 3):
        r = [M_ratio_2d(k, int(rng.integers(1, 5))) for _ in range(150)]
        print(f"2  (M)_(2,{k:.3f}): max ratio {max(r):.5f}")
    cor72()
    for k in (1.2, 1.5, 1.8):
        r = [M_ratio_2d(k, int(rng.integers(1, 5))) for _ in range(400)]
        print(f"4  (M)_(2,{k}) (open range): max ratio over 400 Gaussian sums {max(r):.5f}")
