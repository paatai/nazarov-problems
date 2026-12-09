"""Numerical check of the reduction used in Proposition C3 (ideal point): for theta = 60 deg, r = lam p,
lam*G = lam^2 (p - a)|z^3 + 1|^2 - (1 + lam |z - lam k'|^2)(lam p |z|^4 + lam^2 p^2 - t^2), z = lam p + i t,
k' = e^{-i pi/3} k, a = Re k'; and the lower bound E >= delta - err(lam) of Proposition C3 on the whole chord."""
import numpy as np
rng = np.random.default_rng(0)
worst_id = 0; worst_bd = np.inf
for it in range(2000):
    lam = 10 ** rng.uniform(-4, -1); p = 0.5
    k = 0.75 * np.sqrt(rng.uniform()) * np.exp(1j * rng.uniform(0, np.pi / 3))
    wc = lam * k; rho2 = 1 / lam
    th = np.pi / 3; e = np.exp(1j * th); r = lam * p
    t = np.linspace(-np.sqrt(1 - r * r), np.sqrt(1 - r * r), 4001)
    w = e * (r + 1j * t)
    G = (r - (np.conj(e) * wc).real) * np.abs(w ** 3 - 1) ** 2 - (np.abs(w - wc) ** 2 + rho2) * (e * w ** 2 * (np.conj(w) ** 3 - 1)).real
    z = r + 1j * t; kp = np.exp(-1j * np.pi / 3) * k; a = kp.real
    H = lam ** 2 * (p - a) * np.abs(z ** 3 + 1) ** 2 - (1 + lam * np.abs(z - lam * kp) ** 2) * (lam * p * np.abs(z) ** 4 + lam ** 2 * p ** 2 - t ** 2)
    worst_id = max(worst_id, np.max(np.abs(lam * G - H)) / np.max(np.abs(H)))
    delta = p - p * p - a
    err = lam * p ** 3 + 2 * (p - a) * lam ** 2 * p ** 2 + lam ** 3 * (p * np.sqrt(2 / (1 - lam * p)) + abs(k)) ** 2 * (p ** 2 + 2 * lam * p ** 3 / (1 - lam * p))
    E = H / lam ** 2                      # = E(q) in the text (q = t/lam)
    if delta > 0:
        worst_bd = min(worst_bd, E.min() - (delta - err))
print("max relative identity error:", worst_id)
print("min over samples of  [min_chord E - (delta - err)]  (must be >= 0):", worst_bd)
