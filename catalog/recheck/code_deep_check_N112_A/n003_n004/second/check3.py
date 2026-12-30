# Curated by Paata Ivanisvili
"""Second checker, n = 3: conditions (A)-(E) of PROOF_n3_n4.md, Section 1.3, for one or several certificates.
usage: python3 check3.py cert_n3/*.json
(A), (B), (C) and the numbers t_j, tail: exact rationals only. (D), (E): ranges of exact polynomials on cells (Taylor form at the
centre of the cell, balls); in (E) a multiplier m >= 0 per cell (an affine function): with m*(a.q - kap) >= 0 it suffices that
   -W + m kap > 0,   -A > 0,   -D > 0,   4 A D > (-B - m)^2     on the cell."""
import json
import sys
import time
from math import factorial, sqrt
from common import *

J = 60


def rj(j):
    r = I1
    for i in range(0, j, 2):
        r = -r * fmpq(i + 1, i + 2)
    return r


def load(fn):
    C = json.load(open(fn))
    V, o = C['v'], C['opts']
    assert o['J'] == J and o['k1'] == o['k2'] == 0
    d = {'L1': dec(C['L1']), 'L2': dec(C['L2']), 'H': dec(C['H'])}
    g = 1 / d['L1'] - 1
    deg = [0, 1, 2, 2, 2, 1]                                   # scaling of the rows in the file: powers of g
    M = [[O] * 6 for _ in range(6)]
    M1 = [[O] * 6 for _ in range(6)]
    it = iter(V['M'])
    for i in range(6):
        for k in range(i, 6):
            M[i][k] = M[k][i] = rat(next(it)) / g ** (deg[i] + deg[k])
    it = iter(V['M1'])
    for i in range(1, 6):
        for k in range(i, 6):
            M1[i][k] = M1[k][i] = rat(next(it)) / g ** (deg[i] + deg[k])
    d.update(M=M, M1=M1, g=g, D1=o['D1'], D2=o['D2'])
    pos = lambda v: max(O, rat(v))                              # these multipliers have to be nonnegative
    d['f1'] = [pos(v) for v in V['f1']]
    d['c1'], d['c2'] = [rat(v) for v in V['cc']]
    for k in ('phi', 'psi', 'p0', 'p1', 'q0', 'q1'):
        d[k] = [rat(v) for v in V[k]]
    d['kap'] = rat(C['kap']) * fmpq(998, 1000) / g ** 2           # the file has kappa in the scale of the rows of M (g^2)
    d['omZ'] = d['omR'] = O
    d['om'] = []
    for (kind, v), w in zip(C['ax'], C['w']):
        if kind == 'Ze':
            d['omZ'] += pos(w)
        elif kind == 'RZe':
            d['omR'] += pos(w)
        else:
            assert kind == 'X' and 0 < v < 1
            d['om'].append((pos(w), dec(v)))
    return d


