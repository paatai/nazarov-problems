# Curated by Paata Ivanisvili
"""Hostile audit A3: floating point tests (evidence only) with bodies of R^6 with the symmetry O(5) and with ellipsoids.
(1) Proposition 3 and its steps for ellipsoids (they are solutions) in many positions, with random M, gamma and the largest P allowed by (H); V(1+pi) is computed in the two parametrisations of the proof.
(2) Isotropic bodies: (F2)-(F8), Lemma 10 pointwise, Lemma 11 for g = omega - cQ - k and y - c'Q - k', Lemma 12, (4.1); then every inequality of Section 5 in the cell of the certificate file that contains (lambda, N):
    (H) with the tables, E Psi >= D_1, v(1 + E M - E gamma) <= 1 + D_T, and log(1 + E Psi) - log v - log(1 + E M - E gamma) > 0 (the opposite of Proposition 3).
usage: attack6.py certificates.json output_of_verify6 number_of_bodies"""
import sys, json, re, numpy as np
sys.path.insert(0, '../code_audit_A')
from attack import Body, randprofile, hullq, gl, kap
from math import pi, sqrt, gamma, log, comb, acos
rng = np.random.default_rng(2026); n, m = 6, 5; W0 = {}
def ok(k, v): W0[k] = min(W0.get(k, 9e9), float(v))
G = lambda a: a ** 7 - 7 / 6 * a ** 6 + 1 / 6
def Gam(a, x): return np.where(a * x <= 1, G(a), a ** 7 * (1 - x) + (1 - x ** -6.) / 6)
tau = np.linspace(0, 1, 20001); Ij = lambda j: sum(comb(m, i) * (-1) ** i * tau ** i / (i + j + 1) for i in range(m + 1)); PHB = kap(5) / (kap(6) * sqrt(8)); MN, YN = 6 / sqrt(112) / PHB, 1 / sqrt(12) / PHB
PHI = np.maximum.accumulate(np.sqrt(Ij(2) / Ij(0)) / (2 * Ij(0)) / PHB); CHI = np.sqrt(Ij(0) / Ij(2))
def chi(y): i = np.searchsorted(PHI, y, side='right') - 1; return np.where(i >= 0, CHI[np.maximum(i, 0)], sqrt(3))
capm = lambda b: (12 * b - 8 * np.sin(2 * b) + np.sin(4 * b)) / (12 * pi); BG = np.linspace(0, pi, 200001); CG = capm(BG)
Lev = lambda mu, th: capm(min(pi, np.interp(mu, CG, BG) + th))
def ellipsoids():
    t, w = gl(600); W = w * (1 - t * t) ** 1.5; W /= W.sum(); worst = [9, 9, 0]
    for it in range(400):
        s = np.exp(rng.uniform(-1.3, 1.3)); h = np.sqrt(s * s * t * t + 1 - t * t); r = (t * t / s ** 2 + 1 - t * t) ** -.5; k = np.sum(W * r ** 5) ** -.2; h, r = k * h, k * r; a = 1 / h / np.sum(W / h); N = np.sum(W * r ** 6); s0 = N ** (1 / 6); v = N ** (5 / 6); x = h / s0
        de, be, C = rng.exponential(.02), rng.normal() * .3, rng.uniform(3.5, 12); st = np.sort(rng.uniform(.6, 1.8, 4)); dg = rng.exponential(.02, 4); gam = lambda z: sum(d / (1 + np.exp(-(z - q) * 12)) for d, q in zip(dg, st))
        M = lambda a: de + be * (a - 1) + C * (a - 1) ** 2; sh = max(0, np.max(a ** 7 * (1 - x) + (1 - x ** -6.) / 6 - M(a) + gam(x))); Mx = lambda a: M(a) + sh                                                    # M is raised until (H) holds with P = 0
        cst = np.mean(a * x); assert np.ptp(a * x) < 1e-9; frac = rng.uniform(0, 1); P = lambda z: np.maximum(0, (Mx(cst / z) - gam(z) - (1 - z ** -6.) / 6) * (cst / z) ** -7 - (1 - z)) * frac                    # a = cst/x for an ellipsoid; frac = 1: equality in (H)
        hn = k / (np.sqrt(t * t / s ** 4 + 1 - t * t) * (r / k));                              # h(nu) at the boundary point r w: k / |grad of the gauge|
        sec = r / hn; Psi = r ** 5 * (sec - 1) + r ** 5 * sec * P(hn / s0); left = 1 + np.sum(W * Psi)
        f = h ** -7.; f /= np.sum(W * f); V = N / np.sum(W * h * f); left2 = V * np.sum(W * f * (1 + P(x))); right = v * (1 + np.sum(W * (Mx(a) - gam(x)))); worst = [min(worst[0], right - left), min(worst[1], np.sum(W * a ** 7 * x) - 1), max(worst[2], abs(left / left2 - 1))]
    print('(1) 400 ellipsoids: smallest slack in Proposition 3: %.2e, in X >= 1: %.2e; V(1+pi) by dS_K and by (1.2): relative difference %.1e' % tuple(worst), flush=True)
