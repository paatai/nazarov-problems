# Curated by Paata Ivanisvili
# NOTE: the log-mean functional with mu_E does not satisfy Jc <= N log(4/|E|) in general (constructor_A2.md, Section 5); the tests below do not contain the counterexample.
# Induction test.  Jc(Lambda) = max over y in E, x in [0,1] of log|Q(x-y)| - int log|Q(t-y)| dmu_E(t), Q = divided difference of e^{is.} at Lambda
# (N-fold zero at y; numerically this is almost always the maximiser of the log-mean functional).
# Step: cost = Jc(Lambda) - max_e Jc(Lambda minus extreme frequency e).  For which kappa = S/N is cost > log(4/|E|) possible?  Also Jc <= N log(4/|E|)?
import sys, numpy as np, mpmath as mp
N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); trials = int(sys.argv[3]); kmin, kmax = float(sys.argv[4]), float(sys.argv[5])
def Q(lam, s):
    # divided difference via B-spline Fourier transform: Gauss-Legendre on the simplex is replaced by the matrix exponential of a bidiagonal matrix
    m = len(lam); sc = np.abs(s).max() + 1e-9
    A = np.diag(lam).astype(complex) + np.diag(np.ones(m - 1), 1)
    w, V = np.linalg.eig(A + np.diag(1e-9 * np.arange(m)))
    return None
def Qtab(lam, s):
    # exp(i s A)[0,-1] with A bidiagonal = divided difference of exp(i s x); computed by Taylor + squaring on the grid s
    from scipy.linalg import expm
    m = len(lam); A = np.diag(lam - lam.mean()).astype(complex) + np.diag(np.ones(m - 1), 1)
    ds = s[1] - s[0]; E = expm(1j * ds * A); X = expm(1j * s[0] * A); out = np.empty(len(s), complex)
    for k in range(len(s)):
        out[k] = X[0, -1]; X = X @ E
    return np.abs(out)
G = 800; sg = (np.arange(G + 1)) / G                      # |s| <= 1
M = 120; q = (np.arange(M) + 0.5) / M
def Jc(lam, t, yy):
    v = np.log(Qtab(lam, sg) + 1e-300); v[0] = v[1] - np.log(1.0) * 0 - (len(lam) - 1) * np.log(4.0)
    D = np.abs(t[:, None] - yy[None, :]) * G; i = np.minimum(D.astype(int), G - 1); f = D - i
    # interpolate log|Q(s)/s^N| linearly
    n1 = len(lam) - 1; g = v - n1 * np.log(np.maximum(sg, 0.25 / G)); val = (1 - f) * g[i] + f * g[i + 1] + n1 * np.log(np.maximum(D / G, 0.25 / G))
    X = np.abs(np.linspace(0, 1, 201)[:, None] - yy[None, :]) * G; i = np.minimum(X.astype(int), G - 1); f = X - i
    top = ((1 - f) * g[i] + f * g[i + 1] + n1 * np.log(np.maximum(X / G, 0.25 / G))).max(0)
    r = top - val.mean(0); return r.max(), yy[int(np.argmax(r))]
res = []
for tr in range(trials):
    kap = rng.uniform(kmin, kmax); S = kap * N; r = rng.random()
    if r < 0.4: u = (rng.random(N + 1) < rng.uniform(0.15, 0.85)).astype(float) + 0.02 * rng.normal(size=N + 1)
    elif r < 0.6: u = np.arange(N + 1) / N + 0.05 * rng.normal(size=N + 1) / N
    else: u = rng.random(N + 1)
    u = np.sort(u); lam = (u - u[0]) / (u[-1] - u[0] + 1e-12) * S
    k = rng.integers(1, 4); d = rng.uniform(0.03, 0.95); w = rng.uniform(0.2, 1, size=k); g = rng.uniform(0.2, 1, size=k + 1); g[-1] *= rng.random() < 0.3
    w = w / w.sum() * d; g = g / g.sum() * (1 - d)
    if rng.random() < 0.4:      # resonant sets: equal cells at distance 2 pi N/S from each other, last cell at the end of I
        per = 2 * np.pi / kap; k1 = min(int(rng.integers(1, max(2, int(1 / per) + 2))), 6); ell = rng.uniform(0.02, 0.6) * per
        ell = min(ell, (1 - (k1 - 1) * per) * 0.95) if (k1 - 1) * per < 1 else 0
        if ell > 0.005: k = k1; w = np.full(k, ell); g = np.concatenate([[1 - (k - 1) * per - ell], np.full(k - 1, per - ell), [0.0]]); d = k * ell
    a = np.cumsum(g[:-1] + np.concatenate([[0], w[:-1]])); cw = np.concatenate([[0], np.cumsum(w)])
    chi = lambda s: a[np.clip(np.searchsorted(cw, s, side='right') - 1, 0, k - 1)] + (s - cw[np.clip(np.searchsorted(cw, s, side='right') - 1, 0, k - 1)])
    t = chi(d * np.sin(np.pi * q / 2) ** 2); yy = chi(d * np.linspace(0, 1, 60) * (1 - 1e-9))
    J, y = Jc(lam, t, yy); J1 = max(Jc(lam[1:], t, yy)[0], Jc(lam[:-1], t, yy)[0]) if N > 1 else 0.0
    L4 = np.log(4 / d); res.append((J - J1 - L4, kap, J / N - L4, lam / S, d, [(round(a[i], 2), round(a[i] + w[i], 2)) for i in range(k)], y))
res.sort(key=lambda z: -z[0])
print('N', N, 'trials', trials, 'max of Jc/N - log(4/|E|): %.4f' % max(z[2] for z in res), '| fraction with step cost > log(4/|E|): %.3f' % np.mean([z[0] > 1e-3 for z in res]),
      '| largest kappa with cost > log(4/|E|)+0.01: %s' % max([z[1] for z in res if z[0] > 0.01] + [0]))
for z in sorted([z for z in res if z[0] > 0.01], key=lambda z: -z[1])[:4]: print('   excess %.4f kappa %.3f J/N-L4 %.3f' % z[:3], 'lam/S', np.round(z[3], 2), 'd %.2f' % z[4], 'E', z[5], 'y %.3f' % z[6])
sys.stdout.flush()
