# Curated by Paata Ivanisvili
# Inequality (Z') of constructor_A2.md, int |v|^2 dmubar <= Lambda(M,|K|)^2, is false.  Verification in ball arithmetic (3000 bits; the balls grow in the power series exponential) from the definitions.
# K = {k}, so Lambda(M,1) = 1+2M.  mubar = s delta_1 + sum_j m_j delta_{zeta_j}, zeta_j = e(x_j), with explicit rational x_j, m_j: x_j is t_j/(2 pi) rounded to 7 decimals, where t_j are the solutions
# in the interval |t| > t_* = 2 arcsin sqrt(a/2k) of  k t + a cot(t/2) = 2 pi j (+ pi if odd = 1), and m_j is proportional to 1/max(k - a/(2 sin^2(t_j/2)), k/5), rounded to 9 decimals (the first mass takes the rounding error).
# v = 1 - (d_k/G) sum_{i=1}^k conj(d_{k-i}) z^i, G = sum_{i<k} |d_i|^2, d_i = coefficients of delta_{M mubar}  (minimizer for K = {k}).
import sys, math
from fractions import Fraction as Fr
from flint import acb, arb, acb_series, ctx
def nodes(k, s, a, odd):
    t0 = 2*math.asin(math.sqrt(a/(2*k))); lo, hi = t0, 2*math.pi-t0; g = lambda t: k*t+a/math.tan(t/2); sh = math.pi if odd else 0.0
    j0 = math.ceil((g(lo)-sh)/(2*math.pi)+1e-9); j1 = math.floor((g(hi)-sh)/(2*math.pi)-1e-9); T = []
    for j in range(j0, j1+1):
        l, h, y = lo, hi, 2*math.pi*j+sh
        for _ in range(60):
            c = (l+h)/2
            if g(c) < y: l = c
            else: h = c
        T.append((l+h)/2)
    w = [1/max(k-a/2/math.sin(t/2)**2, .2*k) for t in T]; S = sum(w); x = [Fr(round(t/(2*math.pi)*10**7), 10**7) for t in T]; m = [Fr(round((1-s)*c/S*10**9), 10**9) for c in w]
    ms = Fr(str(s)); m[0] += 1-ms-sum(m); return [Fr(0)]+x, [ms]+m
def run(k, M, s, a, odd, prec=3000, xm=None):
    ctx.prec = prec; ctx.cap = k+1; x, m = xm if xm else nodes(k, s, a, odd); assert sum(m) == 1 and min(m) > 0
    A = lambda f: arb(f.numerator)/arb(f.denominator); M = Fr(str(M)); mu = [acb(0)]*(k+1); pi2 = 2*arb.pi(); pts = [(pi2*A(t)).cos() + acb(0, 1)*(pi2*A(t)).sin() for t in x]
    for z, w in zip(pts, m):
        p = acb(A(w)); zb = z.conjugate()
        for q in range(1, k+1): p = p*zb; mu[q] = mu[q]+p
    d = acb_series([acb(0)]+[-2*A(M)*mu[q] for q in range(1, k+1)]).exp(); d = [d[i] for i in range(k+1)]
    n2 = lambda z: z.real*z.real+z.imag*z.imag
    G = sum((n2(d[i]) for i in range(k)), arb(0)); c = d[k]/G; v = [acb(1)]+[-c*d[k-i].conjugate() for i in range(1, k+1)]
    chk = sum((d[k-i]*v[i] for i in range(k+1)), acb(0)); I = arb(0)
    for z, w in zip(pts, m):
        r = acb(1); p = acb(1)
        for q in range(1, k+1): p = p*z; r = r+v[q]*p
        I += A(w)*n2(r)
    cost2 = sum((n2(t) for t in v), arb(0)); L2 = (1+2*A(M))**2; D2 = 1+4*A(M)**2
    print('K = {%d}, M = %s, %d atoms, mass at 1: %s; a = %s, odd = %d' % (k, M, len(m), m[0], a, odd)); print('   constraint (delta v)^(k) =', chk.real.str(5), ' cost^2 =', cost2.str(12), ' D(M,1)^2 =', D2.str(12))
    print('   int |v|^2 dmubar =', I.str(15), ' Lambda(M,1)^2 =', L2.str(12), ' (Z\') fails:', bool(I > L2), ' Conjecture X holds here:', bool(cost2 < D2), flush=True); return x, m
if __name__ == '__main__':
    run(600, '4', .1, .35, 0); run(300, '3.7', .0676, .199, 0)
