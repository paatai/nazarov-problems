# Curated by Paata Ivanisvili
# Audit B: one correction stage in the standard form (one side of P), own code.
# Test A (linear part): for E=cos(2 pi k(x-X)) the potential after the stage minus its constant is -Lk(x); print sup|Lk|/(k zeta_b).
#         Claim of the audited text: = O(zeta) with one derivative, NO negative power of kappa. So the printed numbers must stay bounded
#         when delta -> 0 and zeta -> 0.
# Test B (quadratic part): the full nonlinear orbit computation with amplitude e; sup|Q|/e^2 as a function of kappa*zeta.
import sys, math
from flint import arb, acb, arb_poly, ctx
from local import Local, m
half = arb('0.5'); zero = arb(0); fl = lambda x: float(x.mid())
W = arb('0.2')
def hh(t): return (-1/t).exp() if fl(t) > 0 else zero
def step(t):
    if fl(t) <= 0: return zero
    if fl(t) >= 1: return arb(1)
    a = hh(t); b = hh(1 - t); return m(a/(a + b))
def chi(t): return step((t + W)/(2*W)) - step((t - 1 + W)/(2*W))
# 6-point Gauss-Legendre nodes on [0,1]
GL = []
for i in range(6):
    x, w = arb.legendre_p_root(6, i, weight=True); GL.append((m((1 + x)/2), m(w/2)))

class OneStage:
    def __init__(A, L, c, X, E):
        A.L = L; A.c = c; A.X = arb(X); A.E = E; A.s0 = arb(X) + 1
        nq = 1000; num = zero; den = zero
        for i in range(1, nq):
            t = A.s0 - W + (1 + 2*W)*arb(i)/nq; w = m(chi(t - A.s0)/L.a1x(t + 4, c)); num += w*E(t); den += w
        A.C = m(-num/den)
    def dbh(A, s):
        t = s - 5; tt = fl(t - A.s0)
        return m(chi(t - A.s0)*(A.E(t) + A.C)/A.L.a1x(t + 4, A.c)) if -0.2 < tt < 1.2 else zero
    def linear_after(A, x):
        """E(x)+sum_i[b(psi(x+i)+1)-b(psi(x+i+1))] + c_E  (= -L_k(x) for 1-periodic E)"""
        L = A.L; r = A.E(x) + A.C
        for i in range(2, 8):
            a = L.psi(x + i, A.c) + 1; ln = L.a1x(x + i, A.c)
            r -= ln*sum((w*A.dbh(a + t*ln) for t, w in GL), zero)
        return m(r)
    # nonlinear: map of the plane in standard form with phi=phi0+phi1
    def beta(A, z):
        s = m(A.L.X(z, -A.c)); d = A.dbh(s); return m(d/A.L.dYx(s, -A.c)) if fl(d) != 0 else zero
    def phi(A, y):
        L = A.L; s1 = fl(L.X(y, -A.c)) - fl(A.X); r = L.d2*(4*y).sin()
        if not (4.6 < s1 < 7.4): return m(r)
        wt = lambda t: L.w[-A.c](t) + A.beta(t)
        z0 = m(L.Yx(L.X(y, -A.c) + 1, -A.c)); z = z0
        for _ in range(80):
            e = m(z - L.k(wt(z), -A.c) - y); z = m(z - L.lam*e)
            if abs(fl(e)) < 1e-75*abs(fl(y)): break
        return m(r + wt(z) - wt(y) - L.w[-A.c](z0) + L.w[-A.c](y))
    def after(A, x, r, n=10):
        """start at position x with deviation r; return position and rho=r*Y' after n steps"""
        L = A.L; c = A.c; y = m(L.Yx(x, c)); q = m(L.w[c](y) + r)
        for _ in range(n): q = m(q + A.phi(y)); y = m(y + L.k(q, c))
        X = m(L.X(y, c)); return X, m((q - L.w[c](y))*L.dYx(X, c))

pi = arb.pi()
if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'A':
        for d in ('0.2', '0.1', '0.05', '0.025'):
            L = Local(d, N=60, bits=260)
            for z in (1e-2, 1e-3, 1e-4):
                X = round(-math.log(z)/fl(L.kap), 3); out = []
                for c in (1, -1):
                    for k in (1, 2, 4, 8):
                        E = lambda x, k=k: (2*pi*k*(x - arb(X)) + arb('0.7')).cos()
                        S = OneStage(L, c, X, E); zb = z*math.exp(-6*fl(L.kap))
                        s = max(abs(fl(S.linear_after(arb(X) + arb('0.4') + arb(i)/24))) for i in range(24))
                        out.append(s/(k*zb))
                print('A delta=%-5s zeta=%.0e  sup|L_k|/(k zeta_b), k=1,2,4,8:  c=+1: %s   c=-1: %s' % (d, z, ' '.join('%.3f' % v for v in out[:4]), ' '.join('%.3f' % v for v in out[4:])), flush=True)
    else:
        for d in ('0.2', '0.1', '0.05'):
            L = Local(d, N=60, bits=330); c = 1; prev = None
            for z in (2e-2, 5e-3, 1.25e-3, 3e-4):
                X = round(-math.log(z)/fl(L.kap), 3); mu = fl(L.kap)*z; e = 1e-3*mu**4
                res = {}
                for amp in (e, e*1e-3, e*1e-12):
                    a = arb(amp); E = lambda x: a*((2*pi*(x - arb(X))).cos() + arb('0.3')*(4*pi*(x - arb(X))).sin())
                    dE = lambda x: a*2*pi*(-(2*pi*(x - arb(X))).sin() + arb('0.6')*(4*pi*(x - arb(X))).cos())
                    S = OneStage(L, c, X, E); vals = []
                    for i in range(8):
                        xt = arb(X) + arb('0.6') + arb(i)/8 + 10; x = xt - 10       # solve position after 10 steps = xt
                        for _ in range(40):
                            p, rho = S.after(x, m(dE(x)/L.dYx(x, c))); er = m(p - xt); x = m(x - er)
                            if abs(fl(er)) < 1e-60: break
                        vals.append(m(rho/a))
                    res[amp] = vals
                lin = res[e*1e-12]; q = [max(abs(fl((u - v)/arb(amp))) for u, v in zip(res[amp], lin)) for amp in (e, e*1e-3)]
                line = 'B delta=%-5s zeta=%.1e kappa*zeta=%.2e  e=%.1e  sup|Q|/e^2 at e and e/1000: %.4e %.4e  times (kappa zeta)^4: %.3e  (kappa zeta)^3: %.3e' % (d, z, mu, e, q[0], q[1], q[1]*mu**4, q[1]*mu**3)
                if prev: line += '  local exponent %.2f' % (math.log(q[1]/prev[1])/math.log(mu/prev[0]))
                prev = (mu, q[1]); print(line, flush=True)
