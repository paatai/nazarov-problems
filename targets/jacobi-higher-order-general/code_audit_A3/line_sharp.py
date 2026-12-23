# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md: is the exponent 6 of Theorem F sharp? A = (x - sqrt 2)^6, Omega = {+-pi/4}, m = 3.
# alpha' of Theorem 10(a) of the sheet with frozen r: alpha'_n = 2c cos(pi n/4) - c^3 cos(3 pi n/4); there Lambda_A < infinity for r_n = (n+1)^{-1/6}.
# Printed: Fourier coefficients (period 8) of x - Q(x), x = Gamma(alpha'), divided by c^3, at frequencies where b_A != 0. If one of them has a
# limit != 0, then x - Q(x) contains a wave of size n^{-1/2}, not in l^2, and (ii) of Theorem F fails although Lambda_A < infinity.
import numpy as np
w = np.pi / 4; s = lambda p: np.exp(-1j * p) - np.exp(-3j * p)
def R(order):                                                           # minimal norm, K > number of conditions; real coefficients, R(e^{i phi}) s(phi) = 1 + O(xi^{order+1}) at pi/4
    K = 2 * order + 4; h = 2 * np.pi / 64 * np.arange(64); c = np.array([1 / s(w + 0.3 * np.exp(1j * t)) for t in h]); rows, rhs = [], []
    for o in range(order + 1):
        t = np.mean(c * np.exp(-1j * o * h)) / 0.3 ** o; r = np.array([1j ** o * (float(k) ** o if o else 1.0) * np.exp(1j * k * w) for k in range(K)])
        f = float(np.prod(range(1, o + 1))) if o else 1.0; rows += [(r / f).real, (r / f).imag]; rhs += [t.real, t.imag]
    return np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
def run(c, corr, rho):
    n = np.arange(8); a = 2 * c * np.cos(w * n) - corr * c ** 3 * np.cos(3 * w * n); g = lambda v, k: np.roll(v, k)   # g(v,k)_j = v_{j-k}
    x = np.where(n % 2 == 0, 2 * (np.sqrt((1 - g(a, 3)) * (1 - g(a, 2) ** 2) * (1 + g(a, 1))) - 1), (1 - g(a, 2)) * g(a, 1) - (1 + g(a, 2)) * g(a, 3))
    u = sum(r * np.roll(x, -k) for k, r in enumerate(rho))
    Q = np.where(n % 2 == 0, -g(u, 2) ** 2 - (g(u, 1) + g(u, 3)) ** 2 / 4, -g(u, 2) * (g(u, 1) + g(u, 3)))
    return np.fft.fft(x - Q) / 8
for order in (1, 2, 4):
    rho = R(order)
    for corr in (1, 0):
        for c in (0.02, 0.01):
            F = run(c, corr, rho); print(f"R exact to order {order}, {'corrected' if corr else 'plain    '} wave, c={c}: |hat(x-Q(x))|/c^3 at 0, pi/2, 3pi/4, pi: " + "  ".join(f"{abs(F[k]) / c ** 3:.4f}" for k in (0, 2, 3, 4)))
