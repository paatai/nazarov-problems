# Curated by Paata Ivanisvili
# Numerical checks (floating point) for blind_reconstruction_A4.md.
#  1. law of <u, g lam g*>, g Haar in O(3), U(3), Sp(3), against formula (1.1);
#  2. Statement 2 for the unit ball, m = 1, 2, 4;  3. Statement 2 against a Monte Carlo integration in R^14 for a non-smooth body;
#  4. expansion (2.2) and Proposition 5.1 for that body;  5. random bodies: the quantities in Section 6.
import math, sys
import numpy as np
from math import gamma, pi, sqrt

rng = np.random.default_rng(11)


def qmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])


conj = lambda p: np.array([p[0], -p[1], -p[2], -p[3]])


def haar_moduli(m, M):
    """|g_ij|^2 for M Haar matrices; two orthonormal columns by Gram-Schmidt, the third column from the row sums"""
    V = np.zeros((2, 3, 4, M))
    V[:, :, :m] = rng.normal(size=(2, 3, m, M))
    v1 = V[0] / np.sqrt((V[0] ** 2).sum((0, 1)))
    ip = sum(qmul(conj(v1[i]), V[1][i]) for i in range(3))
    v2 = np.array([V[1][i] - qmul(v1[i], ip) for i in range(3)])
    v2 /= np.sqrt((v2 ** 2).sum((0, 1)))
    A, B = (v1 ** 2).sum(1), (v2 ** 2).sum(1)
    return np.array([A, B, 1 - A - B])                      # [column j][row i]


G, GW = np.polynomial.legendre.leggauss(40)


def angles():
    return (G + 1) * pi / 4, GW * pi / 4                     # nodes on (0, pi/2)


def grid(m, u):
    """nodes and weights for dx dy W^(m/2-1) on [0,a] x [0,b]  (x = a sin^2, y = b sin^2)"""
    a, b = u[0] - u[1], u[1] - u[2]
    th, wt = angles()
    x, y = a * np.sin(th) ** 2, b * np.sin(th) ** 2
    X, Y = np.meshgrid(x, y, indexing='ij')
    jx, jy = 2 * wt, 2 * wt                                  # dx = 2 sqrt(x(a-x)) dtheta
    P = np.sqrt(X * (a - X) * Y * (b - Y)) ** (m - 1) * ((a + Y) * (b + X)) ** (m / 2 - 1)
    return X, Y, np.outer(jx, jy) * P


def section(m, u, t, em, ep, zf, breaks=(), ne=24):
    """right side of Statement 2 without the constant C"""
    a, b = u[0] - u[1], u[1] - u[2]
    X, Y, WW = grid(m, u)
    pts = sorted({em, 0.0, ep, *[q for q in breaks if em < q < ep]})
    n1, w1 = np.polynomial.legendre.leggauss(ne)
    tot = 0.0
    for p, q in zip(pts[:-1], pts[1:]):
        for e, we in zip((n1 + 1) / 2 * (q - p) + p, w1 * (q - p) / 2):
            l = sqrt(1.5) * e
            T = t + 2 * l * u[1]
            g = (T + 2 * l * X) * (T - 2 * l * Y) / (X + Y) ** 2
            P = zf(e) / 2
            if m == 4:
                I = np.where(g < P, P ** 6 / 6 - g * P ** 5 / 5 + np.maximum(np.minimum(g, P), 0) ** 6 / 30, 0)
            elif m == 2:
                I = np.where(g < P, (P ** 3 - np.maximum(np.minimum(g, P), 0) ** 3) / 3, 0)
            else:
                v = np.sqrt(np.maximum(P - g, 0)); w = np.sqrt(np.maximum(-g, 0))
                I = np.where(g < P, 2 / 3 * (v ** 3 - w ** 3) + 2 * g * (v - w), 0)
            tot += we * (WW * I).sum()
    return tot / (a * b * (a + b)) ** (m - 1)