def spectral(d):
    """(A), (B), (C)"""
    M, M1, kap = d['M'], d['M1'], d['kap']
    form = lambda t, u: [[u * M[i][k] + t * M1[i][k] for k in range(6)] for i in range(6)]
    E = lambda r: [[O] * 4, [I1, O, O, O], [O, I1, O, O], [O, O, I1, O], [O, O, O, I1], [r, O, O, O]]     # columns X, U, G, T
    if kap <= 0:
        return False, 'kappa'
    P = [legendre(J, v) for _, v in d['om']]
    st = O
    for j in range(2, J + 1, 2):
        lam, r = j * (j + 1), rj(j)
        N = congr(E(r), form(fmpq(lam), I1))
        if j == 2:                                               # G = -(5/2) X
            N = congr([[I1, O, O], [O, I1, O], [fmpq(-5, 2), O, O], [O, O, I1]], N)
        if not is_pd(N):
            return False, '(A) j=%d' % j
        cj = d['omZ'] * r - d['omR'] * r * r - sum((w * Pv[j] for (w, _), Pv in zip(d['om'], P)), O)
        st += (2 * j + 1) * cj * cj * inv_corner(N) / 4
    rho = abs(rj(J + 2))
    # (B): quadratic in r, affine in t: Bernstein coefficients on [0, rho] and [-rho, 0]
    for t in (O, fmpq(1, (J + 2) * (J + 3))):
        S = form(I1, t)
        val = lambda r: congr(E(r), S)
        V0, Vp, Vm = val(O), val(rho), val(-rho)
        for V1 in (Vp, Vm):
            # V(r) = V0 + r B + r^2 C; middle Bernstein coefficient V0 + (r1/2) B at the end r1
            C2 = [[(Vp[i][k] + Vm[i][k]) / 2 - V0[i][k] for k in range(4)] for i in range(4)]      # rho^2 C
            mid = [[V0[i][k] + (V1[i][k] - V0[i][k] - C2[i][k]) / 2 for k in range(4)] for i in range(4)]
            for Q in (V0, mid, V1):
                Q = [row[:] for row in Q]
                Q[0][0] -= kap
                if not is_pd(Q):
                    return False, '(B)'
    cb = d['omZ'] + d['omR'] * rho + sum((w * sqrt_up(1 / (1 - v * v), 4) for w, v in d['om']), O)
    tail = cb * cb / (2 * fmpq(3141592, 10 ** 6) * J * kap)
    L2, som = d['L2'], sum((w for w, _ in d['om']), O)
    Q = congr([[I1 if i == k else O for k in range(5)] for i in range(5)] + [[O, I1, O, O, O]], M)
    Q[0][0] += d['omZ'] * (1 / L2 - 1) + d['omR'] * (1 - sqrt_up(L2)) + sum((w * (1 - L2 * L2 / (v * v)) for w, v in d['om']), O) - st - tail
    h = (d['omZ'] - d['omR'] - som) / 2
    Q[0][1] -= h
    Q[1][0] -= h
    p = pivots(Q)
    ok = len(p) == 5 and p[-1] > 0
    return ok, 'sum t_j %.4f tail %.4f reserve in (C) %.4f' % (float(st), float(tail), 1 / float(inv_corner(Q)) if ok else -1)


def chart_functions(d):
    a = 1 / d['H']
    b = 1 / d['L1'] - a
    D2, g2 = d['D2'], d['g'] ** 2
    # variables: first R, second x
    TR, TX = cheb_basis(D2, 0, a, b), cheb_basis(D2, 1, a, b)
    phi, psi = L2(), L2()
    n = 0
    for i in range(D2 + 1):
        for k in range(D2 + 1 - i):
            m = TR[i] * TX[k]
            phi, psi = phi + m * d['phi'][n], psi + m * d['psi'][n]
            n += 1
    assert n == len(d['phi']) == len(d['psi'])
    R, x, w = mono(1, 0), mono(0, 1), mono(2, 0) - mono(0, 2)
    Ca = phi + phi.d(0) * w * mono(-1, 0) + psi * mono(-2, 0)
    Cg = phi + psi * mono(0, -2) - psi.d(1) * w * mono(-2, -1)
    J1 = phi.d(1) * w - 2 * (x * phi)
    J2 = -2 * (psi * mono(-1, 0)) - psi.d(0) * w * mono(0, -2)
    p0, p1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 1, a, b)) for k in ('p0', 'p1')]
    q0, q1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 0, a, b)) for k in ('q0', 'q1')]
    e = R * mono(0, -1) - 1                                       # R/x - 1
    S1 = p0 + p1 * w * (1 / g2) + J1 - (d['c2'] / g2) * (e * e * mono(0, -2))
    S2 = q0 + q1 * (mono(4, -2) - mono(2, 0)) * (1 / g2) + J2 - (d['c1'] / g2) * (mono(2, -2) * (R - x) * (R - x))
    return [('C_a', Ca * mono(2, 0)), ('C_g', Cg * mono(2, 2)), ('S_1', S1 * mono(0, 4)), ('S_2', S2 * mono(1, 2))], a, b


