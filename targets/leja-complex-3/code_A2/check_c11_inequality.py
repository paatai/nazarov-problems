# Curated by Paata Ivanisvili
# Numerical check (evidence only) of Lemma 2' for short C^{1,1} arcs, not necessarily convex (N162, constructor A2, addendum).
# Normal form: arc = graph of h on J = [-1,1], h(0) = h'(0) = 0, |h''| <= c a.e.; references at abscissas -a, b with the
# weights alpha = b/(a+b), beta = a/(a+b); test point t in J outside (-e^{-1/5} a, e^{-1/5} b).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KAP = 0.2; M = 4000                                       # grid for h on [-1,1]

def random_h(c, m):
    """m random functions: h'' piecewise constant (random breakpoints), values in [-c, c], extreme values favoured."""
    x = np.linspace(-1, 1, M + 1); dx = x[1] - x[0]; H = []
    for _ in range(m):
        nb = rng.integers(1, 12); br = np.sort(rng.uniform(-1, 1, nb)); val = c * np.where(rng.random(nb + 1) < 0.6, np.sign(rng.uniform(-1, 1, nb + 1)), rng.uniform(-1, 1, nb + 1))
        h2 = val[np.searchsorted(br, (x[:-1] + x[1:]) / 2)]
        h1 = np.concatenate([[0], np.cumsum(h2 * dx)]); i0 = M // 2; h1 -= h1[i0]
        h = np.concatenate([[0], np.cumsum((h1[:-1] + h1[1:]) / 2 * dx)]); h -= h[i0]
        H.append(h)
    return x, np.array(H)

def check(c, N=200000, m=200):
    x, H = random_h(c, m); k = rng.integers(m, size=N)
    a = np.exp(rng.uniform(np.log(1e-3), 0, N)); b = np.exp(rng.uniform(np.log(1e-3), 0, N))
    side = rng.random(N) < 0.5; r = np.where(side, b, a)
    u = np.exp(-KAP) * r * np.where(rng.random(N) < 0.5, 1 + rng.exponential(0.3, N), np.exp(rng.uniform(0, 7, N)))
    t = np.where(side, u, -u); ok = np.abs(t) <= 1
    h = lambda s: (lambda i, w: H[k, i] * (1 - w) + H[k, i + 1] * w)(np.clip(((s + 1) / 2 * M).astype(int), 0, M - 1), (s + 1) / 2 * M - np.clip(((s + 1) / 2 * M).astype(int), 0, M - 1))
    z, Ym, Yp = t + 1j * h(t), -a + 1j * h(-a), b + 1j * h(b)
    al, be = b / (a + b), a / (a + b)
    with np.errstate(divide='ignore'):
        Phi = al * np.log(np.abs(z - Ym)) + be * np.log(np.abs(z - Yp)) - np.log(np.abs(z))
    Phi = np.where(ok, Phi, -np.inf); i = np.argmax(Phi)
    return Phi[i], a[i], b[i], t[i]

if __name__ == '__main__':
    for c in (0.275, 0.5, 1.0, 2.0):
        r = max((check(c) for _ in range(5)), key=lambda r: r[0])
        print('|h\'\'| <= %.3f on [-1,1]: max Phi outside the window = %9.2e (a=%.3g b=%.3g t=%.3g)' % ((c,) + r), flush=True)