part = sys.argv[1]
if part == 'law':
    for m in (1, 2, 4):
        u = np.array([0.7, 0.1, -0.8]); u /= sqrt((u ** 2).sum())
        xi, eta = 0.9, 0.35
        lam = np.array([xi / sqrt(2) - eta / sqrt(6), 2 * eta / sqrt(6), -xi / sqrt(2) - eta / sqrt(6)])
        M = 1500000
        mod = haar_moduli(m, M)
        Ys = sum(lam[j] * sum(u[i] * mod[j][i] for i in range(3)) for j in range(3))
        X, Y, WW = grid(m, u)
        l = sqrt(1.5) * eta
        c = -np.cos((G + 1) * pi / 2); wc = GW * pi / 2 * np.sin((G + 1) * pi / 2) ** (m - 1)
        val = -l * (2 * u[1] + X - Y)[..., None] + xi / sqrt(2) * (X + Y)[..., None] * c
        den = WW[..., None] * (X + Y)[..., None] * wc
        norm = den.sum()
        cm = gamma(1.5 * m) / gamma(m / 2) ** 3 / ((u[0] - u[1]) * (u[1] - u[2]) * (u[0] - u[2])) ** (m - 1)
        cc = gamma(m / 2 + .5) / gamma(.5) / gamma(m / 2)
        print('m = %d: total mass of the density %.8f' % (m, norm * cm * cc))
        for nm, fn in (('Y^2', lambda v: v ** 2), ('Y^3', lambda v: v ** 3), ('Y^4', lambda v: v ** 4), ('|Y|', abs), ('(Y-0.3)_+', lambda v: np.maximum(v - .3, 0))):
            s = fn(Ys)
            print('    E %-10s formula %.6f   Haar sample %.6f +- %.6f' % (nm, (den * fn(val)).sum() / norm, s.mean(), s.std() / sqrt(M)))
if part == 'ball':
    for m in (1, 2, 4):
        n = 3 * m + 1
        ref = None
        for u in ((0.7, 0.1, -0.8), (0.75, -0.2, -0.55), (1, 0, -1)):
            u = np.array(u, float); u /= sqrt((u ** 2).sum())
            for t in (0.0, 0.3, 0.7):
                r = section(m, u, t, -.5, .5, lambda e: 1 - 4 * e * e, ne=40) / (1 - t * t) ** (n / 2)
                ref = ref or r
                print('m = %d u = %s t = %.1f: formula/(1-t^2)^(n/2), relative to the first value: %.6f' % (m, np.round(u, 3), t, r / ref), flush=True)
# body K = {l_min >= -1, l_max <= c}: xi = min(sqrt2 - eta/sqrt3, c sqrt2 + eta/sqrt3)
c0 = 1.2
XI = lambda e: np.minimum(sqrt(2) - e / sqrt(3), c0 * sqrt(2) + e / sqrt(3))
XP = lambda e: np.where(sqrt(2) - e / sqrt(3) < c0 * sqrt(2) + e / sqrt(3), -1 / sqrt(3), 1 / sqrt(3))
EM, EP = -c0 * sqrt(2) / (sqrt(3) + 1 / sqrt(3)), sqrt(2) / (sqrt(3) + 1 / sqrt(3))
EB = sqrt(2) * (1 - c0) * sqrt(3) / 2
ZF = lambda e: XI(e) ** 2 - 3 * e * e
U14 = lambda ee: np.array([math.cos(ee) / sqrt(2) - math.sin(ee) / sqrt(6), 2 * math.sin(ee) / sqrt(6), -math.cos(ee) / sqrt(2) - math.sin(ee) / sqrt(6)])
kap = lambda n: pi ** (n / 2) / gamma(n / 2 + 1)
Cconst = lambda: kap(13) / section(4, U14(0.0), 0.0, -.5, .5, lambda e: 1 - 4 * e * e, ne=30)
if part == 'mc':
    C = Cconst()
    for u, t in (((0.7, 0.1, -0.8), 0.0), ((0.7, 0.1, -0.8), 0.5), ((0.75, -0.3, -0.45), -0.4), ((0.72, 0.25, -0.97), 0.8)):
        u = np.array(u, float); u /= sqrt((u ** 2).sum())
        fo = C * section(4, u, t, EM, EP, ZF, breaks=(EB,), ne=40)
        w = np.array([u[1] - u[2], u[2] - u[0], u[0] - u[1]]); w /= sqrt((w ** 2).sum())
        M = 2000000
        R = rng.normal(size=(13, M)); R /= np.sqrt((R ** 2).sum(0))
        dg = w[:, None] * R[0]
        qa, qb, qc = R[1:5] / sqrt(2), R[5:9] / sqrt(2), R[9:13] / sqrt(2)     # x12, x13, x23
        na, nb, nc = (qa ** 2).sum(0), (qb ** 2).sum(0), (qc ** 2).sum(0)
        re3 = qmul(qmul(qa, qc), conj(qb))[0]
        lo, hi = np.zeros(M), np.full(M, 4.0)
        for _ in range(36):
            r = (lo + hi) / 2
            d = t * u[:, None] + r * dg
            det = d[0] * d[1] * d[2] + 2 * r ** 3 * re3 - r * r * (d[0] * nc + d[1] * nb + d[2] * na)
            nn = (d ** 2).sum(0) + 2 * r * r * (na + nb + nc)
            rr = np.sqrt(nn / 6) + 1e-300
            ph = np.arccos(np.clip(det / 2 / rr ** 3, -1, 1)) / 3
            ins = (2 * rr * np.cos(ph) < c0) & (2 * rr * np.cos(ph + 2 * pi / 3) > -1)
            lo, hi = np.where(ins, r, lo), np.where(ins, hi, r)
        s = kap(13) * lo ** 13
        print('u = %s t = %.1f: Statement 2: %.4f   Monte Carlo in R^14: %.4f +- %.4f' % (np.round(u, 3), t, fo, s.mean(), s.std() / sqrt(M)), flush=True)