def quadratic_part(d):
    """W, A, B, D of condition (E) as Laurent polynomials in (x, y)"""
    a = 1 / d['H']
    b = 1 / d['L1'] - a
    g2 = d['g'] ** 2
    one, x, y = mono(0, 0), mono(1, 0), mono(0, 1)
    X = mono(-2, 0) - 1
    F = [one, X, x - 1 + X * fmpq(1, 2), mono(-5, 0) - 1 - X * fmpq(5, 2), mono(0, -1) - 2 + y, y - 1]
    Fx, Fy = [f.d(0) for f in F], [f.d(1) for f in F]
    W, A, B, D = L2(), L2(), L2(), L2()
    for i in range(6):
        for k in range(6):
            W = W + F[i] * F[k] * d['M'][i][k]
            A = A + Fx[i] * Fx[k] * d['M1'][i][k]
            B = B + (Fx[i] * Fy[k] + Fy[i] * Fx[k]) * d['M1'][i][k]
            D = D + Fy[i] * Fy[k] * d['M1'][i][k]
    # f_1 in the Bernstein basis of the triangle, barycentric coordinates (1/L1 - x)/b, (x - y)/b, (y - 1/H)/b
    la, mu, nu = (1 / d['L1'] - x) * (1 / b), (x - y) * (1 / b), (y - a) * (1 / b)
    pw = []
    for z in (la, mu, nu):
        q = [one]
        for _ in range(d['D1']):
            q.append(q[-1] * z)
        pw.append(q)
    f1, n = L2(), 0
    for i in range(d['D1'] + 1):
        for k in range(d['D1'] + 1 - i):
            l = d['D1'] - i - k
            c = d['f1'][n]
            n += 1
            assert c >= 0
            f1 = f1 + pw[0][i] * pw[1][k] * pw[2][l] * (c * factorial(d['D1']) / (factorial(i) * factorial(k) * factorial(l)))
    assert n == len(d['f1'])
    W, A, B = W + 2 * (x * f1), A - f1.d(0), B - f1.d(1)
    p0, p1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 0, a, b)) for k in ('p0', 'p1')]
    q0, q1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 1, a, b)) for k in ('q0', 'q1')]
    c1, c2 = d['c1'] / g2, d['c2'] / g2
    W = W + p0 + q0 + c1 * (2 * mono(2, 0) - 2 * mono(0, 2)) + c2 * (2 * mono(0, -2) - 2 * mono(-2, 0))
    A = A + p1 * (1 / g2) - c1 * one - c2 * mono(-4, 0)
    D = D + q1 * (1 / g2) - c1 * one - c2 * mono(0, -4)
    return W, A, B, D, a, b


def positive(f, a, b):
    P = Sq(f, a, b)
    return cover(lambda c: c.rng(P)[0] > 0)


def model(C, nt, ns):
    """quadratic part and remainder of the Taylor polynomial with coefficients C on |u|, |v| <= 1"""
    q, e = {}, arb(0)
    for i in range(nt):
        for k in range(ns):
            if i + k <= 2:
                q[i, k] = C[i, k]
            else:
                e += abs(C[i, k])
    return q, e.upper()


def mmul(P, Q):
    """product of two models (polynomial, remainder)"""
    (p, e), (q, f) = P, Q
    r = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            r[i + k, j + l] = r.get((i + k, j + l), arb(0)) + v * w
    sp, sq = sum(map(abs, p.values()), arb(0)), sum(map(abs, q.values()), arb(0))
    return r, (sp * f + sq * e + e * f).upper()


def msub(P, Q):
    r = dict(P[0])
    for k, v in Q[0].items():
        r[k] = r.get(k, arb(0)) - v
    return r, (P[1] + Q[1]).upper()


def scale(P, c):
    return {k: c * v for k, v in P[0].items()}, abs(arb(c)) * P[1]


def low(P):
    """lower bound of a model on |u|, |v| <= 1"""
    r = -P[1]
    for (i, j), c in P[0].items():
        if i == j == 0:
            r += c
        elif i % 2 == 0 and j % 2 == 0:
            r += min_ball(c)
        else:
            r -= abs(c)
    return r.lower()


def window(z):
    """floating point: the interval of the admissible m at a point, from the values of (-W, -A, -B, -D, kap, 1)*mu"""
    w, p, k, q, ka = [t / z[5] for t in z[:5]]
    if p <= 0 or q <= 0:
        return None
    s = 2 * sqrt(p * q)
    lo, hi = max(0.0, k - s, -w / ka if ka > 1e-13 else (0.0 if w > 0 else 1e99)), k + s
    return (lo, hi) if hi > lo else None


