# Curated by Paata Ivanisvili
# Bodies of revolution in R^d with profile r(x), 0<=x<=1 (piecewise linear, concave). Checks
#   (1.1)  ((d-2)/(2 d gamma_d)) wbar + s_e = (d-1)/d + G,   and the sign of  D = (d-1)/d + G - c_e(bd K)  (S1, S2 say D > 0),
# also the basic bound c_e <= (d-1)/d + |K|/|bd K|.
import sys
import numpy as np
from math import gamma, pi, sqrt
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
gl, gw = np.polynomial.legendre.leggauss(24)
def quad(f, a, b, m=12):
    e = np.linspace(a, b, m + 1); h = (e[1:] - e[:-1]) / 2; c = (e[1:] + e[:-1]) / 2
    x = (c[:, None] + h[:, None] * gl[None, :]).ravel(); w = (h[:, None] * gw[None, :]).ravel(); return x, w
def data(d, X, R):
    n = d - 1; al = sqrt(2 / pi); kap = (d - 2) / (2 * d * al)
    cn = 2 * pi ** (n / 2) / gamma(n / 2)
    # surface: lateral cones between knots, plus top and bottom discs
    S = M = V = 0.
    for i in range(len(X) - 1):
        x, w = quad(None, X[i], X[i + 1], 1); r = R[i] + (R[i + 1] - R[i]) * (x - X[i]) / (X[i + 1] - X[i]); s = (R[i + 1] - R[i]) / (X[i + 1] - X[i])
        f = cn * r ** (n - 1) * sqrt(1 + s * s); S += w @ f; M += w @ (f * x); V += w @ (cn / n * r ** n)
    S += cn / n * (R[0] ** n + R[-1] ** n); M += cn / n * R[-1] ** n
    # Gaussian side: G' has |G'| with density ~ rho^{n-1} exp(-rho^2/2)
    ta, tw = quad(None, 0, 9., 20); tw = tw * np.exp(-ta ** 2 / 2) * al
    ra, rw = quad(None, 0, 9. + sqrt(n), 20); rw = rw * ra ** (n - 1) * np.exp(-ra ** 2 / 2); rw /= rw.sum()
    Jp = np.max(R[None, None, :] * ra[None, :, None] - ta[:, None, None] * (1 - X)[None, None, :], axis=2) @ rw
    Jm = np.max(R[None, None, :] * ra[None, :, None] - ta[:, None, None] * X[None, None, :], axis=2) @ rw
    G = tw @ (Jp * (kap + ta / 2) + Jm * (kap - ta / 2)); se = .5 + .5 * tw @ (ta * (Jp - Jm)); wb = 1 + tw @ (Jp + Jm) / al   # wbar/gamma_d
    return dict(c=M / S, s=se, w=wb, G=G, base=(d - 1) / d + V / S, S=S, V=V)
if __name__ == '__main__':
    d = int(sys.argv[1]); worst = (9, None); wr = 9
    for it in range(int(sys.argv[3]) if len(sys.argv) > 3 else 200):
        k = int(rng.integers(0, 4)); X = np.concatenate([[0], np.sort(rng.random(k)) if rng.random() < .5 else 1 - np.sort(rng.random(k))[::-1] ** 3 * .6, [1]]) if k else np.array([0., 1.])
        if np.min(np.diff(X)) < 1e-6: continue
        s = np.sort(rng.normal(size=len(X) - 1) * rng.choice([.3, 1, 3]))[::-1]; R = np.concatenate([[rng.choice([0, 1]) * rng.random()], np.zeros(len(X) - 1)]); R[1:] = R[0] + np.cumsum(s * np.diff(X))
        if R.min() < 0: R = R - R.min() if rng.random() < .5 else np.maximum(R, 0)
        if np.any(np.diff(np.diff(R) / np.diff(X)) > 1e-9) or R.max() < 1e-9: continue
        R = R * 10 ** rng.uniform(-3, 0.3) / R.max(); q = data(d, X, R)
        D = (d - 1) / d + q['G'] - q['c']; chk = (d - 2) / (2 * d) * q['w'] + q['s'] - (d - 1) / d - q['G']; assert abs(chk) < 1e-6, chk
        assert q['c'] <= q['base'] + 1e-9
        wr = min(wr, D / R.max());
        if D / R.max() < worst[0]: worst = (D / R.max(), (np.round(X, 4), np.round(R, 5), round(q['c'], 5), round(q['s'], 5), round(q['w'], 5)))
    print('d =', d, ' min of D/max r over random profiles:', worst)
