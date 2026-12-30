# Curated by Paata Ivanisvili
# T67, Theorem 7: direct tests in floating point: (7.1) from the definition of f (bisection on a grid), the diameter and the circumradius by brute force,
# the interval form of diam L <= 1, and the Lipschitz constant of f.
import numpy as np
def test(name, a, R, H, ks, target):
    N = 1400; e = (np.arange(N) + .5) / N * H; Rm = max(R(e)); x = (np.arange(N) + .5) / N * Rm; X, Y = np.meshgrid(x, e); ins = X <= R(Y); lo = np.zeros_like(X); hi = np.ones_like(X)
    for _ in range(45):
        t = (lo + hi) / 2; ok = (Y <= (1 - t) * H) & (X <= (1 - t) * R(np.minimum(Y / np.maximum(1 - t, 1e-15), H)) + t * a); lo = np.where(ok, t, lo); hi = np.where(ok, hi, t)
    f = lo * ins; A = 2 * R(e).sum() * H / N; M = 2 * (e * R(e)).sum() * H / N; g = np.gradient(f, e, x); inner = ins.copy()
    for q in (1, 2, 3):
        for ax in (0, 1):
            for sg in (-q, q): inner &= np.roll(ins, sg, axis=ax)
    inner[:3] = False; inner[-3:] = False; inner[:, :3] = False; inner[:, -3:] = False; print(name, 'max |grad f| on the grid (points with all neighbours in L) %.3f' % np.hypot(*g)[inner].max(), ' bound 1/(1-2a) = %.3f, 1/(1-a) = %.3f' % (1 / (1 - 2 * a), 1 / (1 - a)))
    for k in ks: r = (6 * M + 2 * k * a * H * H) / (2 * A + 2 * k * a * H); print('   k=%d: height of the centre for f^k: grid %.6f, (7.1) %.6f' % (k, (Y * f ** k).sum() / (f ** k).sum(), r / (k + 3)))
a, mu = .0646, .5198; RD = lambda y: np.minimum(a + mu * y, np.sqrt(np.maximum(0, 1 - y * y)) - a); H = np.sqrt(1 - a * a); test('D', a, RD, H, (5, 6), 1)
y = np.linspace(0, H, 3001); r = RD(y); print('   diameter by brute force: opposite sides %.9f, same side %.9f; opposite arcs only %.6f' % (np.sqrt((r[:, None] + r[None]) ** 2 + (y[:, None] - y[None]) ** 2).max(), np.sqrt((r[:, None] - r[None]) ** 2 + (y[:, None] - y[None]) ** 2).max(), np.sqrt((r[y > .8286][:, None] + r[y > .8286][None]) ** 2 + (y[y > .8286][:, None] - y[y > .8286][None]) ** 2).max()))
print('   bound of the text sqrt(.991^2+.17^2) = %.5f;  with the slope: max over 0<=d<=.17 of sqrt((.991-1.47d)^2+d^2) = %.5f' % (np.hypot(.991, .17), max(np.hypot(.991 - 1.47 * d, d) for d in np.linspace(0, .17, 1001))))
a, c = .131, .7543; h0 = np.sqrt(1 - a * a); w = np.sqrt(1 - c * c); H = 1 + h0; RR = lambda y: np.where(y <= c + h0, a + (w - a) / (c + h0) * y, np.sqrt(np.maximum(0, 1 - (y - h0) ** 2))); test('R', a, RR, H, (7, 8), 1)
y = np.linspace(0, H, 3001); print('   max distance from the centre %.12f; (0,1), (+-a,-h0) on the unit circle: %.1e' % (np.hypot(RR(y), y - h0).max(), abs(np.hypot(a, h0) - 1)))