if part == 'proj':                                           # A_K(q), P_K(q) for the same body: formulas of Section 3 and Monte Carlo
    n1, w1 = np.polynomial.legendre.leggauss(60)
    E = np.concatenate([(n1 + 1) / 2 * (q - p) + p for p, q in ((EM, EB), (EB, EP))]); WE = np.concatenate([w1 * (q - p) / 2 for p, q in ((EM, EB), (EB, EP))])
    I = lambda v: (WE * v).sum()
    ball = 2 * (lambda e, w: (w * (1 - 4 * e * e) ** 5 * (5 - 4 * e * e)).sum())((n1 + 1) / 4, w1 / 4)
    UU = 64 * kap(13) / ball                                 # U from the unit ball
    Z, X = ZF(E), XI(E)
    ta, sg = -XP(E), E / X
    AF = UU / 64 * I(Z ** 5 * (5 * X * X + E * E))
    DF = UU / 3 * I(Z ** 4 * X ** 4 * (ta - sg) ** 2 * (66 - 9 * (ta ** 2 + 2 * ta * sg + 3 * sg ** 2)) / 640)
    LB = UU / 40 * I(X ** 2 * Z ** 4 * (X * XP(E) + E) ** 2)
    M = 150000
    R = rng.normal(size=(13, M)); R /= np.sqrt((R ** 2).sum(0))
    qd = np.array([1, 0, -1]) / sqrt(2); q2 = np.array([-1, 2, -1]) / sqrt(6)
    qa, qb, qc = R[1:5] / sqrt(2), R[5:9] / sqrt(2), R[9:13] / sqrt(2)
    na, nb, nc = (qa ** 2).sum(0), (qb ** 2).sum(0), (qc ** 2).sum(0)
    re3 = qmul(qmul(qa, qc), conj(qb))[0]

    def gauge(t, r):
        """gauge function of K at t q + r w"""
        d = qd[:, None] * t + q2[:, None] * R[0] * r
        det = d[0] * d[1] * d[2] + 2 * r ** 3 * re3 - r * r * (d[0] * nc + d[1] * nb + d[2] * na)
        rr = np.sqrt(((d ** 2).sum(0) + 2 * r * r * (na + nb + nc)) / 6) + 1e-300
        ph = np.arccos(np.clip(det / 2 / rr ** 3, -1, 1)) / 3
        return np.maximum(2 * rr * np.cos(ph) / c0, -2 * rr * np.cos(ph + 2 * pi / 3))
    # the projection of K has the gauge function  w -> min over t of gauge(t q + w)  (convex in t)
    lo, hi = np.full(M, -3.0), np.full(M, 3.0)
    gr = (sqrt(5) - 1) / 2
    for _ in range(45):
        t1, t2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
        le = gauge(t1, 1.0) < gauge(t2, 1.0)
        lo, hi = np.where(le, lo, t1), np.where(le, t2, hi)
    sA, sP = kap(13) * gauge(0 * lo, 1.0) ** -13, kap(13) * gauge((lo + hi) / 2, 1.0) ** -13
    for nm, fo, v in (('A_K(q)', AF, sA), ('P_K(q)', AF + DF, sP), ('(P_K-A_K)(q)', DF, sP - sA)):
        print('%-13s formula %.4f   Monte Carlo in R^14 %.4f +- %.4f' % (nm, fo, v.mean(), v.std() / sqrt(M)))
    print('lower bound of Statement 3 for (P_K-A_K)(q): %.4f' % LB)
