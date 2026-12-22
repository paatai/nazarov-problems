# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md: can Theorems E and F contradict each other? For the weight 4 sin^2 t A(2 cos t), A(+-2) != 0, the points 0, pi are
# critical with m = 1 on the circle, so Theorem E allows a slow part z_0 in l^4 \ l^2 at frequency 0; Theorem F has no condition of this kind.
# alpha_n = 0.3 (n+1)^{-0.30} + 0.5 (n+1)^{-0.20} cos(wn): conditions of E hold, but Gamma_2 contains (slow part)*(wave) = n^{-1/2} cos(wn), not in l^2.
# Theorem F is consistent only if b_A(S)(x - Q(x)) is in l^2, x = Gamma(alpha). Printed: sums of squares over dyadic blocks, ratios of consecutive blocks.
import numpy as np
w = 1.1; s = lambda p: np.exp(-1j * p) - np.exp(-3j * p)
def R(order):
    K = 2 * order + 4; h = 2 * np.pi / 64 * np.arange(64); c = np.array([1 / s(w + 0.3 * np.exp(1j * t)) for t in h]); rows, rhs = [], []; f = 1.0
    for o in range(order + 1):
        f *= max(o, 1); t = np.mean(c * np.exp(-1j * o * h)) / 0.3 ** o
        r = np.array([1j ** o * (float(k) ** o if o else 1.0) * np.exp(1j * k * w) for k in range(K)]) / f; rows += [r.real, r.imag]; rhs += [t.real, t.imag]
    return np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
N = 1 << 21; n = np.arange(N, dtype=float); a = 0.3 * (n + 1) ** -0.30 + 0.5 * (n + 1) ** -0.20 * np.cos(w * n)
def d(v, k): r = np.zeros_like(v); (r.__setitem__(slice(k, None), v[:-k]) if k > 0 else r.__setitem__(slice(None, k), v[-k:])) if k else r.__setitem__(slice(None), v); return r
ev = np.arange(N) % 2 == 0
x = np.where(ev, 2 * (np.sqrt((1 - d(a, 3)) * (1 - d(a, 2) ** 2) * (1 + d(a, 1))) - 1), (1 - d(a, 2)) * d(a, 1) - (1 + d(a, 2)) * d(a, 3))
u = sum(r * d(x, -k) for k, r in enumerate(R(2))); Q = np.where(ev, -d(u, 2) ** 2 - (d(u, 1) + d(u, 3)) ** 2 / 4, -d(u, 2) * (d(u, 1) + d(u, 3)))
b = np.array([1.0])
for _ in range(3): b = np.convolve(b, [1, -2 * np.cos(w), 1])
for name, y in (("x - Q(x)", x - Q), ("x alone ", x)):
    q = sum(c * d(y, -k) for k, c in enumerate(b)); B = [np.sum(q[2 ** k: 2 ** (k + 1)] ** 2) for k in range(12, 20)]
    print(name, "blocks 2^12..2^19:", " ".join(f"{v:.3e}" for v in B), "| ratios", " ".join(f"{B[i + 1] / B[i]:.3f}" for i in range(7)))
print("all terms allowed by E (z_0^2 and cubic terms, n^{-0.6}) give the ratio 2^{-0.2} = 0.871; a surviving n^{-1/2} wave would give 1; without Q: n^{-0.4}, 2^{0.2} = 1.149")
for k in (13, 16, 19):                                                  # local amplitude at frequency w, times n^{1/2}
    m = np.arange(2 ** k, 2 ** k + 2 ** 12); h = np.hanning(len(m)); h /= h.sum(); y = x - Q; lin = d(a, 1) - d(a, 3); f = lambda v: np.sum(h * v[m] * np.exp(-1j * w * m)) * 2 ** (k / 2)
    q = sum(c * d(y, -j) for j, c in enumerate(b)); print(f"n = 2^{k}: n^(1/2)*amplitude at w of x-Q(x)-Gamma_1 alpha: {abs(f(y - lin)):.4f};  of b_A(S)(x-Q(x)): {abs(f(q)):.2e}")
