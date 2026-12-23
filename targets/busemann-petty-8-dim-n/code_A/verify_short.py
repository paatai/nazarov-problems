# Curated by Paata Ivanisvili
"""Second verification of the certificates of p8_short.py (files p8_short_n3.json, _n4.json, _n5.json).  Shares no code with p8_short.py:
numpy interval arithmetic with outward rounding (vectorised), constants from mpmath (40 digits, widened), no linear programming, no Taylor forms from a library.
Checked: E F >= B1, the final inequalities, the empty cells, the inequalities near the ball, the constant C, Lemma 3 (A_p, l_p), and that the cells cover all (lambda, N)."""
import json
import sys
import numpy as np
from math import comb, factorial as fac
import mpmath as mp

mp.mp.dps = 40
dn = lambda x: np.nextafter(x, -np.inf)
up = lambda x: np.nextafter(x, np.inf)


class I:
    """array of intervals"""
    __slots__ = ('a', 'b')
    def __init__(s, a, b=None):
        s.a = np.asarray(a, float)
        s.b = s.a if b is None else np.asarray(b, float)
    def __add__(s, o):
        o = o if isinstance(o, I) else I(o)
        return I(dn(s.a + o.a), up(s.b + o.b))
    __radd__ = __add__
    def __neg__(s):
        return I(-s.b, -s.a)
    def __sub__(s, o):
        return s + (-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o):
        return (-s) + o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        p = [s.a*o.a, s.a*o.b, s.b*o.a, s.b*o.b]
        return I(dn(np.minimum.reduce(p)), up(np.maximum.reduce(p)))
    __rmul__ = __mul__


def mpi(x):
    """interval around an mpf"""
    f = float(x)
    return I(f - abs(f)*1e-14 - 1e-300, f + abs(f)*1e-14 + 1e-300)


def horner(c, x):
    r = c[-1]
    for k in range(len(c) - 2, -1, -1):
        r = r*x + c[k]
    return r


def pos(c, a, b, m=1500, depth=0):
    """polynomial with interval coefficients c (low degree first) > 0 on [a,b]; mean value form on m pieces, recursion where it fails"""
    e = np.linspace(a, b, m + 1)
    lo, hi = e[:-1], e[1:]
    d = [c[k]*float(k) for k in range(1, len(c))]
    X, M = I(lo, hi), I((lo + hi)/2)
    v = horner(c, M) + horner(d, X)*(X - M)
    bad = np.nonzero(~(v.a > 0))[0]
    if len(bad) == 0:
        return True
    if depth > 5 or len(bad) > 400:
        return False
    return all(pos(c, lo[i], hi[i], 40, depth + 1) for i in bad)


def padd(p, q, s=1.0):
    L = max(len(p), len(q))
    z = I(0.0)
    return [(p[k] if k < len(p) else z) + (q[k]*s if k < len(q) else z) for k in range(L)]


def pmul(p, q):
    r = [I(0.0) for _ in range(len(p) + len(q) - 1)]
    for i, u in enumerate(p):
        if u.a == 0 and u.b == 0:
            continue
        for j, v in enumerate(q):
            if v.a == 0 and v.b == 0:
                continue
            r[i + j] = r[i + j] + u*v
    return r


