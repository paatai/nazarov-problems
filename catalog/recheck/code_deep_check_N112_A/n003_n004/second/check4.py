# Curated by Paata Ivanisvili
"""Second checker, n = 4: conditions (A)-(E) of PROOF_n3_n4.md, Section 2.3.   usage: python3 check4.py cert_n4/*.json
(A), (B), (C): exact rationals. (D), (E): as in check3.py; the maximum over t gives W + Psi^2/(4 F_t) in place of W."""
import json
import sys
import time
from common import *
from check3 import J, positive, negativity


def P4(n, v):
    """zonal functions of S^3 with value 1 at v = 1: U_j(v)/(j+1)"""
    U = [I1, 2 * v]
    for j in range(1, n):
        U.append(2 * v * U[j] - U[j - 1])
    return [U[j] / (j + 1) for j in range(n + 1)]


def rj(j):
    return fmpq((-1) ** (j // 2), j + 1)


def load(fn):
    C = json.load(open(fn))
    V, o = C['v'], C['opts']
    assert o['J'] == J and o.get('k1', 0) == o.get('k2', 0) == 0
    for k in ('f1', 'f2', 'al', 'be', 'beta'):
        assert not V.get(k), 'multiplier that the text does not have: ' + k
    d = {'L1': dec(C['L1']), 'L2': dec(C['L2']), 'H': dec(C['H'])}
    g = 1 / d['L1'] - 1
    deg = [0, 1, 2, 2, 2, 1]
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
    pos = lambda v: max(O, rat(v))
    d.update(M=M, M1=M1, g=g, Dc=o['Dc'], Dp=o['Dpsi'])
    d['Ft'] = rat(V['Ft'][0]) / g ** 2
    d['ca'] = [pos(v) / g ** 2 for v in V['ca']]
    for k in ('ph0', 'ph1', 'psi', 'Psi', 'p0', 'p1', 'q0', 'q1'):
        d[k] = [rat(v) for v in V[k]]
    d['kap'] = rat(C['kap']) * fmpq(998, 1000) / g ** 2
    d['om'] = [(kind, dec(v) if v is not None else None, pos(w)) for (kind, v), w in zip(C['ax'], C['w'])]
    return d


def G_up(v, L, H):
    """upper bound of the support function of {|z.e| <= L} cap (ball of radius H) at u.e = v"""
    return H if v * H <= L else L * v + sqrt_up((H * H - L * L) * (1 - v * v))


def spectral(d):
    M, M1, kap, Ft, L1, L2, H = d['M'], d['M1'], d['kap'], d['Ft'], d['L1'], d['L2'], d['H']
    if kap <= 0 or Ft <= 0:
        return False, 'kappa, F_t'
    lat = {v: P4(J, v) for k, v, _ in d['om'] if k in ('X', 'Xl', 'Y')}
    assert all(0 < v < 1 for v in lat)
    rows = {'Ze': lambda j, v: rj(j), 'RZe': lambda j, v: -rj(j) ** 2, 'X': lambda j, v: -lat[v][j], 'Xl': lambda j, v: lat[v][j],
            'Y': lambda j, v: rj(j) * lat[v][j]}
    form = lambda t, u: [[u * M[i][k] + t * M1[i][k] for k in range(6)] for i in range(6)]
    E = lambda r: [[O] * 4, [I1, O, O, O], [O, I1, O, O], [O, O, I1, O], [O, O, O, I1], [r, O, O, O]]
    st = O
    for j in range(2, J + 1, 2):
        lam, r = fmpq(j * (j + 2)), rj(j)
        N = congr(E(r), form(lam, I1))
        N[0][0] -= Ft * lam * lam * r * r
        if j == 2:
            N = congr([[I1, O, O], [O, I1, O], [fmpq(-2), O, O], [O, O, I1]], N)
        if not is_pd(N):
            return False, '(A) j=%d' % j
        cj = sum((w * rows[k](j, v) for k, v, w in d['om']), O)
        st += (j + 1) ** 2 * cj * cj * inv_corner(N) / 4
    rho = fmpq(1, J + 3)
    for t in (O, fmpq(1, (J + 2) * (J + 4))):
        S = form(I1, t)

        def val(r):
            Q = congr(E(r), S)
            Q[0][0] -= Ft * (1 - r * r) + kap
            return Q
        V0, Vp, Vm = val(O), val(rho), val(-rho)
        for V1 in (Vp, Vm):
            C2 = [[(Vp[i][k] + Vm[i][k]) / 2 - V0[i][k] for k in range(4)] for i in range(4)]
            mid = [[V0[i][k] + (V1[i][k] - V0[i][k] - C2[i][k]) / 2 for k in range(4)] for i in range(4)]
            if not (is_pd(V0) and is_pd(mid) and is_pd(V1)):
                return False, '(B)'
    cb, rhs, lin = O, O, O
    for k, v, w in d['om']:
        s = sqrt_up(1 / (1 - v * v)) if k in ('X', 'Xl', 'Y') else I1
        cb += w * {'Ze': I1, 'RZe': rho, 'X': s, 'Xl': s, 'Y': s * rho}[k]
        if k == 'Ze':
            rhs, lin = rhs + w * (1 / L2 - 1), lin + w
        elif k == 'RZe':
            rhs, lin = rhs + w * (1 - sqrt_up(L2, 3)), lin - w
        elif k == 'X':
            rhs, lin = rhs + w * (1 - (L2 / v) ** 3), lin - w
        elif k == 'Xl':
            rhs, lin = rhs + w * (L1 ** 3 - 1), lin + w
        else:
            rhs, lin = rhs + w * (1 / G_up(v, L2, H) - 1), lin + w
    tail = cb * cb / (8 * (J + 2) * kap)
    Q = congr([[I1 if i == k else O for k in range(5)] for i in range(5)] + [[O, I1, O, O, O]], M)
    Q[0][0] += rhs - st - tail
    Q[0][1] -= lin / 2
    Q[1][0] -= lin / 2
    ok = is_pd(Q)
    return ok, 'sum tau_j %.4f tail %.4f reserve in (C) %.4f' % (float(st), float(tail), 1 / float(inv_corner(Q)) if ok else -1)


def tri_sum(cs, D, a, b):
    T0, T1 = cheb_basis(D, 0, a, b), cheb_basis(D, 1, a, b)
    r, n = L2(), 0
    for i in range(D + 1):
        for k in range(D + 1 - i):
            r = r + T0[i] * T1[k] * cs[n]
            n += 1
    assert n == len(cs)
    return r


def chart_functions(d):
    a = 1 / d['H']
    b = 1 / d['L1'] - a
    g2 = d['g'] ** 2
    f0, f1, ps = [tri_sum(d[k], d['Dc'], a, b) for k in ('ph0', 'ph1', 'psi')]
    R, x, w = mono(1, 0), mono(0, 1), mono(2, 0) - mono(0, 2)
    p0, p1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 1, a, b)) for k in ('p0', 'p1')]
    q0, q1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 0, a, b)) for k in ('q0', 'q1')]
    Cal = f0 + f0.d(0) * w * mono(-1, 0) - 2 * (x * f1)
    Cga = f0 - 2 * (x * f1) + f1.d(1) * w
    CD = 2 * f1 + ps * mono(-1, -2) - ps.d(1) * w * mono(-3, -1)
    CE = 2 * f1 + f1.d(0) * w * mono(-1, 0) + ps * mono(-3, 0)
    S1 = p0 + p1 * w * (1 / g2) - 3 * (x * f0) + f0.d(1) * w
    S2 = q0 + q1 * (mono(4, -2) - mono(2, 0)) * (1 / g2) - 3 * (ps * mono(-1, 0)) - ps.d(0) * w * mono(0, -2)
    return [('C_al', Cal * R), ('C_ga', Cga), ('C_D', CD * mono(3, 2)), ('C_E', CE * mono(3, 0)), ('S_1', S1), ('S_2', S2 * mono(1, 2))], a, b


