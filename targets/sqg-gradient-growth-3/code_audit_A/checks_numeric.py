# Curated by Paata Ivanisvili
# Numerical tests for the audit of constructor_A.md (N165). Evidence only.
# (1) Proposition C / Lemma 11, dissipation part, in two dimensions: (Z-y) Lam(theta) - int_y^Z Lam B - Lam p >= 0 pointwise for
#     theta = B(Z), Z = y + g with arbitrary localized g (no monotonicity), B(y) = (2b/pi) arctan(y/a), Lam B = (2b/pi) y/(y^2+a^2).
#     Lam of localized functions by FFT on a large periodic box.  Also: how negative the difference becomes with the wrong sign of p.
# (2) Lemma 12 (a)-(d): suprema/infima of the quotients over random y, Z and random h_t in [kappa, h_0], kappa~ in [kappa/2, 2 kappa].
# (3) Schur constant of step 5 in Proposition 13: sup_y int_0^inf (a_y a_y')^(-1/2) int K^ dxi dy', K^ = min(1/r, y y'/r^3).
# (4) Lemma 2(iii): smallest eigenvalue of 2Q_1 + C((w,e)^2 + M(w)^2) on the modes sin ky, k odd (the only modes with a negative part).
# (5) E1: int over N_a of |theta_0 - b sgn(sin y)| / b for the datum of 4.2 with psi_s replaced by sin x sin y, for a = s/5 and a = s/20.
import numpy as np
rng = np.random.default_rng(3)
# (1)
n, Lb = 1024, 40.0; h = Lb / n; x = (np.arange(n) - n // 2) * h; X, Yy = np.meshgrid(x, x, indexing='ij')
kx = 2 * np.pi * np.fft.fftfreq(n, h)[:, None]; ky = 2 * np.pi * np.fft.rfftfreq(n, h)[None, :]; K = np.sqrt(kx**2 + ky**2)
Lam = lambda f: np.fft.irfft2(K * np.fft.rfft2(f), s=(n, n))
worst = 1e9
for trial in range(12):
    b, a = rng.uniform(.5, 2), 10**rng.uniform(-0.7, 0.5)
    B = lambda y: 2 * b / np.pi * np.arctan(y / a); LB = lambda y: 2 * b / np.pi * y / (y * y + a * a)
    PB = lambda y: 2 * b / np.pi * (y * np.arctan(y / a) - a / 2 * np.log1p((y / a)**2))
    g = 0 * X
    for _ in range(rng.integers(1, 6)):
        cx, cy, s1, s2 = rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(.6, 2), rng.uniform(.6, 2)
        g = g + rng.uniform(-3, 3) * np.exp(-((X - cx) / s1)**2 - ((Yy - cy) / s2)**2)
    Z = Yy + g; th = B(Z); w = th - B(Yy); p = g * th - PB(Z) + PB(Yy)
    I = b / np.pi * np.log((Z**2 + a * a) / (Yy**2 + a * a))        # int_y^Z Lam B
    D = g * (LB(Yy) + Lam(w)) - I - Lam(p); scale = np.abs(g * (LB(Yy) + Lam(w))).max()
    worst = min(worst, D.min() / scale)
    if trial < 3: print(f'(1) trial {trial}: max p = {p.max():.3f}, min p = {p.min():.1e}, min D / scale = {D.min()/scale:.2e}, max D / scale = {D.max()/scale:.2f}')
print(f'(1) smallest value of D / scale over 12 random fronts: {worst:.2e}')
# (2)
b = 1.0; bad = {k: [np.inf, -np.inf] for k in ['a', 'b1', 'b2', 'c', 'd']}
def upd(k, v):
    v = v[np.isfinite(v)]
    if v.size: bad[k][0] = min(bad[k][0], v.min()); bad[k][1] = max(bad[k][1], v.max())
for trial in range(400):
    kap = 10**rng.uniform(-6, -3); ka = kap * rng.uniform(.5, 2); h0 = kap**0.45; ht = kap * (h0 / kap)**rng.uniform(0, 1); de = ht + kap; Ymax = 2 * h0 * kap**-0.02
    By = lambda y: b / (np.pi * ht) * np.arctan2(2 * ht / ka, 1 + (y * y - ht * ht) / ka**2)
    m = 200; y = np.where(rng.random(m) < .3, 10**rng.uniform(np.log10(kap) - 2, np.log10(Ymax), m), rng.uniform(0, Ymax, m))
    Zs = np.where(rng.random(m) < .5, y * 10**rng.uniform(-3, 3, m), rng.choice([-1, 1], m) * 10**rng.uniform(np.log10(kap) - 2, np.log10(Ymax) + 1, m))
    t = np.linspace(0, 1, 2001)[None, :]; seg = y[:, None] + (Zs - y)[:, None] * (t**1); vals = By(seg)
    dt = np.abs(Zs - y)[:, None] * np.gradient(t[0])[None, :]
    w = np.abs(np.trapezoid(vals, seg, axis=1)); p = np.abs(np.trapezoid(np.abs(seg - y[:, None]) * vals, seg, axis=1)); L = np.abs(Zs - y); ay = y + de
    ok = p > 1e-300
    upd('a', (w**2 * ay / (b * p))[ok]); far = y >= 4 * ht
    upd('b1', (w * y / (np.sqrt(ka * b * p) + p))[ok & far]); upd('b2', (w * y / np.sqrt(b * ht * p))[ok & ~far])
    upd('c', (p / (ka * b * np.minimum(1, (L / ay)**2)))[ok])
    # (d): y >= Y/2 = Ymax/4, |w| <= (b - B(y))/2
    tail = np.array([np.trapezoid(By(yy + np.concatenate([[0], np.logspace(np.log10(yy) - 6, np.log10(yy) + 6, 4000)])), np.concatenate([[0], np.logspace(np.log10(yy) - 6, np.log10(yy) + 6, 4000)])) for yy in y])
    dd = ok & (y >= Ymax / 4) & (w <= tail / 2); upd('d', (p * ka * b / (w**2 * y**2))[dd])
print('(2) quotients (inf, sup): (a) w^2 a_y/(b p):', bad['a'], ' (b, y>=4h) |w|y/(sqrt(kb p)+p):', bad['b1'], ' (b, y<=4h) |w|y/sqrt(b h p):', bad['b2'])
print('    (c) p/(kb min(1,L^2/a^2)):', bad['c'], ' (d) p kb/(w^2 y^2):', bad['d'])
# (3)
def inner(y, yp):
    d = np.abs(y - yp); q = y * yp; X = np.sqrt(np.maximum(q - d * d, 0))
    return 2 * np.arcsinh(X / np.maximum(d, 1e-300)) + np.where(d > 0, 2 * q / np.maximum(d, 1e-300)**2 * (1 - X / np.sqrt(X * X + d * d)), 0)
sup = 0
for y in 10**np.linspace(-3, 4, 60):          # delta = 1
    u = np.concatenate([np.logspace(-8, 0, 4000), 1 + np.logspace(-10, 8, 6000)]) * y; u = np.sort(np.concatenate([u, y * (1 - np.logspace(-10, -0.01, 3000))])); u = u[u > 0]
    v = inner(y, u) / np.sqrt((y + 1) * (u + 1)); sup = max(sup, np.trapezoid(v, u))
print(f'(3) Schur constant sup_y = {sup:.3f}')
# (4)
ks = np.arange(1, 4001, 2); c = 1 / np.sqrt(2) - 1 / ks; v = 1 / ks
for Cq in [1, 10, 100]:
    # quadratic form sum c_k q_k^2 + Cq (sum q_k/k)^2 (M(w) = 4 pi^2 sum q_k/k); smallest eigenvalue by the secular equation
    f = lambda lam: 1 + Cq * np.sum(v * v / (c - lam)); lo, hi = c[0], c[1] - 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if f(mid) < 0 or mid <= c[0] else (lo, mid)
    print(f'(4) C = {Cq:4d}: smallest eigenvalue {lo:.4f} (c_1 = {c[0]:.4f})')
# (5)
N = 2000; xs = (np.arange(N) + .5) * 2 * np.pi / N; Xs, Ys = np.meshgrid(xs, xs, indexing='ij'); s = .05; psi = np.sin(Xs) * np.sin(Ys)
smooth = lambda r: np.where(r <= 0, 1., np.where(r >= 1, 0., 1 - r * r * (3 - 2 * r)))
j = smooth((np.abs(psi) - s / 16) / (s / 16))
for h0 in [.2, .05, .01]:
    q = np.sign(np.sin(Ys)) * np.minimum(1, np.abs(np.sin(Ys)) / h0); th = q * j
    out = [np.mean(np.abs(th - np.sign(np.sin(Ys)))[np.abs(psi) < aa]) * np.mean(np.abs(psi) < aa) * 4 * np.pi**2 for aa in [s / 5, s / 20]]
    print(f'(5) h0 = {h0}: int over N_(s/5) = {out[0]:.3f}, int over N_(s/20) = {out[1]:.4f} (in units of b)')
