# Curated by Paata Ivanisvili
# Test (c): origin-symmetric outer billiard tables with an invariant curve that is NOT homothetic to the table.
# Explicit family of Bialy, Mironov and Shalom (arXiv:1811.04981): table g(t) = e^{it} + eps e^{int} (n odd: symmetric about 0),
# tan(nx) = n tan(x), r = tan(x); invariant curve g_r = g + r g'.  Here K = conv(g_r), K_delta = conv(g).
# G(K) = set of T in SL(2) for which |T k|^2 has one maximum and one minimum per half-turn; the lemma behind Step 4 says
# G(K) is contained in the interior of G(K_delta).  For K_delta = lambda K this forces G(K) to be open and closed.
import numpy as np
from scipy.optimize import brentq

t = np.pi * (np.arange(20000) + 0.123) / 20000          # half-turn


def curve(eps, n, t):
    return np.exp(1j * t) + eps * np.exp(1j * n * t), 1j * np.exp(1j * t) + 1j * n * eps * np.exp(1j * n * t)


def changes(z, dz, c, om):
    """sign changes per half-turn of d/dt |T z|^2, T = z -> a z + b e^{2 i om} conj z, a^2-b^2 = 1, c = 2ab/(a^2+b^2)."""
    f = 2 * (z.conj() * dz).real + c * (2 * z * dz * np.exp(-2j * om)).real
    s = np.sign(f)
    return int(np.sum(s != np.roll(s, 1)))


for n in (5, 7):
    F = lambda x: np.sin(n * x) * np.cos(x) - n * np.sin(x) * np.cos(n * x)
    xs = np.linspace(0.05, np.pi / 2 - 1e-6, 4000)
    v = F(xs)
    roots = [brentq(F, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if v[i] * v[i + 1] < 0]
    for x in roots:
        r = np.tan(x)
        eps = 0.4 / (n * np.sqrt((1 + n * n * r * r) / (1 + r * r)) * n)
        g, dg = curve(eps, n, t)
        k = g + r * dg
        d2g = -np.exp(1j * t) - n * n * eps * np.exp(1j * n * t)
        dk = dg + r * d2g
        # chord through g(t) in the direction g'(t): from g - r g' to g + r g'; g - r g' lies on the same curve at the parameter t - 2x
        g2, dg2 = curve(eps, n, t - 2 * x)
        err = np.abs((g - r * dg) - (g2 + r * dg2)).max()
        rows = []
        for om in np.linspace(0, np.pi / (n - 1), 7):
            cs = np.linspace(1e-4, 0.999, 1500)
            bk = cs[np.max(np.nonzero([changes(k, dk, c, om) > 2 for c in cs])[0], initial=0)]
            bt = cs[np.max(np.nonzero([changes(g, dg, c, om) > 2 for c in cs])[0], initial=0)]
            rows.append(f"{om:.2f}: {bk:.3f} > {bt:.3f}")
        print(f"n={n}, x={x:.4f}, r={r:.4f}, eps={eps:.4f}: |midpoint defect| {err:.1e}; border excentricity c of K > border of the table: " + "; ".join(rows))