def quadratic_part(d):
    a = 1 / d['H']
    b = 1 / d['L1'] - a
    g2 = d['g'] ** 2
    one, y = mono(0, 0), mono(0, 1)
    X = mono(-3, 0) - 1
    F = [one, X, mono(1, 0) - 1 + X * fmpq(1, 3), mono(-6, 0) - 1 - 2 * X, mono(0, -1) - 2 + y, y - 1]
    Fx, Fy = [f.d(0) for f in F], [f.d(1) for f in F]
    W, A, B, D = L2(), L2(), L2(), L2()
    for i in range(6):
        for k in range(6):
            W = W + F[i] * F[k] * d['M'][i][k]
            A = A + Fx[i] * Fx[k] * d['M1'][i][k]
            B = B + (Fx[i] * Fy[k] + Fy[i] * Fx[k]) * d['M1'][i][k]
            D = D + Fy[i] * Fy[k] * d['M1'][i][k]
    Psi = tri_sum(d['Psi'], d['Dp'], a, b) * (1 / d['g'])
    B, D = B + Psi.d(0), D + Psi.d(1)
    p0, p1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 0, a, b)) for k in ('p0', 'p1')]
    q0, q1 = [cheb_sum(d[k], cheb_basis(len(d[k]) - 1, 1, a, b)) for k in ('q0', 'q1')]
    c1, c2 = d['ca']
    W = W + p0 + q0 + c1 * (6 * mono(2, 0) - 6 * mono(0, 2)) + c2 * (6 * mono(0, -2) - 6 * mono(-2, 0))
    A = A + p1 * (1 / g2) - 2 * c1 * one + 4 * c2 * mono(-4, 0)
    D = D + q1 * (1 / g2) + 4 * c1 * one - 2 * c2 * mono(0, -4)
    return W + Psi * Psi * (1 / (4 * d['Ft'])), A, B, D, a, b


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
        k = negativity(W, A, B, D, mono(1, 1) - mono(0, 2), a, b, mono(14, 4))
        ok = k is not None
        out.append('cells (E) %s' % k)
    print(('PASS ' if ok else 'FAIL ') + fn.split('/')[-1], '[%s, %s] H* %s' % (float(d['L1']), float(d['L2']), float(d['H'])), '; '.join(out), '%.0f s' % (time.time() - t0), flush=True)
    return ok


if __name__ == '__main__':
    r = [check(f) for f in sys.argv[1:]]
    print('ALL %d PASS' % len(r) if all(r) else '%d of %d FAIL' % (r.count(False), len(r)))
    sys.exit(0 if all(r) else 1)
