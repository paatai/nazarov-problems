# Curated by Paata Ivanisvili
"""Rigorous verification of the determinant comparison (Section 7) for n = 23..57 with witnesses found
by our own linear programs (file matrix_witnesses.txt).  All comparisons are certified (Arb balls, exact rationals).

For every n the rows cover  d_n <= 1-gamma <= .026  (and [0,.004] for n = 47..52, "near" rows).
Each row certifies: beta (Lemma 5.2 or the pair test (6.3)), w_0, R_*, the monotonicity condition after (7.3),
and for every interval [p,p'] of q: the majorant (7.9), the derivative test, strict negativity.
Usage: python3 matrix_verify.py matrix_witnesses.txt
"""
import sys, json
from base import *
from floor_all import pj, upper_rational, bern_nonneg
from flint import fmpq, fmpq_poly

TAU = Fr('1.35'); CS = Fr('1.16'); KLC = Fr('.37868'); LL = Fr('1.04')
US = [Fr(s) for s in ('.09', '.13', '.17', '.21', '.25', '.30')]
fq = lambda x: fmpq(Fr(x).numerator, Fr(x).denominator)
def dec(x): return Fr(str(x)) if not isinstance(x, str) else Fr(x)
def req(c, msg):
    if not c: raise ArithmeticError(msg)

