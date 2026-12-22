# Curated by Paata Ivanisvili
# Sanity checks (evidence only) for constructor_A2.md.
import numpy as np
rng = np.random.default_rng(5)
th = np.linspace(0, 2 * np.pi, 4001)[:-1]; h = th[1] - th[0]
b = np.exp(1j * th) * (1 + .2 * np.cos(3 * th)); db = np.gradient(np.concatenate([b[-2:], b, b[:2]]), h)[2:-2]
db = np.fft.ifft(1j * np.fft.fftfreq(len(b), 1 / len(b)) * np.fft.fft(b))      # spectral derivative
I = lambda F: np.sum(F * db) * h
# (1) d I_j / d zeta = j dI_{j-1}/dt - (j/t) I_{j-1} for arbitrary single valued C, g on the curve b
a = [.2 + .1j, -.3j, .1 - .2j]; m = [1.0, .7, .4]
C = sum(x / (b - p) for x, p in zip(m, a)); Cp = -sum(x / (b - p) ** 2 for x, p in zip(m, a))
g = sum(x / (b - p) ** 2 for x, p in zip([.3, 1j, -.2], a)) + b ** 2; gp = -2 * sum(x / (b - p) ** 3 for x, p in zip([.3, 1j, -.2], a)) + 2 * b
J = lambda j, z, t: I((g + z * C) ** j * np.exp(t * C) * (gp + z * Cp))
w = 0
for _ in range(20):
    j = int(rng.integers(1, 5)); z = complex(*rng.normal(size=2)); t = complex(*rng.normal(size=2)) * .5; e = 1e-5
    lhs = (J(j, z + e, t) - J(j, z - e, t)) / (2 * e); rhs = j * (J(j - 1, z, t + e) - J(j - 1, z, t - e)) / (2 * e) - j / t * J(j - 1, z, t)
    w = max(w, abs(lhs - rhs) / max(abs(lhs), abs(rhs), 1e-12))
print("(1) derivative of I_j in zeta, relative error: %.1e" % w)
# (2) disc |z|<R, area measure, gamma = 0: g' = -u - conj(z) C' equals d/dz(-C^2/(2 pi)); moments of (C, g) vanish
R = .6; z0 = 1.3 * np.exp(1j * .7)
r = np.linspace(0, R, 801); r = (r[1:] + r[:-1]) / 2; ph = np.linspace(0, 2 * np.pi, 801)[:-1]; W = (r[:, None] * np.exp(1j * ph)).ravel(); dA = np.repeat(r, 800) * (R / 800) * (2 * np.pi / 800)
u = np.sum(np.conj(z0 - W) / (z0 - W) ** 2 * dA); Cz = np.pi * R ** 2 / z0; Czp = -np.pi * R ** 2 / z0 ** 2
print("(2) disc: g' error %.1e" % abs((-u - np.conj(z0) * Czp) - (-Cz * Czp / np.pi)))
zz = 1.5 * b; dz = 1.5 * db; C = np.pi * R ** 2 / zz; Cp = -np.pi * R ** 2 / zz ** 2; g = -C ** 2 / (2 * np.pi)
print("    moments int C^i g^j dC: %.1e" % max(abs(np.sum(C ** i * g ** j * Cp * dz) * h) for i in range(4) for j in range(4)))
# (3) exact identity int Phi_s dPhi_t = -kappa(s,t) int z dPhi_{s+t}: test on a measure that satisfies the law with gamma = pi cot(pi t) - 1/t:
# equal point masses at the integers (all closed curves around one point; one period cell), C = pi cot(pi z), u = pi cot(pi z) - 2 pi^2 i y / sin^2(pi z)
z = .3 * np.exp(1j * th) * (1 + .1 * np.cos(2 * th)); dz = np.fft.ifft(1j * np.fft.fftfreq(len(z), 1 / len(z)) * np.fft.fft(z))
C = np.pi / np.tan(np.pi * z); Cp = -(np.pi / np.sin(np.pi * z)) ** 2; u = C + 2j * z.imag * Cp; gp = -u - np.conj(z) * Cp
gam = lambda t: np.pi / np.tan(np.pi * t) - 1 / t
def prim(F):
    G = np.fft.fft(F * dz); k = np.fft.fftfreq(len(z), 1 / len(z)); c0 = G[0] / len(z); G[0] = 0; k[0] = 1
    return np.fft.ifft(G / (1j * k)), c0
def dP(s, zeta): return s * np.exp(s * C) * (gp + gam(s) + zeta * Cp)
worst = 0; per = 0
# For point masses the cells do not shrink, so the identity is only expected up to a constant in zeta: test its zeta-dependence.
for _ in range(20):
    s, t, ze, ze2 = [complex(*rng.normal(size=2)) * .15 for _ in range(4)]
    N = s + t; kap = (s - t) * gam(N) + t * gam(t) - s * gam(s); val = []
    for x in (ze, ze2):
        Ps, c0 = prim(dP(s, x)); per = max(per, abs(c0) * 2 * np.pi)
        val.append((np.sum(Ps * dP(t, x) * dz) * h, -kap * np.sum(z * dP(N, x) * dz) * h))
    lhs, rhs = val[0][0] - val[1][0], val[0][1] - val[1][1]
    worst = max(worst, abs(lhs - rhs) / max(abs(lhs), abs(rhs)))
print("(3) integers: periods of the law %.1e; zeta-dependence of the bilinear identity, relative error %.1e" % (per, worst))
