# Curated by Paata Ivanisvili
"""Consistency tests of n4_verify.py on records of a certificate file.
(1) exact: the matrix used in the verification equals the quadratic polynomial D of Test pd, evaluated directly from the printed formulas
    (l. 420-421, 435-438, 494-495) at random rational (x,c-endpoint,d,t,Y).
(2) numerical: <Q> + B U >= sum_j q_j V_j for zonal functions with Pi_2 f^2 = 0 (spectral lower bound, l. 440-445).
(3) numerical: <I> + B U <= 0 for bodies of revolution with z = c/h (inequality (I), l. 423-430), using the grid functions of the record.
(4) numerical: axial identities (axes), the a_2-identity (l. 471-475), the circle inequality (circle) on explicit bodies.
usage: n4_selftest.py certs.json [number of records]"""
import json, sys, random, numpy as np
from flint import fmpq
import n4_verify as V, n4_geom as G, n4_axial as AX
random.seed(7); R = json.load(open(sys.argv[1]))['records']; NR = int(sys.argv[2]) if len(sys.argv) > 2 else 6
pick = [R[i] for i in sorted(set(np.linspace(0, len(R) - 1, NR).astype(int)))]
rq = lambda a, b: a + (b - a) * fmpq(random.randint(1, 9999), 10000)
nbad = 0
for r in pick:
    o = V.decode(r); g = G.box_geom(*o['box'], r0=o.get('r0')); S, E, F, FE, xs = o['S'], o['E'], o['F'], o['FE'], o['xs']; cs = [g['cm'], g['cp']]; eps = o['eps']
    Gs = o['ax']['G'] if 'ax' in o else [fmpq(0)] * 2; q3 = o['ax']['q'] if 'ax' in o else fmpq(0); zl = V.zlow(g, xs, o['J'])
    for _ in range(12):
        i = random.randrange(len(xs) - 1); e = random.randrange(2); x = rq(xs[i], xs[i + 1]); d, t, Y = (rq(fmpq(-2), fmpq(2)) for _ in range(3)); c = cs[e]; la = (x - xs[i]) / (xs[i + 1] - xs[i])
        f = {k: F[k][i] * (1 - la) + F[k][i + 1] * la for k in F}
        if 'phi' in F: h = xs[i + 1] - xs[i]; f['psi'] = F['psi'][i] + h * (F['phi'][i] * (la - la * la / 2) + F['phi'][i + 1] * la * la / 2)
        fe = {k: FE[e][k][i] * (1 - la) + FE[e][k][i + 1] * la for k in FE[e]}; s = E[e]; zlo = zl[i][0] * (1 - la) + zl[i][1] * la
        z = 1 + d; w = c * x - z; rho = 1 / x; X = rho**3 - 1; g_ = rho**6; ag = g_ - 1 - 2 * X; H, L, u, v = g['H'], g['L'], g['u'], g['v']; K2 = 9 * (v**3 - 1) / 4
        I_ = f['eta'] * z * w - 3 * x * (f['b'] * w + f['y']) - f['Hx'] * (1 / L**2 - x * x) + (-f['psi'] + f['N'] * d) * t
        M0 = S['U1'] * (rho**4 - c / g['Cp']) + S['U2'] * (c / g['Cm'] - rho**4) + s['W1'] * (g_ - u * u * rho**4) + s['W2'] * (v * v * rho**4 - g_)
        Q_ = S['As'] * X**2 + S['R'] * X * d + S['Ts'] * X * t - S['Ds'] * d * d + S['Es'] * d * t - S['Fs'] * t * t - S['Gs'] * Y * Y + 2 * Y * (S['Ps'] * X + S['Qd'] * d + S['Ws'] * t + s['Js'] * (g_ - 1) + s['Os']) \
            + s['hX'] * X + s['hd'] * d + s['ht'] * t + M0 + S['Z'] * K2 * ag
        SS = 1 + 2 * H * H * x * x
        D = I_ - Q_ + eps * S['th'] + Gs[e] - 3 * q3 * X * X - (f['a0'] + f['ga'] * (z - zlo)) * w - fe['mu'] * (z - zlo) - fe['nu'] * (g['zp'] - z) - fe['be'] * (SS * z - t)
        P = [p(x) if hasattr(p, 'degree') else p for p in V.entries(S, E, F, FE, xs, g, cs, Gs, eps, q3, zl, i, e)]; k = x**6
        D2 = P[0] / k**2 + 2 * (P[1] * d + P[2] * t + P[3] * Y) / k + P[4] * d * d + 2 * P[5] * d * t + 2 * P[6] * d * Y + P[7] * t * t + 2 * P[8] * t * Y + P[9] * Y * Y
        if D != D2: nbad += 1