def eps_n(n):
    D = CS**n - 1 - n*(CS-1)
    v = Fr(10**5)*(2*n+1+n*(CS-1))*(CS-1)**2/D
    return Fr(3 + v.numerator//v.denominator, 10**5)

def check_eps(n):
    """(s^2-tau) omega s^n <= (1-tau) T_n + 2(s-1) + eps D_n on [0,u_n]; both pieces divided by (s-1)^2."""
    e = eps_n(n); E = fmpq_poly([n-1-i for i in range(n-1)]); s = fmpq_poly([0, 1])
    q1 = (fq(e+TAU) - s*s)*E - (1 + n*(1+s))
    bern_nonneg(q1, fmpq(0), fq(CS))
    U = upper_rational(un(n)); req(U > CS, 'u_n')
    bern_nonneg(fq(e)*E - (1 + n*(1+s)), fq(CS), fq(U))
    req(n*(1-TAU)+2 < 0, 'tau'); return e

# ------------------------------------------------------------------ pair test (6.3)
def pair_check(n, k, beta, t, mu):
    k, beta, t, mu = map(Fr, (k, beta, t, mu)); req(mu >= 0 and 0 < k <= 1, 'mu')
    Mh = upper_rational(M(n)); L2 = Fr((n+1)**2, n*n*(n+2))*Mh**2
    p1, p2, p4 = pj(n, 1), pj(n, 2), pj(n, 4); h = Fr(n+4, 3*(n+2))
    # X-hat decreasing, H increasing, H <= 2 were proved in floor_all.check (same M-hat rounding)
    x1 = Fr(int(p1(fmpq(1)).p), int(p1(fmpq(1)).q))**2/Fr(int(p2(fmpq(1)).p), int(p2(fmpq(1)).q))*L2
    r1 = upper_rational(A(k*k*x1).sqrt())
    cm, cp = Fr(1, (n+1)*(n+3)), Fr(3, (n+1)*(n+3)*(n+5))
    r = fmpq_poly([0, 1]); al = fq(1/(4*beta*LL))
    Q = fq(cm)*(r-fq(LL))**2 + fq(cp)*(r+fq(LL))**2
    low = fq(1/k)*r**3 - r - al*r**(n+2)*Q + fq(t)*(1-r*r) - fq(mu)
    cnt = bern_nonneg(low, fmpq(0), fq(r1), True)
    d1, d2, d4 = p1.derivative(), p2.derivative(), p4.derivative()
    ev = lambda p, z: sum_horner(p, z)
    def E(z, der):
        a1, a2, a4 = ev(p1, z), ev(p2, z), ev(p4, z)
        X = A(L2)*a1**2/a2; H = A(h)*a4/a2**2; rr = A(k)*X.sqrt()
        Qr = A(cm)*(rr-A(LL))**2 + A(cp)*(rr+A(LL))**2; w = rr**(n+2)/(4*A(beta)*A(LL))
        v = rr**3/A(k) - rr - w*Qr + A(t)*(1-rr**2) + A(mu)*(rr**4*(2-H)-1)
        if not der: return v
        b1, b2, b4 = ev(d1, z), ev(d2, z), ev(d4, z)
        Xz = A(L2)*(2*a1*b1*a2 - a1**2*b2)/a2**2; Hz = A(h)*(b4*a2-2*a4*b2)/a2**3; rz = A(k)*Xz/(2*X.sqrt())
        Qp = 2*A(cm)*(rr-A(LL)) + 2*A(cp)*(rr+A(LL))
        Er = 3*rr**2/A(k) - 1 - (n+2)*w/rr*Qr - w*Qp - 2*A(t)*rr + 4*A(mu)*rr**3*(2-H)
        return Er*rz - A(mu)*rr**4*Hz
    st = [(Fr(i, 32), Fr(i+1, 32)) for i in range(32)]
    while st:
        lo, hi = st.pop(); m = (lo+hi)/2
        v = E(A(m), False) - abs(E(A(lo).union(A(hi)), True)).upper()*A(hi-lo)/2
        if gt(v, 0): cnt += 1; continue
        req(hi-lo > Fr(1, 2**22), ('pair', n, float(lo), v)); st += [(lo, m), (m, hi)]
    return cnt
def sum_horner(p, z):
    r = A(0)
    for i in range(p.degree(), -1, -1): r = r*z + arb(p[i])
    return r

# ------------------------------------------------------------------ one interval of q
def H2(q): return A(0) if q in (0, 1) else -A(q)*A(q).log() - A(1-q)*A(1-q).log()
def q_check(n, beta, w0, R, l, e, qi):
    p, pp = dec(qi['p']), dec(qi['pp']); req(0 < p < pp <= 1, 'pp'); Y = pp - p
    a1, b1, c1, e1 = [dec(v) for v in qi['x'][:4]]; du = [dec(v) for v in qi['x'][4:]]
    req(c1 >= 0 and e1 >= 0 and all(d >= 0 for d in du), 'sign')
    L0 = Fr(8*(n+1), (n+2)*(n+3)); D0 = Fr(4*n+2, (n+2)*(n+3)); rho = Fr((n+2)**2, n*(n+4))
    C = 1 - (rho*(1+D0)-1)/(rho*L0); req(C > 0 and L0 > D0, 'C'); z = 1 - R*R*(1-p)
    quant = []
    if du and any(du):
        t = dec(qi['t']); req(pp < 1, 'quantile'); T = A(t); em = (-T).exp(); f = T - 1 + em
        req(gt(T, -A(p).log()), 't'); req(lt(f, A(1-pp)*T), 'q1')
        req(bool((T-2+(T+2)*em)/f <= 1 + A(pp)*A(pp).log()/A(1-pp)), 'q2')
        eta = A(1-p)**2*((T**2-2*f)/f**2 - 1)
        quant = [(d, p+C*u, A(rho*L0)*eta + A(C*u*u)) for d, u in zip(du, US)]
    def K(q, x):
        return (A(q)*(A(q)/A(x)).log() if q > 0 else A(0)) + (A(1-q)*(A(1-q)/A(1-x)).log() if q < 1 else A(0))
    def tangent(x):                      # value and slope of a lower affine bound of the right side of (7.9)
        v = A(a1 + b1*(x-z) + c1*(x-z)**2); s = A(b1 + 2*c1*(x-z))
        for d, k0, _ in quant:
            if k0 > x: v += A(d*(k0-x)**2); s -= A(2*d*(k0-x))
        q0 = p if x < p else (pp if x > pp else None)
        if q0 is not None and e1 > 0:
            kv = K(q0, x) - A(KLC)
            if gt(kv, 0): v += A(e1)*kv; s += A(e1)*A(x-q0)/A(x*(1-x))
        return v, s
    st = [(Fr(i, 16), Fr(i+1, 16)) for i in range(16)]; cnt = 0
    while st:
        lo, hi = st.pop(); m = (lo+hi)/2; v, s = tangent(m)
        ok = all(bool(-A(x+l).log() <= v + s*A(x-m)) for x in (lo, hi))   # secant (convex) against tangent
        if ok: cnt += 1; continue
        req(hi-lo > Fr(1, 2**30), ('majorant', n, float(lo))); st += [(lo, m), (m, hi)]
    # derivative in m at m = z + R^2 y
    for y in (Fr(0), Y): req(b1 + 2*c1*(R*R*y - (L0/D0)*(z + R*R*y - p - y)) <= 0, 'derivative')
    J0 = A(w0 + e*(1-w0) + TAU*(p-w0) + l*(1+Fr('2.15')*(1-w0)))
    al2 = c1*(R**4 - L0 - (L0/D0)*(R*R-1)**2)
    Hp = (A(1-p)/A(p)).log(); vals = []
    for y in (Fr(0), Y):
        # exact quadratic in y; if its leading coefficient is negative it is dropped
        quad = c1*((R*R*y)**2 + L0*(p+y)*(1-p-y) - (L0/D0)*(z-p+(R*R-1)*y)**2)
        if al2 < 0: quad -= al2*y*y
        tot = J0.log() + A(TAU*y)/J0 + A(2)/n*A(beta*w0).log() + A(a1 + b1*R*R*y + quad) \
              + A(2*e1)/n*(H2(p) + A(y)*Hp) + sum((A(d)*c for d, _, c in quant), A(0))
        req(lt(tot, 0), ('final', n, float(p), tot)); vals.append(float(tot.upper()))
    return cnt, max(vals)

def row_check(r, e):
    n = r['n']; di, do, beta, w0, R, l = (dec(r[k]) for k in ('di', 'do', 'beta', 'w0', 'R', 'l'))
    near = r['near']; k = 1 - di; G = g(n)
    wa = A(1-do)**(n*(1+G)/5); ok = bool(wa >= A(w0))
    if not near: ok = ok or bool((A(1-do)/A(1-dn(n)))**n >= A(w0))
    req(ok and w0 > 0, 'w0'); req(bool(A(R) >= A(k)*Rn(n)), 'R')
    if di == 0: req(lt(A('-2.30' if n >= 47 else '-2.51').exp(), beta), 'beta')
    else: pair_check(n, k, beta, dec(r['t']), dec(r['mu']))
    J1 = w0 + e*(1-w0) + TAU*(1-w0) + l*(1+Fr('2.15')*(1-w0))
    req(n*w0*(TAU+e-1) > 2*J1, 'w-monotone')
    Q = r['q']; req(dec(Q[0]['p']) == w0 and dec(Q[-1]['pp']) == 1, 'q-range')
    for a, b in zip(Q, Q[1:]): req(dec(a['pp']) == dec(b['p']), 'q-adjacent')
    out = [q_check(n, beta, w0, R, l, e, qi) for qi in Q]
    return len(Q), sum(o[0] for o in out), max(o[1] for o in out)

if __name__ == "__main__":
    rows = [json.loads(s) for s in open(sys.argv[1]) if s.startswith('{')]
    by = {}
    for r in rows: by.setdefault((r['n'], r['near']), []).append(r)
    req(sorted(k[0] for k in by if not k[1]) == list(range(23, 58)), 'dimensions')
    req(sorted(k[0] for k in by if k[1]) == list(range(47, 53)), 'near dimensions')
    td = tq = 0; worst = -9
    for (n, near), rs in sorted(by.items()):
        e = check_eps(n); req(lt(Bn(n), '2.15'), 'B_n')
        start, end = (Fr(0), Fr('.004')) if near else (dn(n), Fr('.026'))
        req(dec(rs[0]['di']) == start and dec(rs[-1]['do']) >= end, 'd-range')
        for a, b in zip(rs, rs[1:]): req(dec(a['do']) == dec(b['di']), 'd-adjacent')
        res = [row_check(r, e) for r in rs]
        td += len(rs); tq += sum(a[0] for a in res); w = max(a[2] for a in res); worst = max(worst, w)
        print("n=%d%s: eps=%s, %d intervals of 1-gamma, %d of q, largest value of the bound for (7.3) %.6f  PROVED" % (n, " near" if near else "", float(e), len(rs), sum(a[0] for a in res), w), flush=True)
    print("all rows proved: %d intervals of 1-gamma, %d intervals of q, worst value %.6f < 0" % (td, tq, worst))
    # n = 47..52: gamma < .996 forces A < e^{-3.37}
    for r in [json.loads(s[1:]) for s in open(sys.argv[1]) if s.startswith('@')]:
        n = r['n']; beta = Fr(r['beta']); req(lt(beta, A('-3.37').exp()), 'beta337')
        pair_check(n, Fr('.996'), beta, dec(r['t']), dec(r['mu']))
        print("n=%d: gamma<=.996 gives A < %s < exp(-3.37), so b > 3.37  PROVED" % (n, r['beta']))
