# Curated by Paata Ivanisvili
# Audit of Lemma 3.1 (Carleman inequality).
# (1) symbolic: conjugation formula and commutator [S,A] in dimensions 2 and 3;
# (2) numerical: the identity |Sg+Ag|^2 = |Sg|^2+|Ag|^2+<[S,A]g,g> with the quadratic form of the text,
#     and the ratio  int |Delta w|^2 e^{-2n phi} / (n^3 int w^2 e^{-2n phi})  for concentrated test functions (d=2),
#     for a weight with phi''(nu,nu)+phi''(xi,xi) < 0 and for one with the opposite sign.
import sympy as sp, numpy as np
for d in (2, 3):
    x = sp.symbols('x1:%d' % (d + 1), real=True); n = sp.symbols('n', positive=True)
    phi = sp.Function('phi')(*x); g = sp.Function('g')(*x)
    D = lambda f, i: sp.diff(f, x[i]); lap = lambda f: sum(sp.diff(f, xi, 2) for xi in x)
    gradsq = sum(D(phi, i)**2 for i in range(d))
    S = lambda f: lap(f) + n**2 * gradsq * f
    A = lambda f: 2 * n * sum(D(phi, i) * D(f, i) for i in range(d)) + n * lap(phi) * f
    conj = sp.expand(sp.simplify(sp.exp(-n * phi) * lap(sp.exp(n * phi) * g))) - sp.expand(S(g) + A(g))
    print('d=%d conjugation:' % d, sp.simplify(sp.expand(conj)) == 0, end='  ')
    com = S(A(g)) - A(S(g))
    text = n * (4 * sum(D(sum(sp.diff(phi, x[j], x[k]) * D(g, k) for k in range(d)), j) for j in range(d)) + lap(lap(phi)) * g) \
        - 4 * n**3 * sum(sp.diff(phi, x[j], x[k]) * D(phi, j) * D(phi, k) for j in range(d) for k in range(d)) * g
    print('commutator:', sp.simplify(sp.expand(com - text)) == 0)

# numerical part, d = 2: box [-1/8,1/8]^2 around (0,1), weight as in Section 4.5 (scaled)
M = 512; L = 0.25; h = L / M
s = (np.arange(M) - M / 2) * h; X, Y = np.meshgrid(s, s, indexing='ij'); k = 2 * np.pi * np.fft.fftfreq(M, h)
KX, KY = np.meshgrid(k, k, indexing='ij')
dx = lambda f: np.real(np.fft.ifft2(1j * KX * np.fft.fft2(f))); dy = lambda f: np.real(np.fft.ifft2(1j * KY * np.fft.fft2(f)))
def bump(t, r):
    out = np.zeros_like(t); m = np.abs(t) < r; out[m] = np.exp(-1 / (1 - (t[m] / r)**2) + 1); return out
rng = np.random.default_rng(0)
for kap, name in ((1.0, 'concave (as in the text, kappa=1)'), (-1.0, 'convex (wrong sign, kappa=-1)')):
    xx, yy = X, 1 + Y; r2 = xx**2 + yy**2
    phi = 0.5 * np.log(r2) - kap * xx**2 + kap / 8 * Y**2
    px = xx / r2 - 2 * kap * xx; py = yy / r2 + kap / 4 * Y
    pxx = 1 / r2 - 2 * xx**2 / r2**2 - 2 * kap; pyy = 1 / r2 - 2 * yy**2 / r2**2 + kap / 4; pxy = -2 * xx * yy / r2**2
    lapphi = pxx + pyy; bil = dx(dx(lapphi * bump(X, .12) * bump(Y, .12)))  # only used where the bump is 1; see below
    res = []
    for n in (50, 100, 200, 400):
        best = 1e9; err = 0
        for trial in range(60):
            a, b = rng.uniform(-.03, .03, 2); w1, w2 = rng.uniform(.02, .07, 2); fr = rng.uniform(.6, 1.4) * n * np.array([1, rng.uniform(-.3, .3)])
            g = bump(X - a, w1) * bump(Y - b, w2) * np.cos(fr[0] * X + fr[1] * Y + rng.uniform(0, 6.28))
            gx, gy = dx(g), dy(g); lapg = dx(gx) + dy(gy); gs = px**2 + py**2
            Sg = lapg + n**2 * gs * g; Ag = 2 * n * (px * gx + py * gy) + n * lapphi * g
            lhs = np.sum((Sg + Ag)**2); q = np.sum(g**2)
            # Delta^2 phi: log|x| is harmonic and the rest is quadratic, so Delta^2 phi = 0
            com = -4 * n * np.sum(pxx * gx**2 + 2 * pxy * gx * gy + pyy * gy**2) - 4 * n**3 * np.sum((pxx * px**2 + 2 * pxy * px * py + pyy * py**2) * g**2)
            err = max(err, abs(np.sum(Sg**2) + np.sum(Ag**2) + com - lhs) / (np.sum(Sg**2) + np.sum(Ag**2)))
            best = min(best, lhs / (n**3 * q))
        res.append((n, best, err))
    print(name); [print('   n=%d  min ratio over tests = %.3g   relative error of the identity = %.1e' % r) for r in res]