def negativity(W, A, B, D, kapf, a, b, mu):
    """Sigma < 0 on the triangle for all vectors with a.q >= kap; mu = positive monomial that clears the denominators.
    On each cell m = m0 + m1 u + m2 v >= 0 (dyadic numbers, chosen in floating point); proved are, with P = -A mu, Q = -D mu,
    P > 0, Q > 0, -W mu + m kap mu > 0, 4 P Q - (-B mu - m mu)^2 > 0, by quadratic Taylor models with remainder.
    If the condition fails at the centre of a cell the certificate is refused at once."""
    S = [Sq(f, a, b) for f in (-W * mu, -A * mu, -B * mu, -D * mu, kapf * mu, mu)]
    nt, ns = max(P.nt for P in S), max(P.ns for P in S)
    mats = [arb_mat(nt, ns, [arb(P.ex[i][k]) if i < P.nt and k < P.ns else arb(0) for i in range(nt) for k in range(ns)]) for P in S]
    bad = []

    def test(c):
        VT, VS = shift_matrix(nt, arb(c.tc), arb(c.th)), shift_matrix(ns, arb(c.sc), arb(c.sh)).transpose()
        C = [VT * M * VS for M in mats]
        ce = window([float(X[0, 0].mid()) for X in C])
        if ce is None:
            bad.append(c)
            return True
        side = []
        for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            z = window([sum(float(X[i, 0].mid()) * u ** i for i in range(nt)) if u else sum(float(X[0, k].mid()) * v ** k for k in range(ns)) for X in C])
            if z is None:
                return False
            side.append(z)
        w, p, k, q, ka, one = [model(X, nt, ns) for X in C]
        if not (low(p) > 0 and low(q) > 0):
            return False
        pq4 = scale(mmul(p, q), 4)
        five = [ce] + side
        width = min(h - l for l, h in five)
        for g in ([(l + h) / 2 for l, h in five], [h - width / 2 for l, h in five], [h - width / 4 for l, h in five], [h - 0.8 * width for l, h in five],
                  [0.75 * l + 0.25 * h for l, h in five], [0.25 * l + 0.75 * h for l, h in five], [0.9 * l + 0.1 * h for l, h in five]):
            y = [round(t * 2 ** 20) / 2 ** 20 for t in (g[0], (g[1] - g[2]) / 2, (g[3] - g[4]) / 2)]
            if y[0] < abs(y[1]) + abs(y[2]):
                y[1] = y[2] = 0.0
            if y[0] < 0:
                continue
            m = ({(0, 0): arb(y[0]), (1, 0): arb(y[1]), (0, 1): arb(y[2])}, arb(0))
            if not low(msub(w, mmul(scale(m, -1), ka))) > 0:
                continue
            z = msub(k, mmul(m, one))
            if low(msub(pq4, mmul(z, z))) > 0:
                return True
        return False
    n = cover(lambda c: True if bad else test(c))
    return None if bad else n


def check(fn):
    t0 = time.time()
    d = load(fn)
    ok, msg = spectral(d)
    out = [msg]
    if not (d['L1'] <= d['L2'] < 1 < d['H']):
        ok = False
    if ok:
        fs, a, b = chart_functions(d)
        n = []
        for name, f in fs:
            k = positive(f, a, b)
            n.append(str(k))
            if k is None:
                ok = False
                out.append('(D) %s fails' % name)
                break
        out.append('cells (D) ' + '/'.join(n))
    if ok:
        W, A, B, D, a, b = quadratic_part(d)
        kapf = mono(1, 1) - mono(0, 2)
        k = negativity(W, A, B, D, kapf, a, b, mono(12, 4))
        ok = k is not None
        out.append('cells (E) %s' % k)
    print(('PASS ' if ok else 'FAIL ') + fn.split('/')[-1], '[%s, %s] H* %s' % (float(d['L1']), float(d['L2']), float(d['H'])), '; '.join(out), '%.0f s' % (time.time() - t0), flush=True)
    return ok


if __name__ == '__main__':
    r = [check(f) for f in sys.argv[1:]]
    print('ALL %d PASS' % len(r) if all(r) else '%d of %d FAIL' % (r.count(False), len(r)))
    sys.exit(0 if all(r) else 1)
