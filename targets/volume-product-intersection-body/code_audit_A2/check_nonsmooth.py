"""Non-smooth bodies of revolution near the ball in R^n: polygonal meridians circumscribed about the body with log h = t (P_4 cos g + P_6 sin g),
tangents at irregular normal angles with gaps of the order sqrt(t)*size.  Compares D(IK)/D(K) with (3/(n+1))^2 and
D(K) with ||grad phi||^2 in the position phi_2 = 0.  Own code of the audit."""
import numpy as np
from numpy.polynomial import polynomial as Po
from scipy.interpolate import CubicSpline
from zonal import legendre_n
rng = np.random.default_rng(11)
gz, gw = np.polynomial.legendre.leggauss(6)


def body(n, beta, lh):
    """break points th_i (vertices) and phi there"""
    b, l = beta, lh
    # intersection of neighbouring tangents: l_i - log cos(th-b_i) = l_{i+1} - log cos(th-b_{i+1})
    A = np.exp(l)
    # x cos b + y sin b = A  (x along the axis)
    det = np.sin(b[1:] - b[:-1])
    X = (A[:-1] * np.sin(b[1:]) - A[1:] * np.sin(b[:-1])) / det
    Y = (A[1:] * np.cos(b[:-1]) - A[:-1] * np.cos(b[1:])) / det
    th = np.concatenate([[0.0], np.arctan2(Y, X), [np.pi / 2]])
    r = np.concatenate([[A[0] / np.cos(b[0])], np.hypot(X, Y), [A[-1] / np.cos(np.pi / 2 - b[-1])]])
    return th, np.log(r)


def quantities(n, beta, lh, P2, NT=2500, NA=1500, win=.15):
    th, lr = body(n, beta, lh)
    if np.any(np.diff(th) <= 1e-9):
        return None
    # quadrature on pieces for phi (between vertices) and psi (between normals)
    def nodes(br):
        m, h = (br[1:] + br[:-1]) / 2, (br[1:] - br[:-1]) / 2
        return (m[:, None] + h[:, None] * gz), h[:, None] * gw
    T, WT = nodes(th); phi = lh[:, None] - np.log(np.cos(T - beta[:, None])); dphi = np.tan(T - beta[:, None])
    wT = WT * np.sin(T) ** (n - 2); wT /= wT.sum()
    br = np.concatenate([[0.0], beta, [np.pi / 2]]); B, WB = nodes(br)
    psi = lr[:, None] + np.log(np.cos(B - th[:, None])); wB = WB * np.sin(B) ** (n - 2); wB /= wB.sum()
    mean = np.sum(wT * phi)
    phi2 = np.sum(wT * phi * Po.polyval(np.cos(T), P2)) / np.sum(wT * Po.polyval(np.cos(T), P2) ** 2)
    g2 = np.sum(wT * dphi ** 2)
    DK = -np.log(np.sum(wT * np.exp(n * (phi - mean)))) - np.log(np.sum(wB * np.exp(-n * (psi - mean))))
    # section function
    al = (np.arange(NA) + .5) / NA * np.pi / 2; tt = (np.arange(NT) + .5) / NT * np.pi / 2
    ws = np.sin(tt) ** (n - 3); ws /= ws.sum()
    ang = np.arccos(np.clip(np.sin(al)[:, None] * np.cos(tt), -1, 1))
    k = np.clip(np.searchsorted(th, ang.ravel()) - 1, 0, len(beta) - 1)
    ph = lh[k] - np.log(np.cos(ang.ravel() - beta[k])) - mean
    a = np.log(np.exp((n - 1) * ph).reshape(ang.shape) @ ws)
    m = int(NA * min(1, 1.3 * win))                 # reflection over more than 2 win, larger than the search window
    ex = np.concatenate([-al[:m][::-1], al, np.pi - al[-m:][::-1]]); ev = np.concatenate([a[:m][::-1], a, a[-m:][::-1]])
    cs = CubicSpline(ex, ev); d1 = cs.derivative()
    x = al.copy()
    lo, hi = x - win, x + win
    for _ in range(45):
        c = (lo + hi) / 2; up = d1(c) > np.tan(c - x); lo = np.where(up, c, lo); hi = np.where(up, hi, c)
    b = cs(lo) + np.log(np.cos(lo - x))
    wa = np.sin(al) ** (n - 2); wa /= wa.sum(); ma = wa @ a
    DI = -np.log(wa @ np.exp(n * (a - ma))) - np.log(wa @ np.exp(-n * (b - ma)))
    return dict(DK=DK, DI=DI, g2=g2, phi2=phi2, osc=lr.max() - np.min(lh))


def normalized(n, beta, lh, P2):
    """apply diag(1,..,1,tau) until phi_2 = 0; tangents x cos b + y sin b = A go to normals (cos b/tau, sin b)"""
    s = 0.0
    def tr(s):
        c, d = np.cos(beta) * np.exp(-s), np.sin(beta); q = np.hypot(c, d)
        return np.arctan2(d, c), lh - np.log(q)
    f = lambda s: quantities(n, *tr(s), P2, 40, 60)['phi2']
    s0, s1 = 0.0, 0.01; f0, f1 = f(s0), f(s1)
    for _ in range(12):
        if abs(f1 - f0) < 1e-14: break
        s0, s1, f0 = s1, s1 - f1 * (s1 - s0) / (f1 - f0), f1; f1 = f(s1)
    return tr(s1)


if __name__ == "__main__":
    for n in (3, 4, 6):
        P = legendre_n(n, 8); m2 = (3 / (n + 1)) ** 2
        for t in (0.03, 0.01, 0.003, 0.001):
            rows = []
            for rep in range(14):
                size = rng.choice([0.0, 0.05, 0.15, 0.4, 1.0, 2.0]); g = rng.choice([0, 0, 0, .5, 1.5]); sg = rng.choice([-1, 1])
                gap = max(size * np.sqrt(t), 0.004)
                M = int(np.ceil(np.pi / 2 / gap)); beta = (np.arange(M) + .5 + .45 * (2 * rng.random(M) - 1)) / M * np.pi / 2
                q = sg * t * (np.cos(g) * P[4] ); q = Po.polyadd(q, sg * t * np.sin(g) * P[6])
                lh = Po.polyval(np.cos(beta), q)
                be, l = normalized(n, beta, lh, P[2])
                r = quantities(n, be, l, P[2])
                if r is None: continue
                rows.append((r['DI'] / r['DK'], r['DK'] / r['g2'], r['g2'], r['DK'], gap / np.sqrt(t), r['phi2']))
            R = np.array(rows)
            i = R[:, 0].argmax()
            print(f"n={n} t={t:5.3f}: {len(R)} bodies, |phi_2|<={np.abs(R[:,5]).max():.0e}, D(K) in [{R[:,3].min():.1e},{R[:,3].max():.1e}]; largest D(IK)/D(K) = {R[i,0]:.4f} (facet size/sqrt t = {R[i,4]:.2f}), smallest {R[:,0].min():.4f}; (3/(n+1))^2 = {m2:.4f}; D(K)/|grad phi|^2 in [{R[:,1].min():.3f},{R[:,1].max():.3f}]")
