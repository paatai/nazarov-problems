# Theorem 5: len(Z(f)) <= (2 pi/t) (log P_n(cosh 2t)/2 + log q(f)) for random f in H_n and for P_n, sin^n cos(n phi), P_n^m cos(m phi).
# The length is pi times the mean number of sign changes on random great circles (Crofton, 1500 circles; sampling error about 1 per cent).
import numpy as np
from scipy.special import lpmv, gammaln, eval_legendre

rng = np.random.default_rng(3)


def harmonic(n, c):
    def f(X):
        z, ph = np.clip(X[..., 2], -1, 1), np.arctan2(X[..., 1], X[..., 0])
        s = c[0] * lpmv(0, n, z)
        for m in range(1, n + 1):
            if c[2 * m - 1] or c[2 * m]:
                nrm = np.exp(.5 * (np.log(2) + gammaln(n - m + 1) - gammaln(n + m + 1)))
                s = s + nrm * lpmv(m, n, z) * (c[2 * m - 1] * np.cos(m * ph) + c[2 * m] * np.sin(m * ph))
        return s
    return f


gx, gw = np.polynomial.legendre.leggauss(400)
PH = (np.arange(800) + .5) * 2 * np.pi / 800
Zg, Pg = np.meshgrid(gx, PH, indexing='ij')
S = np.sqrt(1 - Zg ** 2)
grid = np.stack([S * np.cos(Pg), S * np.sin(Pg), Zg], -1)
W = np.repeat(gw[:, None], 800, 1) / 1600


def test(name, n, f):
    v = f(grid)
    logq = .5 * np.log((W * v ** 2).sum()) - (W * np.log(np.abs(v) + 1e-300)).sum()
    A = rng.normal(size=(1500, 3)); A /= np.linalg.norm(A, axis=1)[:, None]
    B = rng.normal(size=(1500, 3)); B -= (A * B).sum(1)[:, None] * A; B /= np.linalg.norm(B, axis=1)[:, None]
    th = np.linspace(0, 2 * np.pi, 60 * n + 1) + rng.uniform(0, 1e-3)
    X = A[:, None] * np.cos(th)[None, :, None] + B[:, None] * np.sin(th)[None, :, None]
    s = np.sign(f(X))
    length = np.pi * (s[:, 1:] != s[:, :-1]).sum(1).mean()
    ts = np.linspace(.05, 6, 400) / n
    rhs = 2 * np.pi / ts * (.5 * np.log(eval_legendre(n, np.cosh(2 * ts))) + logq)
    k = rhs.argmin()
    print('%-22s n=%2d  log q=%.3f  length/(2 pi n)=%.3f  min over t of the bound/(2 pi n)=%.3f  %s' % (name, n, logq, length / (2 * np.pi * n), rhs[k] / (2 * np.pi * n), 'ok' if length <= rhs[k] * 1.01 else 'VIOLATION'))


for n in (6, 14, 24):
    for r in range(2):
        test('random', n, harmonic(n, rng.normal(size=2 * n + 1)))
    e = np.zeros(2 * n + 1); e[0] = 1; test('P_n', n, harmonic(n, e))
    e = np.zeros(2 * n + 1); e[2 * n - 1] = 1; test('sin^n cos(n phi)', n, harmonic(n, e))
    e = np.zeros(2 * n + 1); e[n - 1] = 1; test('P_n^{n/2} cos(n/2 phi)', n, harmonic(n, e))