def bodies(D, stat, num):
    P2 = lambda th: (6 * np.cos(th) ** 2 - 1) / 5; cnt = {}; lr = [9, 0]; mins = [9e9] * 3; tight = [0, 0]; TB = {}
    for it in range(num):
        K = Body(randprofile(rng.integers(1, 7)), n)
        if it % 4 == 1: g = np.linspace(0, pi / 2, 70); e = rng.uniform(.01, .35); j = rng.integers(2, 5); q = (1 + e * np.cos(2 * j * g) * rng.choice([-1, 1]))[:, None]; K = Body(hullq(np.abs(np.c_[np.cos(g), np.sin(g)] * q)), n)
        if it % 4 == 3: g = np.linspace(0, pi / 2, 70); p0 = np.c_[np.cos(g), np.sin(g)]; z = rng.uniform(1.03, 1.9); u = rng.choice([0, pi / 2, rng.uniform(0, pi / 2)]); K = Body(hullq(np.r_[p0, [[z * np.cos(u) + 1e-9, z * np.sin(u) + 1e-9]]]), n)                      # ball with a spike or a ridge
        try: K = K.isotropic()
        except Exception: continue
        T, W, r, h = K.grid(); E = lambda f: np.sum(W * f); x_, w_ = gl(120); psi = (x_ + 1) * pi / 4; wp = w_ * pi / 4 * np.sin(psi) ** 4 * 2 * gamma(3) / (sqrt(pi) * gamma(2.5)); t, wt = gl(400); ph = (t + 1) * pi / 4; wph = wt * np.cos(ph) ** 3; wph /= wph.sum()
        a = np.array([np.sum(wph * K.rho(np.arccos(np.sin(s) * np.sin(ph))) ** 5) for s in psi]); Pt = K.edges(); hs = np.max(np.outer(np.cos(psi), Pt[:, 0]) + np.outer(np.sin(psi), Pt[:, 1]), axis=1); rs = K.rho(psi); Eu = lambda f: np.sum(wp * f)
        N = E(r ** 6); lam = E(r ** 8) / N; s = sqrt(lam) / N; q = sqrt(lam / 8); s0 = N ** (1 / 6); v = N ** (5 / 6); V = E(r ** 6 / h); sec = r / h; x = hs / s0; lr = [min(lr[0], lam), max(lr[1], lam)]; ok('1-|E a-1|', 1 - abs(Eu(a) - 1)); ok('(F2) r', r.min() - sqrt(3 * lam / 8)); ok('(F2) R', sqrt(3.5 * lam) - r.max()); ok('(F3)', min(N - 1, sqrt(lam) - N)); ok('(F5)', min(a.min() * s - YN, MN - a.max() * s)); ok('(F6)', (hs / q - chi(a * s * (1 - 1e-6))).min())
        y2 = E((r ** 5 - 1) * P2(T)) * sqrt(20); ok('(F7)', (9 / 1225) * E((r ** 5 - 1) ** 2) + (1 / 25 - 9 / 1225) * y2 ** 2 - Eu((a - 1) ** 2)); ok('(F1)', 1 - abs(E((r ** 8 - 1) * P2(T)) * sqrt(20)))
        Xs = rng.uniform(1.02, 1.8); mu = E(r > Xs)
        for yv in rng.uniform(.75, 1, 4) * Xs: ok('Lemma 12', E(np.interp(T, psi, hs) >= yv - 2e-3) - (Lev(mu, acos(yv / Xs)) if mu > 1e-6 else 0) + 2e-3)
        cell = [i for i, c in enumerate(D) if 'range' not in c and c['cell'][0] <= lam <= c['cell'][1] and c['cell'][2] <= N <= min(c['cell'][3], sqrt(c['cell'][1]))]
        if lam < 1.003: cnt['region'] = cnt.get('region', 0) + 1; continue
        if not cell: print('   NO CELL for lambda %.6f, N %.6f' % (lam, N)); ok('cell found', -1); continue
        i = cell[0]; c = D[i]; la, lb, Na, Nb, rr, tf = c['cell']; Nb = min(Nb, sqrt(lb))
        if 'empty' in c: print('   BODY IN AN EMPTY CELL', i); ok('empty cell', -1); continue
        d, b, C = c['maj']; M = lambda a: d + b * (a - 1) + C * (a - 1) ** 2; sa, sb = Na ** (1 / 6), Nb ** (1 / 6)
        if i not in TB:                                                                       # own tables of gamma and P
            ag = np.linspace(YN / (sqrt(lb) / Na), MN * min(1, Nb / sqrt(la)), 6001); Hg = sqrt(la / 8) / sb * chi(ag * max(1, sqrt(la) / Nb)); ga = np.maximum.accumulate([max(0., (M(ag) - Gam(ag, np.maximum(Hg, 1 + .02 * j if j else 0))).min()) for j in range(61)]); xg = np.linspace(sqrt(3 * la / 8) / sb, 1, 801); PP = np.array([((M(ag) - ga[0] - (1 - z ** -6.) / 6) * ag ** -7. - (1 - z))[Hg <= z + 1e-12].min() for z in xg[1:]]); TB[i] = (ga, xg, np.minimum.accumulate(np.maximum(PP, 0)))
        ga, xg, PP = TB[i]; gm = lambda z: ga[np.clip(np.floor((z - 1) / .02 + 1e-9), 0, 60).astype(int)] * (z >= 1.02) + ga[0] * (z < 1.02); P = lambda z: np.where(z >= 1, 0, PP[np.clip(np.searchsorted(xg, z, side='left') - 1, 0, 799)])
        ok('(H)', (M(a) - gm(x) - (1 - x ** -6.) / 6 - a ** 7 * (1 - x + P(x))).min()); Psi = r ** 5 * (sec - 1) + r ** 5 * sec * P(r / sec / s0); r1 = max(rr * sa, sqrt(3 * la / 8)); k = r1 / (r1 + r); om = lambda z: sqrt(r1) * ((np.sqrt(z * (z + r1)) * (z / 2 - .75 * r1) + .75 * r1 ** 2 * np.log((np.sqrt(z) + np.sqrt(z + r1)) / sqrt(r1))) - (sqrt(1 + r1) * (.5 - .75 * r1) + .75 * r1 ** 2 * log((1 + sqrt(1 + r1)) / sqrt(r1))))
        S = 1 + np.linspace(0, 1, 401)[:, None] * (np.maximum(1, r / sqrt(3 * la / 8)) - 1); g = (S - 1 - k * (S * S - 1) + S * P(r / (sa * S))).min(0); ok('Lemma 10', (Psi - k * r ** 5 * (sec ** 2 - 1) - r ** 5 * g).min()); w = om(r); en = E(k * r ** 5 * (sec ** 2 - 1)); w2 = E(w * P2(T)) * sqrt(20); ok('(F8)', en - 32 * (E(w * w) - E(w) ** 2) + 20 * w2 ** 2)
        cc = c['p']; L = lambda z, F: np.where(abs(z) <= F, z * z, 2 * F * abs(z) - F * F); gw, gy = w - cc[0] * (r ** 8 - 1) - cc[1], r ** 5 - 1 - cc[2] * (r ** 8 - 1) - cc[3]; ok('Lemma 11 (omega)', E(L(gw, sqrt(20) * abs(w2) + 1e-12)) - w2 ** 2); ok('Lemma 11 (y)', E(L(gy, sqrt(20) * abs(y2) + 1e-12)) - y2 ** 2)
        st = stat[i]; ok('S_omega', st['S'][0] - abs(w2)); ok('S_y', st['S'][1] - abs(y2)); ok('b, b_', min(st['b'] + E(w), -E(w) - st['bp'])); D_ = E(Psi); e = Eu(M(a) - gm(x)); ok('E Psi - D1', D_ - st['D1']); ok('T', st['T'] - e); ok('1+D_T - v(1+E M-E gamma)', 1 + st['DT'] - v * (1 + e)); rev = log(1 + D_) - log(v) - log(1 + e); ok('opposite inequality', rev); cnt[st['kind']] = cnt.get(st['kind'], 0) + 1
        if st['kind'][0] == 'F': ok('opposite inequality minus certified bound', rev - st['EF'])
    print('(2) %d isotropic bodies, lambda in [%.5f, %.5f], cells hit: %s' % (num, lr[0], lr[1], cnt)); print('    smallest slack: ' + ', '.join('%s: %.1e' % kv for kv in W0.items()))
if __name__ == '__main__':
    print('# Curated by Paata Ivanisvili'); ellipsoids(); D = json.load(open(sys.argv[1])); stat = {}
    for l in open(sys.argv[2]):
        z = re.match(r'(\d+) (F|Fb|D1|D1b) lambda.*: N1 (\S+) b (\S+) b\' (\S+) S (\S+) (\S+) T (\S+) D1 (\S+) (?:> )?DT (\S+)(?: E F >= (\S+))?', l)
        if z: u = z.groups(); stat[int(u[0])] = dict(kind=u[1], b=float(u[3]) + 2e-6, bp=float(u[4]) - 2e-6, S=(float(u[5]) + 2e-6, float(u[6]) + 2e-6), T=float(u[7]) + 1e-6, D1=float(u[8]), DT=float(u[9]) + 1e-6, EF=float(u[10]) if u[10] else 0)
    bodies(D, stat, int(sys.argv[3]))
