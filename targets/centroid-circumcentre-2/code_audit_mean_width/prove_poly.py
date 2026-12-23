# Rigorous proof of inequality (3.2) of IDEA_mean_width.md for d = 2,...,6 (own program): exact rational coefficients, ball arithmetic.
# p = (cos c, sin c), v = (1,0), projection of y to span(p,v) = R (cos w, sin w);  P is affine in |y|^2, so |y|^2 = 1 (A) and |y|^2 = R^2 (B) suffice.
# P = sum A[m,i,j] R^m e^{i(i c + j w)} with exact rational A (Laurent polynomials in e^{ic}, e^{iw}).  Second order Taylor bound on every cell:
# the second derivatives are bounded by exact rational numbers; value and gradient at the centre are balls (cosines of rational multiples of pi from a table).
import sys, time
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 64
DATA = {2: ('1.298', '3.763 -2.758 1.800 -3.080 -.981 -2.214 -.238 .409 2.869 1.415'), 3: ('1.205', '3.109 -1.875 1.185 -2.755 -.964 -1.874 -.869 .946 2.576 1.136'),
        4: ('1.159', '2.782 -1.222 .824 -2.728 -.869 -1.835 -1.488 1.215 2.369 1.420'), 5: ('1.131', '2.610 -.849 .630 -2.725 -.674 -1.974 -1.826 1.453 2.022 1.726'),
        6: ('1.113', '2.552 -.699 .619 -2.790 -.496 -2.167 -1.872 1.353 1.671 2.165')}
# polynomials: dict (rho power, R power, i, j) -> Fraction
def mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items(): k = tuple(s+t for s, t in zip(a, b)); r[k] = r.get(k, 0)+x*y
    return {k: x for k, x in r.items() if x}
def add(*ps):
    r = {}
    for c, p in ps:
        for k, x in p.items(): r[k] = r.get(k, 0)+c*x
    return {k: x for k, x in r.items() if x}
H = Fr(1, 2); one = {(0, 0, 0, 0): Fr(1)}; rho = {(1, 0, 0, 0): Fr(1)}
tau = {(0, 0, 1, 0): H, (0, 0, -1, 0): H}; yv = {(0, 1, 0, 1): H, (0, 1, 0, -1): H}; yp = {(0, 1, 1, -1): H, (0, 1, -1, 1): H}      # <p,v>, <y,v>, <y,p>
def coeffs(d, case):
    rc, e = DATA[d]; e0, e1, e2, e3, f0, f1, f2, f3, f4, f5 = map(Fr, e.split()); c0 = Fr(rc)*(d-1)/d; yy = one if case == 'A' else {(0, 2, 0, 0): Fr(1)}
    b = add((1, tau), (1, mul(rho, add((1, yv), (-1, tau))))); a = add((1, one), (1, mul(rho, add((1, yp), (-1, one)))))                 # <x,v>, <x,p>, x = p+rho(y-p)
    n = add((1, one), (2, mul(rho, add((1, yp), (-1, one)))), (1, mul(mul(rho, rho), add((1, yy), (1, one), (-2, yp)))))                    # |x|^2
    H1 = add((e0, one), (e1, b), (e2, mul(b, b)), (e3, n)); H2 = add((f0, one), (f1, b), (f2, mul(b, b)), (f3, mul(b, mul(b, b))), (f4, n), (f5, mul(b, n)))
    F = add((1, mul(a, H1)), (1, mul(tau, H2))); P = add((c0, one), (-1, yv)); r = dict(((m, i, j), x) for (_, m, i, j), x in P.items())
    for (k, m, i, j), x in F.items(): r[m, i, j] = r.get((m, i, j), 0)+x*Fr(d, d+k)
    r = {k: x for k, x in r.items() if x}; assert all(r[m, -i, -j] == x for (m, i, j), x in r.items())      # only cosines
    return c0, r
def prove(d, case, LEV=16):
    c0, A = coeffs(d, case); T = {}
    for (m, i, j), x in A.items():
        if (i, j) > (0, 0) or (i, j) == (0, 0): T[m, i, j] = x if (i, j) == (0, 0) else 2*x
    B = lambda f: sum(abs(x)*f(*k) for k, x in T.items())      # bounds for |second derivatives| on R in [0,1]
    Hcc, Hcw, HcR, Hww, HwR, HRR = B(lambda m, i, j: i*i), B(lambda m, i, j: abs(i*j)), B(lambda m, i, j: abs(i)*m), B(lambda m, i, j: j*j), B(lambda m, i, j: abs(j)*m), B(lambda m, i, j: m*(m-1))
    NN = 1 << LEV; cache = {}
    def cs(k):      # cos(pi k/NN), sin(pi k/NN)
        k %= 2*NN
        if k not in cache: q = arb(k)/NN; cache[k] = ((arb.pi()*q).cos(), (arb.pi()*q).sin())
        return cache[k]
    terms = [(m, i, j, arb(x.numerator)/x.denominator) for (m, i, j), x in sorted(T.items())]; hb = lambda x: arb(x.numerator)/x.denominator; pi = arb.pi()
    # cells: c in [0,pi], w in [0,2 pi], R in [0,1]; integers in units pi/2^LEV and 1/2^LEV; level l: half widths NN/32>>l, NN/16>>l (half of 2pi/32...), NN/16>>l
    st = [(2*a+1, 2*b_+1, 2*c_+1) for a in range(16) for b_ in range(32) for c_ in range(8)]; lev = 0; tot = 0; mn = None
    while st:
        hc, hw, hR = (NN >> 5) >> lev, (NN >> 5) >> lev, (NN >> 4) >> lev; assert hc >= 1, 'level'
        dc, dw, dR = pi*hc/NN, pi*hw/NN, arb(hR)/NN; rem = (hb(Hcc)*dc*dc+hb(Hww)*dw*dw+hb(HRR)*dR*dR)/2+hb(Hcw)*dc*dw+hb(HcR)*dc*dR+hb(HwR)*dw*dR; nxt = []
        for a, b_, c_ in st:
            kc, kw = a*hc, b_*hw; R = arb(c_*hR)/NN; Rp = (arb(1), R, R*R, R*R*R); v = gc = gw = gR = arb(0)
            for m, i, j, x in terms:
                co, si = cs(i*kc+j*kw); t = x*Rp[m]; v += t*co; t = t*si; gc += i*t; gw += j*t
                if m: gR += m*x*Rp[m-1]*co
            tot += 1; low = v-abs(gc)*dc-abs(gw)*dw-abs(gR)*dR-rem; f = float(v.mid()); mn = f if mn is None or f < mn else mn
            if not low > 0: nxt += [(2*a+s, 2*b_+t, 2*c_+u) for s in (-1, 1) for t in (-1, 1) for u in (-1, 1)]
        assert mn > 0, 'negative value'
        st = nxt; lev += 1
    return tot, lev-1, mn, max(Hcc, Hww, HRR, Hcw, HcR, HwR)
if __name__ == '__main__':
    for d in range(2, 7):
        for case in 'AB':
            t0 = time.time(); tot, lev, mn, hm = prove(d, case); print('d=%d case %s: P > 0 PROVED; %d cells, %d levels, smallest centre value %.6f, second derivatives <= %.2f, %.0f s' % (d, case, tot, lev, mn, float(hm), time.time()-t0), flush=True)
        c = Fr(DATA[d][0])*(d-1)/(d+1); print('   so |g-o| <= C_d R with C_%d = %s = %.6f' % (d, c, float(c)), flush=True)
    print('ALL PROVED')
