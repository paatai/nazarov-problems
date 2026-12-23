# Curated by Paata Ivanisvili
"""Checks of the pair stored in pair_data.npz at directions that were not used to compute it.
(A) M_{K_2} - M_{K_1} in double-double arithmetic (Lemma 2.3), at random x = 1 - <u,e>^2; the same with zeta switched off near the pole -e.
(B) P_{K_2} - P_{K_1} from the support functions restricted to u^perp: P(u) = (1/2) int_0^{2 pi} (g^2 - g'^2), g(phi) = H(sqrt(x) cos phi); 40 digits.
(C) M from the raw geometry: the plane is cut with the surface (X(y), sqrt(1-y^2) p(y)), the area is (1/2) int rho^2 dpsi in polar coordinates of the plane,
    maximised over the parallel planes; extended precision; no formula for sections of the paper is used."""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
from pair_r3 import *
Z = np.load('pair_data.npz'); y0 = float(Z['y0']); n = int(Z['n']); S = Setup(y0, list(Z['edges']), n, 28); zc = DD(Z['zh'], Z['zl']); B1 = Body(S, Z['h']); B2 = Body(S, Z['h'], zc); B3 = Body(S, Z['h'], zc, oneside=True)
yy = np.concatenate([np.linspace(1e-3, y0, 400), np.linspace(y0, 1, 3000)]); kk = np.clip(np.searchsorted(S.e, yy, side='right') - 1, -1, S.K - 1)
for name, B in (('K_1', B1), ('K_2', B2)):
    v = [B.point(yy, sg, kk, False) for sg in (1, -1)]; print(name, 'principal radii of curvature: p in [%.4f, %.4f], q in [%.4f, %.4f]' % (min(a[0].min() for a in v), max(a[0].max() for a in v), min(a[2].min() for a in v), max(a[2].max() for a in v)))
rng = np.random.default_rng(20261222); x = np.sort(np.concatenate([rng.uniform(0.05, 0.56, 8), rng.uniform(0.563, 1, 60), [0.5625, 0.58, 0.9999, 1.0]]))
t1, s1 = section(B1, x, True); t2, s2 = section(B2, x, True); t3, s3 = section(B3, x, True); d = np.abs((s2 - s1).h); o = np.abs((s3 - s1).h)
print('(A) %d directions: max |M_2 - M_1| = %.2e (at x = %.4f);  with the change near one pole only: max |M_3 - M_1| = %.3e' % (len(x), d.max(), x[d.argmax()], o.max()))
for a in range(0, len(x), 8): print('    x = %.5f  M_1 = %.15f  M_2-M_1 = %+.1e   one-sided change %+.2e' % (x[a], s1.h[a], (s2 - s1).h[a], (s3 - s1).h[a]))
# (B)
F = lambda c: [[mp.mpf(float(a)) + mp.mpf(float(b)) for a, b in zip(r, q)] for r, q in zip(c.h, c.l)]
cz, cp, cm = F(B2.z), F(B2.Wp), F(B2.Wm); hh = [mp.mpf(float(v)) for v in B1.h]; ed = [mp.mpf(float(v)) for v in S.e]
def mp_clen(c, t):
    b1 = b2 = mp.mpf(0)
    for a in reversed(c[1:]): b1, b2 = 2 * t * b1 - b2 + a, b1
    return t * b1 - b2 + c[0]
def Hp(Y, two):      # H(Y), H'(Y)
    y = abs(Y); H = 1 + sum(c * Y ** (2 * j + 3) for j, c in enumerate(hh)); p = 1 - sum((2 * j + 2) * c * Y ** (2 * j + 3) for j, c in enumerate(hh))
    if y < mp.mpf('0.01'): return H, sum((2 * j + 3) * c * Y ** (2 * j + 2) for j, c in enumerate(hh))
    if two and y > ed[0]:
        k = max(i for i in range(S.K) if y >= ed[i]); t = (2 * y - ed[k] - ed[k + 1]) / (ed[k + 1] - ed[k]); H -= y * mp_clen((cp if Y > 0 else cm)[k], t); p = mp.sqrt(p * p + (1 if Y > 0 else -1) * mp_clen(cz[k], t))
    return H, (H - p) / Y
gx, gw = gauss(24); GX = [mp.mpf(float(a)) + mp.mpf(float(b)) for a, b in zip(gx.h, gx.l)]; GW = [mp.mpf(float(a)) + mp.mpf(float(b)) for a, b in zip(gw.h, gw.l)]
def P(x, two):
    rx = mp.sqrt(mp.mpf(x)); br = [-e for e in reversed(ed) if e < rx] + [mp.mpf(0)] + [e for e in ed if e < rx]; ph = [mp.pi] + [mp.acos(b / rx) for b in br] + [mp.mpf(0)]; tot = mp.mpf(0)
    for a, b in zip(ph[1:], ph[:-1]):
        for g, w in zip(GX, GW): f = (a + b) / 2 + (b - a) / 2 * g; c, s = mp.cos(f), mp.sin(f); H, D = Hp(rx * c, two); tot += w * (b - a) / 2 * (H * H - mp.mpf(x) * s * s * D * D)
    return tot