def main(n):
    D = json.load(open('p8_short_n%d.json' % n))
    m, g = n - 1, (2 if n % 2 else 1)                       # variable t, x = t^g
    G = lambda k: mp.gamma(mp.mpf(k)/2)
    kap = lambda k: mp.pi**(mp.mpf(k)/2)/G(k + 2)
    phb = kap(n - 1)/kap(n)/mp.sqrt(n + 2)
    Mn, Yn = n/mp.sqrt(2*(n + 1)*(n + 2))/phb, 1/mp.sqrt(12)/phb
    es = lambda p: G(p + 1)*G(n)/(G(1)*G(n + p))
    cp = lambda p: mp.mpf(n + p)/n/es(p)*mp.mpf(fac(p)*fac(n))/fac(n + p)*(mp.mpf(n + 1)/2)**(mp.mpf(p)/2)
    ball = lambda p: es(p)*n/(n + p)*mp.mpf(n + 2)**(mp.mpf(p)/2)
    th = mp.mpf(n - 2)/n
    nu2, nu4 = mp.mpf(1)/m**2, mp.mpf(9)/(m*(n + 1))**2
    L2, L4, E4 = 2*n, 4*(n + 2), mp.mpf(4)/(n - 2)**2
    def P(d):
        r = [I(0.0) for _ in range(int(round(g*max(d))) + 1)]
        for k, v in d.items():
            r[int(round(g*k))] = v if isinstance(v, I) else mpi(mp.mpf(v)) if not float(v).is_integer() else I(float(v))
        return r
    one = P({0: 1})
    Y, Q, F = P({m: 1, 0: -1}), P({n + 2: 1, 0: -1}), P({(n - 2)/2: 1})
    # ---- Lemma 3
    joint = {int(p): v for p, v in D['joint'].items()}
    if joint:
        K = 6000
        e = np.linspace(0, 1, K + 1)
        B = I(e[:-1], e[1:])
        def J(p):                                           # exact polynomial in b:  b^{p+1}/(p+1) + sum_j C(p,j) b^{p-j}(1-b)^{j+1} j! m!/(j+n)!
            c = [mp.mpf(0)]*(p + 2)
            c[p + 1] += mp.mpf(1)/(p + 1)
            for j in range(p + 1):
                w = mp.mpf(comb(p, j)*fac(j)*fac(m))/fac(j + n)
                for i in range(j + 2):
                    c[p - j + i] += w*comb(j + 1, i)*(-1)**i
            return c
        def ev(c):                                          # mean value form
            ci = [mpi(z) if z != 0 else I(0.0) for z in c]
            di = [ci[k]*float(k) for k in range(1, len(ci))]
            M = I((B.a + B.b)/2)
            return horner(ci, M) + horner(di, B)*(B - M)
        j0, j2 = ev(J(0)), ev(J(2))
        q2 = I(dn(j2.a/j0.b), up(j2.b/j0.a))
        Phi = I(dn(dn(np.sqrt(q2.a))/(2*j0.b)), up(up(np.sqrt(q2.b))/(2*j0.a)))*mpi(1/phb)
        for p, L in joint.items():
            jp = ev(J(p))
            rat = I(dn(jp.a/j0.b), up(jp.b/j0.a))
            pw = I(q2.a**(p/2)*(1 - 1e-13), q2.b**(p/2)*(1 + 1e-13))
            C = I(dn(rat.a/pw.b), up(rat.b/pw.a))*mpi(1/ball(p))
            for A, l in L:
                t = (C if p > 2 else -C) - Phi*l
                assert t.b.max() < A, (p, A, l, t.b.max())
        print('  Lemma 3: constants for p =', sorted(joint), 'verified on', K, 'intervals')
    # ---- table for Lemma 2: tau -> (phi, chi)
    x, w = np.polynomial.legendre.leggauss(40)
    x, w = (x + 1)/2, w/2
    tau = np.linspace(0, 1, 5001)
    KK = (1 - np.outer(tau, x))**m
    i0, i2 = KK @ w, KK @ (w*x*x)                           # exact for polynomials up to rounding (1e-14)
    phi = np.sqrt(i2/i0)/(2*i0)/float(phb)*(1 + 1e-12)
    chi = np.sqrt(i0/i2)*(1 - 1e-12)
    def Gam(a, xx):
        b = a**(n + 1)
        y = 1/a
        for _ in range(60):
            y = np.maximum(y - (b*(y**(n - 1) + y**(n + 1)) - 2)/(b*((n - 1)*y**(n - 2) + (n + 1)*y**n)), 1e-2)
        y = np.maximum(y, xx)
        return b*(1/y - y) + (2/n)*(1 - y**(-float(n)))
    def checkC(C, slo, kh, alo, ahi):
        d = np.geomspace(2e-4, 1.0, 2500)
        e = np.unique(np.r_[alo, 1 - d, 1 + d, ahi])
        e = e[(e >= alo) & (e <= ahi)]
        a1, a2 = e[:-1], e[1:]
        i = np.searchsorted(phi, a1*slo*(1 - 1e-12), side='right') - 1
        xx = kh*np.where(i >= 0, chi[np.maximum(i, 0)], np.sqrt(3))*(1 - 1e-12)
        g_ = np.maximum(Gam(a1, xx), Gam(a2, xx)) + 1e-11
        mid = (a1 < 1) & (a2 > 1)                           # the piece around a = 1: Lemma 1 with |a-1| <= 2e-4
        dd = np.minimum(abs(a1 - 1), abs(a2 - 1))
        assert mid.sum() == 1 and C > (n + 1)**2/n*1.01 or Gam(np.array([1.0]), xx[mid]).max() < -1e-9
        return bool(np.all((g_ <= C*dd**2)[~mid]))
    stat = dict(B1=0, final=0, near=0, empty=0, C=0)
    boxes = []
    seen = {}
    for r in D['cells']:
        la, lb, Na, Nb = r['cell']
        lam, lbm = mp.mpf(la), mp.mpf(lb)
        Nbm = mp.mpf(Nb) if Nb else mp.sqrt(lbm)
        boxes.append((la, lb, Na, float(Nbm)))
        r0, R0 = float(mp.sqrt(3*lam/(n + 2)))*(1 - 1e-13), float(mp.sqrt((n + 1)*lbm/2))*(1 + 1e-13)
        t0, t1 = (np.sqrt(r0)*(1 - 1e-13), np.sqrt(R0)*(1 + 1e-13)) if g == 2 else (r0, R0)
        smax, smin = float(mp.sqrt(lbm)/Na)*(1 + 1e-13), max(1.0, float(mp.sqrt(lam)/Nbm)*(1 - 1e-13))
        # constant C
        key = (r['C'], round(smin, 4), round(smax, 4))
        kh = float(mp.sqrt(lam/(n + 2))/Nbm**(mp.mpf(1)/n))*(1 - 1e-13)
        assert checkC(r['C'], smin, kh, float(Yn)/smax*(1 - 1e-12), float(Mn)/smin*(1 + 1e-12)), ('C', r['cell'], r['C'])
        stat['C'] += 1
        # constraints with a little slack in the safe direction (1e-12): each H_j below is >= the exact one times a positive constant on [r0, R0]
        H = [P({n + 2: 1, n: -mpi(lbm)}), P({n: mpi(lam), n + 2: -1}), P({n: 1, 0: -mpi(Nbm)}), P({0: float(Na), n: -1})]
        Rp = lambda p: mpi(1/mp.sqrt((n + 1)*lbm/2)**p)
        for p in (1, 3, 4, 6, 8, 12, 20, 40):
            H.append([z*Rp(p) for z in P({n + p: 1, n: -mpi(cp(p)*lbm**(mp.mpf(p)/2))})] if p > 2 else P({n: mpi(cp(p)*lam**(mp.mpf(p)/2)), n + p: -1}))
        if len(r.get('B1', r.get('empty'))[2]) > 12:
            for p, L in joint.items():
                Kp = min(A + l*smax for A, l in L)*(1 + (1e-12 if p > 2 else 0)) + 1e-12
                H.append([z*Rp(p) for z in P({n + p: 1, n: -mpi(mp.mpf(Kp)*lbm**(mp.mpf(p)/2))})] if p > 2 else P({n: mpi(mp.mpf(-Kp)*lam**(mp.mpf(p)/2)), n + p: -1}))
        def cert(f, c):
            m0, m1, eta = c
            q = padd(padd(f, one, -m0), Y, -m1)
            for e, h in zip(eta, H):
                if e > 0:
                    q = padd(q, h, e)
            return pos(q, t0, t1)
        if 'empty' in r:
            assert r['empty'][0] > 0 and cert([I(0.0)], r['empty']), ('empty', r['cell'])
            stat['empty'] += 1
            continue
        assert cert(F, r['B1']), ('B1', r['cell'])
        stat['B1'] += 1
        B1 = r['B1'][0]
        cu = mpi(Nbm**th*mp.mpf(r['C']))
        X = lambda k: P({k: 1})
        def rest(c, k, c2, k2):
            u = padd(padd(F, Q, -c), one, -k)
            v = padd(padd(Y, Q, -c2), one, -k2)
            en = padd(padd(padd([z*float(L4) for z in X(n - 2)], F, mpi(-(1 + mp.mpf(B1))*L4)), one, mpi(mp.mpf(B1)*L4)), pmul(u, u), -float(L4 - L2))
            ja = padd([z*mpi(nu4) for z in pmul(Y, Y)], [z*mpi(nu2 - nu4) for z in pmul(v, v)])
            return padd([z*mpi(E4) for z in en], [z*cu for z in ja], -1.0)
        if 'near' in r:
            ep, c, c2 = r['near']
            f = padd(padd(padd(X(n - 2), one, -1.0), [z*mpi(th) for z in padd(X(n), one, -1.0)], -1.0), rest(c, 1.0, c2, 0.0))
            f = padd(f, [z*mpi(-E4*L4*(1 - mp.mpf(B1))*(n - 2)/(2*m)) for z in Y])
            q = padd(X(1), one, -1.0)
            f = padd(f, pmul(q, q), -ep)
            for _ in range(2):                              # division by (t - 1)
                out, acc = [], I(0.0)
                for z in f[::-1]:
                    acc = acc + z
                    out.append(acc)
                assert out[-1].a <= 0 <= out[-1].b and out[-1].b - out[-1].a < 1e-9
                f = out[:-1][::-1]
            assert pos(f, t0, t1), ('near', r['cell'])
            stat['near'] += 1
            continue
        c, k, c2, k2 = r['z']
        N0 = mp.mpf(r['N0'])
        f = padd(X(n - 2), rest(c, k, c2, k2))
        f = padd(f, [mpi(N0**th*(1 - th))], -1.0)
        f = padd(f, [z*mpi(th*N0**(th - 1)) for z in X(n)], -1.0)
        assert r['final'][0] > 0 and cert(f, r['final']), ('final', r['cell'])
        stat['final'] += 1
    # ---- covering of 1 <= lambda <= (n+2)/3, 1 <= N <= sqrt(lambda)
    els = sorted({b[0] for b in boxes} | {b[1] for b in boxes})
    top = (n + 2)/3
    for u, v in zip(els[:-1], els[1:]):
        if u >= top or v - u < 1e-9:
            continue
        mid = (u + v)/2
        seg = sorted((b[2], b[3]) for b in boxes if b[0] <= u + 1e-9 and b[1] >= v - 1e-9)
        cur = 1.0
        for a, b in seg:
            assert a <= cur + 1e-15, ('gap in N', u, v, cur, a)
            cur = max(cur, b)
        assert cur >= np.sqrt(v)*(1 - 1e-9), ('N not covered', u, v)
    assert min(els) == 1 and max(els) >= top
    print('n = %d: all verified' % n, stat)


if __name__ == '__main__':
    for n in [int(t) for t in sys.argv[1:]] or (3, 4, 5):
        main(n)
