# Curated by Paata Ivanisvili
# Evidence only; no proof depends on this file.
# (1) (I1), and the identity  sum_v B_v (2A)^(-a) = 2(sigma-1) sum_v (l l')^(-s) g(cos theta_v),  g(c) = c (1-c^2)^(-a/2), a = s-sigma.
# (2) (I2): the largest quotient of |B^(sigma)_x| and the stated bound.
# (3) |B_x| <= C (G_x+G_y+G_z), G_v = (l l')^(-s) min(l/l',l'/l) (sin theta_v)^(-a).
# (4) Lemma 3 (cancellation): largest quotient |sum_v (l l')^(-s) f(cos theta_v)| / sum_v G_v^(b) for odd f, f = g and random odd trigonometric sums.
import numpy as np
print('Curated by Paata Ivanisvili')
rng = np.random.default_rng(1)
nrm = lambda v: np.linalg.norm(v, axis=-1)
def K(u, sg): return u * nrm(u)[..., None] ** (-sg - 1)
def B(x, y, z, sg):
    p, q, r = nrm(x - y), nrm(x - z), nrm(y - z)
    return (p ** (-sg - 1) * (r ** (1 - sg) - q ** (1 - sg)) + q ** (-sg - 1) * (r ** (1 - sg) - p ** (1 - sg))
            + (sg - 1) * ((K(y - x, sg) * K(y - z, sg)).sum(-1) + (K(z - x, sg) * K(z - y, sg)).sum(-1)))
def tri(n, d=3, ratio=None):
    x = np.zeros((n, d)); y = rng.normal(size=(n, d)); y /= nrm(y)[:, None]
    e = rng.normal(size=(n, d)); e -= (e * y).sum(-1)[:, None] * y; e /= nrm(e)[:, None]
    th = np.where(rng.random(n) < .5, rng.random(n) * np.pi, np.where(rng.random(n) < .5, 10.0 ** (-3 * rng.random(n)), np.pi - 10.0 ** (-3 * rng.random(n))))
    q = 10.0 ** (rng.uniform(-2.5, 2.5, n)) if ratio is None else ratio
    return x, y, q[:, None] * (np.cos(th)[:, None] * y + np.sin(th)[:, None] * e)
def geo(x, y, z):
    p, q, r = nrm(x - y), nrm(x - z), nrm(y - z)
    cx = ((y - x) * (z - x)).sum(-1) / (p * q); cy = ((x - y) * (z - y)).sum(-1) / (p * r); cz = ((x - z) * (y - z)).sum(-1) / (q * r)
    u, v = y - x, z - x; A2 = p * nrm(v - (u * v).sum(-1)[:, None] / (p * p)[:, None] * u)
    return p, q, r, cx, cy, cz, A2
print('(1) largest relative error (I1), product identity; sigma, s')
for sg, s in [(1.5, 1.5), (2.0, 4.3), (3.0, 5.5), (2.5, 9.7)]:
    x, y, z = tri(4000); k = nrm(z) > .05; k &= nrm(z) < 20; x, y, z = x[k], y[k], z[k]
    p, q, r, cx, cy, cz, A2 = geo(x, y, z); ok = A2 / (p * q) > .05; a = s - sg
    S = B(x, y, z, sg) + B(y, x, z, sg) + B(z, x, y, sg); R = 2 * (sg - 1) * ((p * q) ** -sg * cx + (p * r) ** -sg * cy + (q * r) ** -sg * cz)
    scale = (p * q) ** -sg + (p * r) ** -sg + (q * r) ** -sg
    g = lambda c, sn: c * sn ** -a
    R2 = 2 * (sg - 1) * ((p * q) ** -s * g(cx, A2 / (p * q)) + (p * r) ** -s * g(cy, A2 / (p * r)) + (q * r) ** -s * g(cz, A2 / (q * r)))
    print('   %.1f %.1f   %.1e   %.1e' % (sg, s, (abs(S - R) / scale).max(), (abs(S * A2 ** -a - R2) / (scale * A2 ** -a))[ok].max()))
print('(2), (3) largest quotients: |B^(sigma)|/bound (I2);  |B_x|/(G_x+G_y+G_z)')
for sg, s in [(1.3, 3.1), (2.0, 4.3), (3.0, 5.5)]:
    x, y, z = tri(400000); p, q, r, cx, cy, cz, A2 = geo(x, y, z); b = abs(B(x, y, z, sg)); a = s - sg
    near = (p / q <= np.e) & (q / p <= np.e); bd = np.where(near, p ** (-sg - 1) * r ** (1 - sg), (p * q) ** -sg * np.minimum(p / q, q / p))
    G = lambda l, m: (l * m) ** -s * np.minimum(l / m, m / l) * (A2 / (l * m)) ** -a
    print('   sigma=%.1f s=%.1f   %.2f   %.2f' % (sg, s, (b / bd).max(), (b * A2 ** -a / (G(p, q) + G(p, r) + G(q, r))).max()))
print('(4) cancellation lemma, b = exponent of the weight')
for s, a, b in [(4.3, 2.3, 2.8), (5.5, 2.5, 3.5), (9.7, 7.2, 8.0)]:
    x, y, z = tri(400000); p, q, r, cx, cy, cz, A2 = geo(x, y, z); sx, sy, sz = A2 / (p * q), A2 / (p * r), A2 / (q * r)
    G = lambda l, m, sn: (l * m) ** -s * np.minimum(l / m, m / l) * sn ** -b
    out = []
    for w in range(4):
        if w == 0: f = lambda c, sn: c * sn ** -a; nf = 1 + a
        else:
            co = rng.normal(size=6)
            f = lambda c, sn, co=co: sum(co[i] * np.cos((2 * i + 1) * np.arctan2(sn, c)) for i in range(6)) * sn ** -a
            th = np.linspace(1e-4, np.pi - 1e-4, 200001); F = f(np.cos(th), np.sin(th)); nf = (abs(F) * np.sin(th) ** b).max() + (abs(np.gradient(F, th)) * np.sin(th) ** (b + 1)).max()
        v = abs((p * q) ** -s * f(cx, sx) + (p * r) ** -s * f(cy, sy) + (q * r) ** -s * f(cz, sz))
        out.append((v / (G(p, q, sx) + G(p, r, sy) + G(q, r, sz))).max() / nf)
    print('   s=%.1f a=%.1f b=%.1f   ' % (s, a, b) + ' '.join('%.2f' % o for o in out))
