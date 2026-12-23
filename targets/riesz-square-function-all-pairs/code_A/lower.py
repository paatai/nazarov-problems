# Curated by Paata Ivanisvili
# Check: for 3<s<=5 (2<H<=3) and kappa=(d-2s+2)/d,
#   E(0,H) + kappa[E(0,1)+E(1,H-1)+E(H-1,0)] = Z * Im(conj(G_0) G_{H-1}),
#   Z = c(H)/4 * [ (1+kappa) X + 2 (s-2)^2 (d-s+1)/d ],  X = l(l+d-2)+tau^2.
import numpy as np, mpmath as mp
mp.mp.dps = 30
def G(u, l, tau, d):
    x = mp.mpf(l - 1) / 2; y = mp.mpf(l + d + 1) / 2; eta = mp.mpf(tau) / 2
    return mp.gamma(x + u + 1j * eta) / mp.gamma(y - u - 1j * eta)
def c(n, d):
    De = mp.mpf(d + 2) / 2
    return mp.gamma(De - n) * mp.rgamma(n - 1)
def E(u, v, l, tau, d):
    return c(u + v, d) * mp.im(mp.conj(G(u, l, tau, d)) * G(v, l, tau, d))
rng = np.random.default_rng(1)
worst = 1e9
for trial in range(400):
    d = int(rng.integers(6, 60)); s = float(rng.uniform(3.0, min(5.0, d - 0.5))); H = (s + 1) / 2
    l = int(rng.integers(0, 12)); tau = float(rng.choice([rng.uniform(0.001, 1), rng.uniform(1, 30)]))
    kap = (d - 2 * s + 2) / d
    T = E(0, H, l, tau, d) + kap * (E(0, 1, l, tau, d) + E(1, H - 1, l, tau, d) + E(H - 1, 0, l, tau, d))
    X = l * (l + d - 2) + tau ** 2
    Z = c(H, d) / 4 * ((1 + kap) * X + 2 * (s - 2) ** 2 * (d - s + 1) / d)
    R = Z * mp.im(mp.conj(G(0, l, tau, d)) * G(H - 1, l, tau, d))
    rel = abs(T - R) / (abs(T) + abs(R) + mp.mpf(10) ** -40)
    worst = min(worst, float(T / abs(c(H, d) * G(0, l, tau, d) * G(H - 1, l, tau, d))))
    if trial < 12 or rel > 1e-20:
        print('d=%d s=%.4f l=%d tau=%.4f  T=%s  Z*Im=%s  rel=%.1e' % (d, s, l, tau, mp.nstr(T, 8), mp.nstr(R, 8), float(rel)))
print('min normalised T over trials:', worst)
