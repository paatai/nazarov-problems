# Curated by Paata Ivanisvili
# Evidence only (Theorem E of constructor_A3.md). Weight W = (1-cos t)^3 (1+cos t): critical points 0 (m = 3) and pi (m = 1).
# alpha_n = 0.4 (n+1)^{-0.2} (in l^6, not in l^4) and alpha_n = 0.4 (-1)^n (n+1)^{-0.2}, with a smooth cut on [N/2, N].
# In both cases (S-1)^3 (S+1) alpha is in l^2; Theorem E: the first one satisfies the conditions, the second one violates
# (S-1)^3 alpha in l^4, so H = int W log(1+|phi|^2) dt/2pi should stay bounded in the first case and grow like sum alpha^4 in the second.
import numpy as np
def H(al, M):
    t = 2 * np.pi * np.arange(M) / M; z = np.exp(1j * t); F, G = np.zeros(M, complex), np.ones(M, complex)
    for a in al[::-1]:
        r = np.sqrt(1 - a * a); F, G = (z * F + a * G) / r, (a * z * F + G) / r
    W = (1 - np.cos(t)) ** 3 * (1 + np.cos(t)); return np.mean(W * np.log1p(np.abs(F) ** 2))
prev = {}
for N in (500, 1000, 2000, 4000):
    n = np.arange(N); s = np.clip((n - N / 2) / (N / 2), 0, 1); cut = np.where(s < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - s ** 2 * (1 - 1e-12))), 0.0)
    b = 0.4 * (n + 1.0) ** (-0.2) * cut; out = []
    for name, al in (("0-wave", b), ("pi-wave", b * (-1.0) ** n)):
        h = H(al, 1 << 15); out.append(f"{name}: H = {h:.6f}" + (f" (increment {h - prev[name]:.6f})" if name in prev else "")); prev[name] = h
    print(f"  N={N}: " + "; ".join(out) + f"; sum alpha^4 = {np.sum(b ** 4):.4f}", flush=True)
