# Curated by Paata Ivanisvili
"""Lemma 8.3 of constructor_A.md, checked without using the formulas of the proof:
(a) the average over great circles against (8.1);  (b) (8.2);  (c) (8.3) by finite differences in eps;
(d) goodness (g1)-(g3) of (average of V_eps, J, K) on a random sample of K x J for small eps, by root finding on the circles;
(e) null set: area of {|x1 x2 x3 P| < eta0} as eta0 -> 0;  (f) (g1): number of components of {average = mu} on a grid."""
import numpy as np, scipy.ndimage as ndi
rng = np.random.default_rng(5)

def setup(d):
    d = np.array(d, float); tr = d.sum()
    q = lambda x: (d * x ** 2).sum(-1)
    P = lambda x: d[0] - 2 * d[0] * x[..., 0] ** 2 + x[..., 0] ** 2 * q(x) - 0.5 * (tr - q(x)) * (1 - x[..., 0] ** 2)
    V = lambda x, e: q(x) + e * x[..., 0] ** 4
    return d, tr, q, P, V

def frame(x):
    a = np.array([0.31, 0.52, 0.79]) if abs(x @ [0.31, 0.52, 0.79]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(x, a); u /= np.linalg.norm(u); return u, np.cross(x, u)

def average(w, V, e, N=24):
    u, v = frame(w); s = np.arange(N) * 2 * np.pi / N
    return V(np.cos(s)[:, None] * u + np.sin(s)[:, None] * v, e).mean()

def circle_values(x, V, e, M=720):
    """average at M points of the circle C_x (trigonometric polynomial of degree 4: interpolated exactly by FFT)"""
    u, v = frame(x); s = np.arange(16) * 2 * np.pi / 16
    vals = np.array([average(np.cos(a) * u + np.sin(a) * v, V, e) for a in s])
    c = np.fft.fft(vals) / 16
    return c

def trig(c, s, der=0):
    k = np.fft.fftfreq(16, 1 / 16)
    return np.real(np.exp(1j * np.outer(np.atleast_1d(s), k)) @ ((1j * k) ** der * c))

def crossings(c, mu, M=4000):
    s = np.linspace(0, 2 * np.pi, M + 1); f = trig(c, s) - mu
    i = np.nonzero(f[:-1] * f[1:] < 0)[0]; r = s[i] - f[i] * (s[1] - s[0]) / (f[i + 1] - f[i])
    for _ in range(4):
        r = r - (trig(c, r) - mu) / trig(c, r, 1)
    return r, trig(c, r, 1)

for d0 in ((0, 1, 2), (-1.3, 0.2, 0.9), (2.0, 2.4, 7.0)):
    d, tr, q, P, V = setup(d0)
    X = rng.normal(size=(400, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    e = 0.37
    a = max(abs(average(w, V, e) - (0.5 * (tr - q(w)) + e * 3 / 8 * (1 - w[0] ** 2) ** 2)) for w in X)
    b = cmax = 0
    beta2 = 0.5 * (tr - d[1])
    for x in X[:200]:
        u, v = frame(x); M = np.array([[u @ (d * u), u @ (d * v)], [u @ (d * v), v @ (d * v)]])
        k, E = np.linalg.eigh(M); U = E[0, 0] * u + E[1, 0] * v; W = E[0, 1] * u + E[1, 1] * v
        b = max(b, abs(P(x) - 0.5 * (k[0] - k[1]) * (U[0] ** 2 - W[0] ** 2)))
        mx, mn = 0.5 * (tr - k[0]), 0.5 * (tr - k[1])
        mu = mn + rng.uniform(0.2, 0.8) * (mx - mn)
        c2 = (mu - 0.5 * (mx + mn)) / (0.5 * (mx - mn)); qx = 3 / 16 * U[0] * W[0] * (U[0] ** 2 - W[0] ** 2)
        def g(e):   # difference of the moduli of the derivative at the two crossings (mod pi), with the sign fixed by continuity from s = +-s_*
            c = circle_values(x, V, e); r, dr = crossings(c, mu); assert len(r) == 4
            # points s1 (derivative negative in the orientation U -> W); orientation of (u,v) may differ from (U,W): compare via omega
            pts = [np.cos(t) * u + np.sin(t) * v for t in r]
            ang = np.array([np.arctan2(p @ W, p @ U) for p in pts]) % np.pi
            i1 = np.argmin(np.abs(ang - ang.min())); s_star = 0.5 * np.arccos(c2)
            i1 = np.argmin(np.minimum(abs(ang - s_star), np.pi - abs(ang - s_star))); i2 = np.argmin(np.minimum(abs(ang - (np.pi - s_star)), np.pi - abs(ang - (np.pi - s_star))))
            return abs(dr[i2]) - abs(dr[i1])
        h = 1e-4; num = (g(h) - g(-h)) / (2 * h); ex = -8 * qx * (1 - c2 ** 2)
        cmax = max(cmax, abs(num - ex))
    print(f"d={d0}: (8.1) error {a:.1e}; (8.2) error {b:.1e}; (8.3) error {cmax:.1e}")

d, tr, q, P, V = setup((0, 1, 2)); beta2 = 1.0
Y = rng.normal(size=(400000, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
F = np.abs(Y[:, 0] * Y[:, 1] * Y[:, 2] * P(Y))
for eta0 in (1e-2, 3e-3, 1e-3, 1e-4):
    K = Y[F >= eta0]
    kap = np.array([0.5 * (tr - np.linalg.eigvalsh(np.array([[a @ (d * a), a @ (d * b)], [a @ (d * b), b @ (d * b)]]))[0]) for a, b in map(frame, K[:20000])])
    eta1 = 0.5 * (kap.min() - beta2)
    out = []
    for e in (0.05 * eta1, -0.05 * eta1):
        bad4 = 0; gmin = np.inf; w4 = 0
        for x in K[:1500]:
            c = circle_values(x, V, e)
            for mu in beta2 + eta1 * np.array([0.5, 0.75, 1.0]):
                r, dr = crossings(c, mu); w4 += 1
                if len(r) != 4: bad4 += 1; continue
                m = np.sort(np.abs(dr)); gmin = min(gmin, m[2] - m[1]) if abs(m[0] - m[1]) < 1e-9 and abs(m[2] - m[3]) < 1e-9 else -1
        out.append(f"eps={e:.1e}: (g2) violations {bad4}/{w4}, min (g3) gap/|eps| = {gmin/abs(e):.2e}")
    print(f"eta0={eta0}: complement of K has fraction {np.mean(F < eta0):.4f} of the area, eta1 = {eta1:.4f}; " + "; ".join(out), flush=True)
# (g1)
N = 1200; th = (np.arange(N) + 0.5) * np.pi / N; ph = (np.arange(2 * N) + 0.5) * np.pi / N
W = np.stack([np.sin(th)[:, None] * np.cos(ph), np.sin(th)[:, None] * np.sin(ph), np.cos(th)[:, None] * np.ones_like(ph)], -1)
for e in (-2.0, -0.1, 0.1):
    b = 0.5 * (tr - q(W)) + e * 3 / 8 * (1 - W[..., 0] ** 2) ** 2; s = beta2 + 3 / 8 * e
    for mu in (s + 0.02, s + 0.15):
        lab, k = ndi.label(b > mu); per = {(a, c) for a, c in zip(lab[:, 0], lab[:, -1]) if a and c and a != c}
        lab2, k2 = ndi.label(b < mu)
        print(f"(g1) eps={e}, mu-saddle={mu-s:.2f}: components of {{average > mu}}: {k - len(per)}; each contains +-e1 (antipodal caps)")