if part == 'taylor':
    n1, w1 = np.polynomial.legendre.leggauss(60)
    E = np.concatenate([(n1 + 1) / 2 * (q - p) + p for p, q in ((EM, EB), (EB, EP))]); WE = np.concatenate([w1 * (q - p) / 2 for p, q in ((EM, EB), (EB, EP))])
    I = lambda v: (WE * v).sum()
    Z = ZF(E)
    A0 = I(Z ** 5); h = I(Z ** 5 * E) / A0; J = I(Z ** 4 * ((2 * E - h) ** 4 - 16 * E ** 4))

    def tay(e, t):
        S = math.sin(e)
        return I(5 / 48 * (3 - 4 * S * S) * Z ** 6 - (2 * t * t + 4 * t * E * S - E ** 2 * (1 - 4 * S * S)) * Z ** 5 + 5 * (t + 2 * E * S) ** 4 * Z ** 4 / (1 - 4 * S * S)) / math.cos(e) ** 3
    sec = lambda e, t: section(4, U14(e), t, EM, EP, ZF, breaks=(EB,), ne=30) * (7680 * sqrt(2))      # a/C'
    print('h = %.6f, A0 = %.6f' % (h, A0))
    for e, t in ((0, 0), (.05, 0), (.1, 0), (0, .05), (0, .1), (.05, .05), (.1, .1), (.1, -.1)):
        A, B = sec(e, t), tay(e, t)
        print('eps = %.2f t = %5.2f: section %.9f  expansion (2.2) %.9f  difference/(|eps|+|t|)^5 = %.3f' % (e, t, A, B, (A - B) / max(1e-9, (abs(e) + abs(t))) ** 5 if e or t else A - B), flush=True)
    for e in (.05, .1):
        S = math.sin(e); t0 = -h * S
        ts = np.linspace(t0 - .02, t0 + .02, 9)
        v = np.array([sec(e, t) for t in ts]); co = np.polyfit(ts - t0, v, 4)
        fine = np.linspace(-.02, .02, 4001); mx = np.polyval(co, fine).max()
        N = mx - sec(e, 0); Nf = (2 * h * h * A0 * S * S + 5 * J * S ** 4) / math.cos(e) ** 3
        print('eps = %.2f: N = %.10f, Proposition 5.1 %.10f, leading term only %.10f' % (e, N, Nf, 2 * h * h * A0 * S * S), flush=True)
if part == 'random':
    x0, w0 = np.polynomial.legendre.leggauss(24)
    t3 = 1 / sqrt(3)
    best = [0, 0, 0, 0]; err = 0
    for it in range(int(sys.argv[2])):
        k = rng.integers(1, 7)
        kk = rng.uniform(-t3, t3, k)
        if rng.random() < .3:
            kk = np.where(rng.random(k) < .5, np.sign(kk) * t3, kk)
        al = np.exp(rng.normal(0, rng.choice([.05, .2, .5]), k))
        if it == 0:
            kk, al, k = np.array([t3]), np.array([1.0]), 1                 # the triangle
        ep, em = min(al / (sqrt(3) - kk)), -min(al / (sqrt(3) + kk))
        br = {em, ep}
        for i in range(k):
            for j in range(i):
                if abs(kk[i] - kk[j]) > 1e-12:
                    e = (al[j] - al[i]) / (kk[i] - kk[j])
                    if em < e < ep:
                        br.add(e)
        br = sorted(br)
        E = np.concatenate([(x0 + 1) / 2 * (q - p) + p for p, q in zip(br[:-1], br[1:])]); WE = np.concatenate([w0 * (q - p) / 2 for p, q in zip(br[:-1], br[1:])])
        v = al[:, None] + kk[:, None] * E
        i = v.argmin(0); X, Xp = v.min(0), kk[i]
        I = lambda q: (WE * q).sum()
        Z = X * X - 3 * E * E; g = X * Xp + E
        A0 = I(Z ** 5); h = I(Z ** 5 * E) / A0; D = I(X ** 2 * Z ** 4 * g ** 2)
        B = 56 * h * h * A0 + 15 * I(Z ** 4 * (16 * E ** 4 - (2 * E - h) ** 4))
        B2 = 80 * h * h * A0 + 120 * h * I(Z ** 4 * g * E * E) - 15 * h * h * I(Z ** 4 * ((h - 4 * E) ** 2 + 8 * E * E))
        ta, sg = -Xp, E / X
        PA = (8 / 3) / 8 * I(Z ** 4 * X ** 4 * (ta - sg) ** 2 * (66 - 9 * (ta ** 2 + 2 * ta * sg + 3 * sg ** 2)) / 640)   # U = 1
        err = max(err, abs(B - B2) / (abs(B) + D))
        for j, q in enumerate((B / D, I(Z ** 4 * E ** 4 / X ** 2) / A0, 2 / 729 * B / PA, D / 40 / PA)):
            best[j] = max(best[j], q)
    print('random polygons K cap Sigma: error in Lemma 6.1 %.1e' % err)
    print('max B/D = %.4f (bound 8.75); max int z^4 eta^4/xi^2 / A0 = %.5f (bound 2/133 = %.5f)' % (best[0], best[1], 2 / 133))
    print('max (2U/729)B/(P_K-A_K)(q) = %.4f (1 would be needed for a counterexample); max (U/40)D/(P_K-A_K)(q) = %.4f (<= 1 by Statement 3)' % (best[2], best[3]))