print('(1) direct formula = matrix form at', 12 * len(pick), 'random points; mismatches:', nbad)

# ---- numerical part
Nq = 4001; ph = (np.arange(Nq) + .5) * np.pi / Nq; W = 2 / np.pi * np.sin(ph)**2 * np.pi / Nq; av = lambda f: float((W * f).sum()); Uj = lambda j: np.sin((j + 1) * ph) / np.sin(ph)
fl = lambda q: float(q)
def ev(o, g, x):
    xs = np.array([fl(t) for t in o['xs']]); f = {k: np.interp(x, xs, [fl(t) for t in o['F'][k]]) for k in o['F']}
    if 'phi' in o['F']:
        i = np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2); h = xs[i + 1] - xs[i]; la = (x - xs[i]) / h; p = np.array([fl(t) for t in o['F']['psi']]); q = np.array([fl(t) for t in o['F']['phi']]); f['psi'] = p[i] + h * (q[i] * (la - la**2 / 2) + q[i + 1] * la**2 / 2)
    return f
rng = np.random.default_rng(3); w2 = []; w3 = []
for r in pick:
    o = V.decode(r); g = G.box_geom(*o['box'], r0=o.get('r0')); S = {k: fl(v) for k, v in o['S'].items()}; E = [{k: fl(v) for k, v in e.items()} for e in o['E']]; gf = {k: fl(v) for k, v in g.items()}
    J = np.arange(2, 13, 2)
    for _ in range(3):                                    # (2) f = 1 + sum a_j U_j with <f^2 U_2> = 0
        a = rng.normal(size=len(J)) * .02; lo, hi = -.3, .3
        F2 = lambda a2: av((1 + a2 * Uj(2) + sum(a[k] * Uj(J[k]) for k in range(1, len(J))))**2 * Uj(2))
        for _ in range(60):
            m = (lo + hi) / 2
            if F2(m) > 0: hi = m
            else: lo = m
        a[0] = lo; X = sum(a[k] * Uj(J[k]) for k in range(len(J))); rho = (1 + X)**(1 / 3); rj = (-1.0)**(J // 2) / (J + 1); d = sum(a[k] * rj[k] * Uj(J[k]) for k in range(len(J))); t = sum(-J[k] * (J[k] + 2) * a[k] * rj[k] * Uj(J[k]) for k in range(len(J))); Y = a[0] * Uj(2)
        A = av(rho**4); s2 = av(rho**6) / A; v3 = max(gf['v'], np.sqrt(s2))**3; K2 = 9 * (v3 - 1) / 4; ag = X * X; e = E[0]; g_ = rho**6
        # M_0 has mean >= 0 by the parameter box; here it is replaced by 0, and K2 is taken for the actual body (<a_g> = A s^2 - 1 <= s^3-1 holds for bodies; use max)
        K2 = max(K2, 9 * av(ag) / 4)
        Q_ = S['As'] * X**2 + S['R'] * X * d + S['Ts'] * X * t - S['Ds'] * d * d + S['Es'] * d * t - S['Fs'] * t * t - S['Gs'] * Y * Y + 2 * Y * (S['Ps'] * X + S['Qd'] * d + S['Ws'] * t + e['Js'] * (g_ - 1) + e['Os']) + e['hX'] * X + e['hd'] * d + e['ht'] * t + S['Z'] * K2 * ag
        q, sg = V.spectral(o['S'], o['eps']); U = sum(J[k] * (J[k] + 2) * a[k]**2 for k in range(len(J))); lhs = av(Q_) + S['B'] * U; rhs = sum(fl(q[int(J[k])]) * a[k]**2 for k in range(len(J))); w2.append((lhs - rhs) / max(1e-12, abs(rhs)))
    for p in (2.05, 2.2, 2.4):                            # (3) bodies |x_1|^p + |x'|^p <= b^p; h^q = b^q(|cos|^q + sin^q)
        q_ = p / (p - 1); C, Sn = abs(np.cos(ph)), np.sin(ph); N1 = (C**p + Sn**p)**(1 / p); N2 = (C**q_ + Sn**q_)**(1 / q_); L, H = gf['L'], gf['H']; b = max(L * N1.max(), L / N2.min()) * 1.0001
        if b / N1.min() > H or b * N2.max() > H: continue
        x = N1 / b; h = b * N2; c = (gf['cm'] + gf['cp']) / 2; z = c / h; dph = ph[1] - ph[0]; D1 = lambda f: np.gradient(f, dph); x1, z1 = D1(x), D1(z); t = D1(np.sin(ph)**2 * z1) / np.sin(ph)**2; f = ev(o, g, x); w = c * x - z
        I_ = f['eta'] * z * w - 3 * x * (f['b'] * w + f['y']) - f['Hx'] * (1 / L**2 - x * x) + (-f['psi'] + f['N'] * (z - 1)) * t; U = av((3 * x**-4.0 * x1)**2); w3.append(av(I_) + S['B'] * U)
print('(2) min of (<Q>+BU - sum q_j V_j)/|sum|:', '%.2e' % min(w2), '(should be >= -1e-6)'); print('(3) max of <I> + B U over bodies:', '%.3e' % max(w3), '(should be <= 0);', len(w3), 'cases')
# (4) axial facts on bodies of revolution about e with f normalised to mean 1
wo = 0; cube = []
for p in (2.2, 3.0, 1.7):
    q_ = p / (p - 1); C, Sn = abs(np.cos(ph)), np.sin(ph); N1 = (C**p + Sn**p)**(1 / p); f = N1**-3.0; k = av(f); f = f / k; rho = f**(1 / 3); a = {j: av((f - 1) * Uj(j)) for j in range(2, 161, 2)}
    eq = f[np.argmin(abs(ph - np.pi / 2))]; print('(4) p =', p, ' z(e)-1 = %.6f' % (eq - 1), ' sum (-1)^(j/2) a_j = %.6f' % sum((-1)**(j // 2) * a[j] for j in a), end=';  ')
    L, H = rho.min(), rho.max(); Ds = 3 + 12 * H**3 * (H * H / L**2 - 1) / (H**3 - L**3); worst = 1e9
    # K0 = polar has support 1/rho; |grad x|^2 <= Lh^-2 - x^2 with Lh = min h = min rho
    for P, h_ in ((21, 1), (19, 3), (2, 1), (24, 8), (5, 1)):
        M, SS = AX.rows(P, h_); s1 = sum(fl(M[j // 2 - 1]) * a[j] for j in a) - (L**3 - 1); s2 = sum((Ds * fl(M[j // 2 - 1]) - fl(SS[j // 2 - 1])) * a[j] for j in a) - (-Ds + (Ds - 3) * L**3); worst = min(worst, s1, s2)
    print('min slack of (circle): %.4f' % worst)
X = None
b = rng.normal(size=8) * .03; a = np.concatenate([[0], b]); f0 = lambda a2: 1 + a2 * Uj(2) + sum(b[k] * Uj(2 * k + 4) for k in range(8)); lo, hi = -.3, .3
for _ in range(60):
    m = (lo + hi) / 2
    if av(f0(m)**2 * Uj(2)) > 0: hi = m
    else: lo = m
X = f0(lo) - 1; aa = [0.0] + [av(X * Uj(2 * i)) for i in range(1, 14)]; print('    a_2 + 3V/2 = %.8f, half sum of squares = %.8f (equal for zonal X)' % (aa[1] + 1.5 * av(X * X), .5 * sum((aa[i] - aa[i + 1])**2 for i in range(13))))
