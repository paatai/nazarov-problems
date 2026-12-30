# Curated by Paata Ivanisvili
# N213, text P: numerical check of the relation between E(z) and the Wehrl entropy (n = 1), and of the bound  s^2 (S_ss + S_tt) <= 1/2  for the Wehrl entropy S(s + i t).
# Husimi density of R for the coherent states of complex width z = s + i t:  Q(a,k) = |<g_{z,a,k}, R>|^2/(2 pi),  |g|^2 normal with variance s|...|; here it is computed directly
# from the definition  Rz(y + i h) = (4 pi z)^{-1/2} int R(x) exp(-(y + i h - x)^2/(4 z)) dx,  rho = |Rz|^2 exp(-h^2/(2 s))/sqrt(2 pi s),  a = y + (t/s) h,  k = -h/(2 s).
import numpy as np
x = np.linspace(-14, 14, 1401); dx = x[1] - x[0]
def her(c):
    H = [np.exp(-x**2 / 2), 2 * x * np.exp(-x**2 / 2)]
    for k in range(1, len(c)): H.append(2 * x * H[k] - 2 * k * H[k - 1])
    R = sum(ck * Hk for ck, Hk in zip(c, H)); return R / np.sqrt((abs(R)**2).sum() * dx)
def EE(R, s, t, ny=321, nh=241):
    z = s + 1j * t; Y = 7 * np.sqrt(1 + abs(z)**2) + 3; hm = 9 * np.sqrt(s + s**2) + 2; y = np.linspace(-Y, Y, ny); h = np.linspace(-hm, hm, nh)
    A = np.exp(-(y[:, None] - x[None, :])**2 / (4 * z)) * R[None, :]                                   # y, x
    B = np.exp(-1j * h[:, None] * (-x[None, :]) / (2 * z))                                               # h, x
    V = (A @ B.T) * dx * np.exp(-1j * y[:, None] * h[None, :] / (2 * z) + h[None, :]**2 / (4 * z)) / np.sqrt(4 * np.pi * z)
    rho = abs(V)**2 * np.exp(-h[None, :]**2 / (2 * s)) / np.sqrt(2 * np.pi * s); w = (y[1] - y[0]) * (h[1] - h[0]); m = rho.sum() * w
    ent = -(rho * np.log(rho + 1e-300)).sum() * w; return m, ent - .5 * np.log(2 * np.pi * np.e * s), ent - np.log(2 * s)   # mass, E(z), Wehrl entropy in (a,k)
if __name__ == "__main__":
    R0 = her([1.]); print("Gaussian, |R|^2 = N(0,1/2): mass, E, Wehrl - log(2 pi) at z = 1/2:", [round(float(v), 6) for v in EE(R0, .5, 0.)[:2]], round(float(EE(R0, .5, 0.)[2] - np.log(2 * np.pi)), 6), "(Wehrl-Lieb minimum: 1)")
    rng = np.random.default_rng(1)
    for name, R in [("Gaussian", R0), ("h_1", her([0, 1.])), ("h_2", her([0, 0, 1.])), ("random", her(rng.normal(size=4) + 1j * rng.normal(size=4)))]:
        for s, t in [(.5, 0.), (1., .7), (.4, -.5)]:
            e = .04; S = lambda a, b: EE(R, a, b)[2]; L = (S(s + e, t) + S(s - e, t) + S(s, t + e) + S(s, t - e) - 4 * S(s, t)) / e**2; print(f"{name:9s} z={s}+{t}i  mass {EE(R, s, t)[0]:.6f}  s^2*Laplacian of the Wehrl entropy = {s * s * L:.4f}  (bound 0.5, equality for Gaussians)")
