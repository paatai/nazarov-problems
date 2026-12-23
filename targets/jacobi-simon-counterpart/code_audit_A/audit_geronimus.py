# Curated by Paata Ivanisvili
"""Cross-check of Theorems 2, 3 with the circle: J built from real Verblunsky coefficients by the Geronimus relations (spectrum in [-2,2]).
alpha = pure wave c (j+1)^{-1/4} cos(theta j): H_A of the truncations and the partial sums of |b(S)dj|^2 for A=(x-x0)^4 (expected: bounded / log growth),
and A=(x-x0)^2 (expected: both log growth and bounded, respectively)."""
import numpy as np
from audit_theorem3 import H, pz
def geronimus(al, n):
    A = lambda k: np.where(k == -1, -1.0, np.where(k < -1, 0.0, al[np.maximum(k, 0)]))
    k = np.arange(n); a2 = (1 - A(2 * k - 1)) * (1 - A(2 * k) ** 2) * (1 + A(2 * k + 1)); b = (1 - A(2 * k - 1)) * A(2 * k) - (1 + A(2 * k - 1)) * A(2 * k - 2)
    x = np.zeros(2 * n + 4); x[1:2 * n:2] = b; x[2:2 * n + 2:2] = 2 * (np.sqrt(a2) - 1); return x
Ns = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
for th in (1.0, np.pi / 3, 2.3):
    j = np.arange(2 * Ns[-1] + 400.0); al = 0.35 * (j + 1) ** -0.25 * np.cos(th * j); x = geronimus(al, Ns[-1] + 100); x0 = 2 * np.cos(th)
    for m in (4, 2):
        A = pz([(x0, m)]); A = A / abs(np.polynomial.polynomial.polyval(2.0, A)); y = x.copy()
        for _ in range(m // 2): y = np.concatenate([y[2:], [0, 0]]) - x0 * np.concatenate([y[1:], [0]]) + y
        cs = np.cumsum(y[: 2 * Ns[-1]] ** 2)
        print("theta=%.4f multiplicity %d:  H_A" % (th, m), np.round([H(A, x, n) for n in Ns], 4), "  sum|b(S)dj|^2", np.round(cs[[2 * n - 1 for n in Ns]], 4))
print("--- quadratic part of the Geronimus map alpha -> dj versus -sum_w b_w e^{iwj} (several real waves, random amplitudes)")
rng = np.random.default_rng(4); f = rng.uniform(0.2, 2.9, 3); eta = rng.normal(size=3) + 1j * rng.normal(size=3); j = np.arange(400.0)
wave = sum(2 * np.real(e * np.exp(1j * t * j)) for e, t in zip(eta, f)); s = 1e-4
quad = (geronimus(s * wave, 150) + geronimus(-s * wave, 150)) / (2 * s * s)
fr = np.concatenate([f, -f]); et = np.concatenate([eta, np.conj(eta)]); ze = et * np.exp(-2j * fr) * 2j * np.sin(fr); V = 0
for a in range(6):
    for b in range(6):
        for sg in (0, 1):
            k = (lambda u: 1 / np.tan(u / 2)) if sg == 0 else (lambda u: np.tan(u / 2)); V = V + k(fr[a]) * k(fr[b]) * ze[a] * ze[b] * np.exp(1j * (fr[a] + fr[b] + sg * np.pi) * j) / 8
print("max difference for 10 <= j < 290: %.1e  (size of the quadratic part %.2f)" % (np.max(abs(quad[10:290] - V.real[10:290])), np.max(abs(V[10:290]))))