print('(B) projections'); 
for xx in (0.6, 0.8, 0.95, 1.0): p1, p2 = P(xx, False), P(xx, True); print('    x = %.2f  P_1 = %s  P_2-P_1 = %s' % (xx, mp.nstr(p1, 20), mp.nstr(p2 - p1, 3)), flush=True)
# (C)
LD = np.longdouble; ce = lambda c: c.h.astype(LD) + c.l.astype(LD); hz = B1.h.astype(LD); C3 = {1: None, 2: (ce(B2.z), ce(B2.dz), ce(B2.Wp), ce(B2.Wm)), 3: (ce(B2.z), ce(B2.dz), ce(B2.Wp), ce(B2.Wm))}
def surf(Y, b):       # X(Y), rho(Y)^2 and derivatives with respect to Y; b = 1, 2 or 3 (one-sided)
    y2 = Y * Y; j = np.arange(1, 5); H = 1 + sum(hz[i - 1] * Y ** (2 * i + 1) for i in j); p = 1 - sum(2 * i * hz[i - 1] * Y ** (2 * i + 1) for i in j); dp = -sum(2 * i * (2 * i + 1) * hz[i - 1] * Y ** (2 * i) for i in j)
    y = np.abs(Y); sg = np.where(Y > 0, 1, -1); m = (y > S.e[0]) & ((b == 2) | (Y > 0)) if b > 1 else np.zeros_like(y, bool)
    X = Y * H + (1 - y2) * sum((2 * i + 1) * hz[i - 1] * Y ** (2 * i) for i in j)
    if m.any():
        k = np.clip(np.searchsorted(S.e, y[m].astype(float), side='right') - 1, 0, S.K - 1); t = (y[m] - S.mid[k]) / S.hw[k]; out = []
        for c in C3[b][:2] + (None,):
            if c is None: cc = np.where((sg[m] > 0)[:, None], C3[b][2][k], C3[b][3][k])
            else: cc = c[k]
            b1 = b2 = 0 * t
            for q in range(cc.shape[1] - 1, 0, -1): b1, b2 = 2 * t * b1 - b2 + cc[:, q], b1
            out.append(t * b1 - b2 + cc[:, 0])
        z, dz, W = out; pn = np.sqrt(p[m] ** 2 + sg[m] * z); dn = (p[m] * dp[m] + dz / 2) / pn; X[m] = X[m] - sg[m] * W - (1 - y2[m]) * (pn - p[m]) / Y[m]; p = p.copy(); dp = dp.copy(); p[m] = pn; dp[m] = dn
    q = p - (1 - y2) * dp / np.where(Y == 0, 1, Y); return X, (1 - y2) * p * p, q, -2 * Y * p * q
def area(x, tau, b, M=6000):
    x = LD(x); s = np.sqrt(1 - x); rx = np.sqrt(x); t = s * tau; psi = (np.arange(M, dtype=LD) + LD(0.5)) * (8 * np.arctan(LD(1)) / M); c, sn = np.cos(psi), np.sin(psi)
    Y = rx * c; r = np.ones(M, LD)        # start: unit ball
    for _ in range(9):
        X, R2, q, dR2 = surf(np.clip(Y, -1, 1), b); al = r * c; f1 = X - (t * s + al * rx); w = t * rx - al * s; f2 = R2 - w * w - r * r * sn * sn
        a11, a12, a21, a22 = q, -c * rx, dR2, 2 * w * c * s - 2 * r * sn * sn; de = a11 * a22 - a12 * a21; Y = Y - (f1 * a22 - a12 * f2) / de; r = r - (a11 * f2 - a21 * f1) / de
    return (r * r).sum() * (4 * np.arctan(LD(1)) / M)
def Mgeo(x, tau, b):
    h = 2e-3; ts = np.array([-2, -1, 0, 1, 2]); A = np.array([area(x, LD(tau) + k * LD(h), b) for k in ts]); c0 = A[2]; c1 = (A[0] - 8 * A[1] + 8 * A[3] - A[4]) / 12; c2 = (-A[0] + 16 * A[1] - 30 * A[2] + 16 * A[3] - A[4]) / 24; u = -c1 / (2 * c2); return c0 + c1 * u + c2 * u * u, u * h
print('(C) raw geometry (polar coordinates in the cutting plane)')
for xx in (0.4, 0.62, 0.75, 0.9, 0.98):
    i = section(B1, np.array([xx]), True); m1, e1 = Mgeo(xx, i[0][0], 1); m2, e2 = Mgeo(xx, i[0][0], 2); m3, e3 = Mgeo(xx, i[0][0], 3)
    print('    x = %.2f  M_1 = %.16f (formula of Lemma 2.3: %.16f)  M_2-M_1 = %+.1e   one-sided %+.3e' % (xx, m1, i[1].h[0], m2 - m1, m3 - m1), flush=True)
# (D) not congruent
Yg = np.linspace(-1, 1, 41); H1 = np.array([float(Hp(mp.mpf(v), False)[0]) for v in Yg]); H2 = np.array([float(Hp(mp.mpf(v), True)[0] - Hp(mp.mpf(v), False)[0]) for v in Yg]); print('(D) max |H_2 - H_1| = %.3e' % np.max(np.abs(H2)))
fit = lambda f: np.max(np.abs(f - Yg * (Yg @ f) / (Yg @ Yg))); print('    distance of H_2(y) - H_1(y) from the linear functions b y: %.3e;  of H_2(y) - H_1(-y): %.3e' % (fit(H2), fit(H2 + H1 - H1[::-1])))
