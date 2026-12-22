# Curated by Paata Ivanisvili
"""Problem 8 of Busemann and Petty in R^3, R^4, R^5: the one-dimensional inequalities of constructor_A.md (exact energy, p = 2).
Usage: python3 p8_short.py n [out.json].   Notation as in constructor_A.md.

Floating point (scipy) proposes parameters and multipliers.  Every inequality that is used is then proved in ball arithmetic (python-flint).
All parameters are dyadic rationals (floats), constants are balls; quantities that enter with a sign are rounded in the safe direction."""
import json
import math
import sys
import time
import numpy as np
from flint import arb, arb_poly, ctx
from scipy.optimize import linprog, minimize

ctx.prec = 80
n = int(sys.argv[1])
m = n - 1
PI = arb.pi()
up = lambda z: arb(z.upper())
lo = lambda z: arb(z.lower())
fl = lambda z: float(z.mid())
gam = lambda k: (arb(k)/2).gamma()
kap = lambda k: PI**(arb(k)/2)/gam(k + 2)
fac = math.factorial
L2, L4 = 2*n, 4*(n + 2)
NU2, NU4 = arb(1)/m**2, arb(9)/(m*(n + 1))**2
E4 = arb(4)/(n - 2)**2                                     # factor of the Dirichlet energy
TH = arb(n - 2)/n
PHB = kap(n - 1)/kap(n)/arb(n + 2).sqrt()                  # f_u(0) q for the ball
MN = arb(n)/(arb(2*(n + 1)*(n + 2))).sqrt()/PHB            # a s <= MN
YN = 1/arb(12).sqrt()/PHB                                  # a s >= YN
es = lambda p: gam(p + 1)*gam(n)/(gam(1)*gam(n + p))       # mean of |<w,u>|^p
CONE = {p: arb(n + p)/n/es(p)*arb(fac(p)*fac(n))/fac(n + p)*(arb(n + 1)/2)**(arb(p)/2) for p in (1, 3, 4, 6, 8, 12, 20, 40)}
CNT = [0, 0]
odd = n % 2                                                # polynomials in t = sqrt(x) if n is odd, in t = x if n is even
dg = 2 if odd else 1


# ------------------------------------------------------------------ polynomials
def P(d):
    """sum d[k] x^k (k may be a half integer if n is odd) as a polynomial in t"""
    c = [arb(0)]*(int(round(dg*max(d))) + 1)
    for k, v in d.items():
        c[int(round(dg*k))] += v
    return arb_poly(c)


one = P({0: arb(1)})
Y = P({m: arb(1), 0: arb(-1)})
Q = P({n + 2: arb(1), 0: arb(-1)})
F = P({(n - 2)/2: arb(1)})
X = lambda k, c=1: P({k: arb(c)})


def positive(p, a, b):
    """p(t) > 0 for all t in [a, b] (balls a <= b): mean value form and bisection"""
    dp = p.derivative()
    a0, b0 = float(a.lower())*(1 - 1e-13), float(b.upper())*(1 + 1e-13)
    st = [(a0, b0, 0)]
    while st:
        u, v, d = st.pop()
        CNT[0] += 1
        T, c = arb(u).union(arb(v)), arb((u + v)/2)
        if p(T) > 0 or p(c) + dp(T)*(T - c) > 0:
            continue
        if d > 40:
            return False
        w = (u + v)/2
        st += [(u, w, d + 1), (w, v, d + 1)]
    return True


# ------------------------------------------------------------------ Lemma 2: lower bound for h, and the constant C
def trap(K=600):
    I = lambda j, t: sum((arb(math.comb(m, i))*(-1)**i*t**i/(i + j + 1) for i in range(m + 1)), arb(0))
    ph, ch = [], []
    for i in range(K + 1):
        t = arb(i)/K
        a, b = I(0, t), I(2, t)
        ph.append(up((b/a).sqrt()/(2*a)/PHB))
        ch.append(lo((a/b).sqrt()))
    return ph, ch


PH, CH = trap()
PHf = np.maximum.accumulate(np.array([float(z.upper()) for z in PH]))


def chi(y):
    """h(u) >= q chi(y) if a(u) s >= y;  y a float"""
    i = int(np.searchsorted(PHf*(1 + 1e-12), y, side='right')) - 1
    return CH[i] if i >= 0 else lo(arb(3).sqrt())


def Gamma_up(a, x):
    """upper bound of sup_{y >= x} a^{n+1}(1/y - y) + (2/n)(1 - y^{-n});  a, x exact or lower bound for x"""
    b = a**(n + 1)
    bf = fl(b)
    y = 1.0
    for _ in range(60):
        g = bf*(y**(n - 1) + y**(n + 1)) - 2
        y -= g/(bf*((n - 1)*y**(n - 2) + (n + 1)*y**n))
    y1, y2 = arb(y*(1 - 1e-9)), arb(y*(1 + 1e-9))
    dphi = lambda z: 2 - b*(z**(n - 1) + z**(n + 1))           # sign of the derivative in y (decreasing)
    assert dphi(y1) > 0 and dphi(y2) < 0
    if x >= y2:
        return up(b*(1/x - x) + arb(2)/n*(1 - x**(-n)))
    return up(b*(1/y1 - y1) + arb(2)/n*(1 - y2**(-n)))         # the maximum lies in [y1, y2]


MEMO = {}


def Cconst(slo, kh, alo, ahi):
    """rational C with Gamma(a, max(sqrt3, chi(a s)) kh) <= C (a-1)^2 for alo <= a <= ahi, s >= slo"""
    key = (math.floor(slo*1000)/1000, math.floor(kh*1000)/1000, math.floor(alo*100)/100, math.ceil(ahi*100)/100)
    if key in MEMO:
        return MEMO[key]
    slo, kh, alo, ahi = key
    dist = [.004*1.02**k for k in range(270)]                 # finer near a = 1
    A = [1 - d for d in dist[::-1] if 1 - d > alo] + [1.0] + [1 + d for d in dist if 1 + d < ahi]
    A = [alo] + A + [ahi]
    C = arb(0)
    kb = arb(kh)
    for a1, a2 in zip(A[:-1], A[1:]):
        CNT[1] += 1
        x = kb*chi(a1*slo*(1 - 1e-12))
        g = max(Gamma_up(arb(a1), x), Gamma_up(arb(a2), x), key=float)          # Gamma is convex in a^{n+1}
        if g <= 0:
            continue
        if a1 >= 1 and a2 <= 1.005:                            # Gamma <= (1/n)(a^{n+1}-1)^2 for a >= 1
            r = sum(arb(a2)**j for j in range(n + 1))**2/n
        elif a2 <= 1 and a1 >= .995:                           # g'(b) = y^{n-2}(1+y^2)^3/(2((n-1)+(n+1)y^2)) increases with y, y <= y(a1)
            b = arb(a1)**(n + 1)
            y = arb(1)
            while not b*(y**(n - 1) + y**(n + 1)) > 2:
                y = y + arb(1)/20000
            r = y**(n - 2)*(1 + y*y)**3/(2*((n - 1) + (n + 1)*y*y))/2*sum(arb(a2)**j for j in range(n + 1))**2
        else:
            d = min(abs(a1 - 1), abs(a2 - 1))
            r = g/arb(d)**2
        C = max(C, up(r), key=float)
    MEMO[key] = float(C.upper())*(1 + 1e-12)
    return MEMO[key]


# ------------------------------------------------------------------ Lemma 3: joint moments (used for n = 5 only)
class Joint:
    """marginals k = 1 on [0,b], linear to 0 on [b,1].  Proves for all b in [0,1]:
    C_p(b) <= A + l Phi(b)/PHB (p > 2), C_p(b) >= A - l Phi(b)/PHB (p = 1); list of pairs (A, l), chosen for several values of s"""
    def __init__(s, ps, stars):
        s.A = {p: [] for p in ps}
        J = lambda p, b: b**(p + 1)/(p + 1) + (1 - b)*sum((arb(math.comb(p, j))*b**(p - j)*(1 - b)**j*arb(fac(j)*fac(m))/fac(j + n) for j in range(p + 1)), arb(0))
        def val(b):
            i0, i2 = J(0, b), J(2, b)
            q2 = i2/i0
            return q2.sqrt()/(2*i0)/PHB, {p: J(p, b)/i0/q2**(arb(p)/2)/(es(p)*n/(n + p)*arb(n + 2)**(arb(p)/2)) for p in ps}
        fb = [val(arb(i)/300) for i in range(301)]
        bx = [val((arb(i)/2400).union(arb(i + 1)/2400)) for i in range(2400)]
        for p in ps:
            sg = 1 if p > 2 else -1
            y = np.array([fl(v[0]) for v in fb])
            c = sg*np.array([fl(v[1][p]) for v in fb])
            for star in stars:
                l = float(min(((c - l*y).max() + l*star, l) for l in np.linspace(0, 200, 4001))[1])
                A = float((c - l*y).max()) + .002
                while not all(sg*v[1][p] - l*v[0] < A for v in bx):
                    A += .002
                s.A[p].append((A, l))


JO = Joint((1, 8, 12), (1.05, 1.1, 1.15, 1.2)) if n == 5 else None


# ------------------------------------------------------------------ cells
class Cell:
    def __init__(q, la, lb, Na, Nb, ps=(1, 3, 4, 6, 8, 12, 20, 40), joint=False):
        q.d = (la, lb, Na, Nb)
        la, lb, Na = arb(la), arb(lb), arb(Na)
        q.Nb = Nb = arb(Nb) if Nb else up(lb.sqrt())
        q.r, q.R = lo((3*la/(n + 2)).sqrt()), up(((n + 1)*lb/2).sqrt())
        a, b = float(q.r.lower()), float(q.R.upper())
        q.t0, q.t1 = (lo(q.r.sqrt()), up(q.R.sqrt())) if odd else (q.r, q.R)
        x = np.unique(np.r_[np.linspace(a, b, 300), np.linspace(.9, 1.12, 89), 1.0])
        q.x = x[(x >= a) & (x <= b)]
        q.t = np.sqrt(q.x) if odd else q.x
        H = [X(n + 2) - X(n, lb), X(n, la) - X(n + 2), X(n) - one*Nb, one*Na - X(n)]
        for p in ps:
            if p > 2:
                H.append((X(n + p) - X(n, up(CONE[p]*lb**(arb(p)/2))))*(1/q.R**p))
            else:
                H.append(X(n, lo(CONE[p]*la**(arb(p)/2))) - X(n + p))
        q.smax = up(lb.sqrt()/Na)
        if joint:
            for p, L in JO.A.items():
                K = min((up(A + l*q.smax) for A, l in L), key=float)
                if p > 2:
                    H.append((X(n + p) - X(n, up(K*lb**(arb(p)/2))))*(1/q.R**p))
                else:
                    H.append(X(n, lo(-K*la**(arb(p)/2))) - X(n + p))
        q.H = H
        q.Hf = np.array([q.ev(h) for h in H])
        q.smin = max(1.0, float(lo(la.sqrt()/Nb)))
        kh = float(lo((la/(n + 2)).sqrt()/Nb**(arb(1)/n)))
        q.C = Cconst(q.smin, kh, float(lo(YN/q.smax)), float(up(MN/q.smin)))
        q.Nth = up(Nb**TH)
        q.rec = dict(cell=list(q.d), C=q.C)

    def ev(q, p):
        return np.polyval([fl(c) for c in p.coeffs()][::-1], q.t)

    def lp(q, f, extra=None):
        """minimum of E f over the laws on the grid"""
        sc = max(abs(f).max(), 1e-9)
        s = linprog(f/sc, A_ub=q.Hf, b_ub=np.zeros(len(q.Hf)), A_eq=np.vstack([np.ones_like(q.x), q.x**m - 1]), b_eq=[1, 0], bounds=(0, None), method='highs')
        if s.status:
            return None
        return s.fun*sc, s.eqlin.marginals[1]*sc, np.maximum(-s.ineqlin.marginals, 0)*sc, s.x

    def cert(q, f, m0, m1, eta):
        """proves f - m0 - m1 Y + sum eta_j H_j > 0 on [r, R]; then E f >= m0"""
        g = f - one*arb(m0) - Y*arb(float(m1))
        for e, h in zip(eta, q.H):
            if e > 0:
                g = g + h*arb(float(e))
        return positive(g, q.t0, q.t1)

    def lower(q, f, tag, rel=.02, ab=1e-6):
        o = q.lp(q.ev(f))
        if o is None:
            return None
        for k in range(6):
            m0 = o[0] - (rel*abs(o[0]) + ab)*2**k
            if q.cert(f, m0, o[1], o[2]):
                q.rec[tag] = [m0, float(o[1]), [float(e) for e in o[2]]]
                return m0
        return None

    def empty(q):
        A = q.Hf
        sc = np.maximum(abs(A).max(1), 1e-9)
        K = len(q.x)
        s = linprog(np.r_[np.zeros(K), 1.0], A_ub=np.hstack([A/sc[:, None], -np.ones((len(A), 1))]), b_ub=np.zeros(len(A)),
                    A_eq=np.vstack([np.r_[np.ones(K), 0], np.r_[q.x**m - 1, 0]]), b_eq=[1, 0], bounds=[(0, None)]*K + [(None, None)], method='highs')
        if s.status or s.fun <= 1e-9:
            return False
        eta = np.maximum(-s.ineqlin.marginals, 0)/sc
        ok = q.cert(one*0, s.fun/2, s.eqlin.marginals[1], eta)              # sum eta_j H_j - m1 Y > s.fun/2 > 0, but E H_j <= 0
        if ok:
            q.rec['empty'] = [s.fun/2, float(s.eqlin.marginals[1]), [float(e) for e in eta]]
        return ok

    def Ftot(q, z, B1, N0):
        """the function F of (5.3); z = (c, k, c', k')"""
        c, k, c2, k2 = [arb(float(t)) for t in z]
        N0, B1 = arb(N0), arb(B1)
        u = F - Q*c - one*k
        v = Y - Q*c2 - one*k2
        tan = N0**TH*(1 - TH)
        lin = TH*N0**(TH - 1)
        return X(n - 2) + (X(n - 2)*L4 - F*(L4*(1 + B1)) + one*(L4*B1) - u*u*(L4 - L2))*E4 - one*up(tan) - X(n, up(lin)) - (Y*Y*NU4 + v*v*(NU2 - NU4))*(q.Nth*arb(q.C))

    def choose(q, B1, N0, iters=10):
        x = q.x
        f1, y, Qf = x**((n - 2)/2), x**m - 1, x**(n + 2) - 1
        e, th, cu = fl(E4), fl(TH), fl(q.Nth)*q.C
        base = x**(n - 2) + e*(L4*(f1*f1 - (1 + B1)*f1 + B1)) - N0**th*(1 - th) - th*N0**(th - 1)*x**n - cu*fl(NU4)*y*y
        a1, a2 = e*(L4 - L2), cu*fl(NU2 - NU4)
        z = np.array([.02, 1., .2, 0.])
        best, W = (-9, None), []
        for _ in range(iters):
            f = base - a1*(f1 - z[0]*Qf - z[1])**2 - a2*(y - z[2]*Qf - z[3])**2
            o = q.lp(f)
            if o is None:
                return None
            if o[0] > best[0]:
                best = (o[0], z.copy())
            W.append(o[3])
            M = np.array(W)
            mm = lambda g: M @ g
            A = [mm(g) for g in (f1*f1, f1*Qf, f1, Qf*Qf, Qf, y*y, y*Qf, y)]
            c0 = mm(base)
            vals = lambda z: c0 - a1*(A[0] + z[0]**2*A[3] + z[1]**2 - 2*z[0]*A[1] - 2*z[1]*A[2] + 2*z[0]*z[1]*A[4]) - a2*(A[5] + z[2]**2*A[3] + z[3]**2 - 2*z[2]*A[6] - 2*z[3]*A[7] + 2*z[2]*z[3]*A[4])
            sc = np.array([.01, .03, .1, .1])
            u = 1/max(1e-6, abs(vals(z)).max())
            s = minimize(lambda w: -w[4], np.r_[z/sc, vals(z).min()*u], constraints=[{'type': 'ineq', 'fun': lambda w: vals(w[:4]*sc)*u - w[4]}], method='SLSQP', options=dict(maxiter=60))
            if s.x[4]/u - best[0] < 1e-5 + 2e-3*abs(s.x[4]/u):
                break
            z = s.x[:4]*sc
        return best

    def main(q):
        """returns 'empty', a positive lower bound of E F, or None"""
        o = q.lp(q.x)
        if o is None:
            return 'empty' if q.empty() else None
        B1 = q.lower(F, 'B1')
        if B1 is None:
            return None
        N0 = (q.d[2] + float(q.Nb))/2
        b = q.choose(B1, N0)
        if b is None or b[0] <= 0:
            return None
        f = q.Ftot(b[1], B1, N0)
        o = q.lp(q.ev(f))
        for fr in (.5, .2, .05):
            if q.cert(f, fr*o[0], o[1], o[2]):
                q.rec.update(z=[float(t) for t in b[1]], N0=N0, final=[fr*o[0], float(o[1]), [float(e) for e in o[2]]])
                return fr*o[0]
        return None

    def near(q, eps):
        """lambda_a = 1: proves F + m1 Y - eps (x-1)^2 >= 0 on [r, R], with a double zero at x = 1"""
        B1 = q.lower(F, 'B1', rel=0, ab=1e-5)
        if B1 is None:
            return None
        x = q.x
        ms = abs(x - 1) > 2e-3
        bb = 1 - B1
        def val(z):
            f = q.ev(q.Ftot((z[0], 1.0, z[1], 0.0), B1, 1.0)) - fl(E4)*L4*bb*(n - 2)/(2*m)*(x**m - 1)
            return (f[ms]/(x[ms] - 1)**2).min()
        z = minimize(lambda z: -val(z), {3: (.037, .2), 4: (.045, .2), 5: (.028, .175)}[n], method='Nelder-Mead', options=dict(maxiter=120)).x
        z = [round(float(t), 5) for t in z]
        # exact cancellation: with N0 = 1, k = 1, k' = 0 the constant and the linear term at x = 1 vanish
        c, c2, B = arb(z[0]), arb(z[1]), arb(B1)
        u, v = F - Q*c - one, Y - Q*c2
        m1 = -E4*L4*(1 - B)*(n - 2)/(2*m)
        g = X(n - 2) - one - (X(n) - one)*TH + ((F - one)*(F - one*B)*L4 - u*u*(L4 - L2))*E4 - (Y*Y*NU4 + v*v*(NU2 - NU4))*(q.Nth*arb(q.C)) + Y*m1 - (X(1) - one)*(X(1) - one)*arb(eps)
        # divide by (t-1)^2: the two remainders are balls that contain 0 (they vanish identically)
        co = g.coeffs()
        for _ in range(2):
            out, acc = [], arb(0)
            for w in co[::-1]:
                acc = acc + w
                out.append(acc)
            assert out[-1].contains(0) and out[-1].rad() < 1e-15
            co = out[:-1][::-1]
        if positive(arb_poly(co), q.t0, q.t1):
            q.rec.update(near=[eps, z[0], z[1]])
            return eps
        return None


def run():
    t0 = time.time()
    recs = []
    grid = {3: dict(near=[1, 1.2, 1.4, 5/3], eps=[2., 2., 2.], main=[]),
            4: dict(near=[1, 1.05, 1.1, 1.2, 1.3, 1.4], eps=[1.]*5, main=[(1.4 + .1*i, 1.4 + .1*(i + 1), 4, False) for i in range(6)]),
            5: dict(near=[1, 1.01, 1.02, 1.03], eps=[.5]*3, main=[(1.03*1.02**i, 1.03*1.02**(i + 1), 8, True) for i in range(42)])}[n]
    print('n = %d;  C_n-constants: M_n = %.5f, Y_n = %.5f' % (n, fl(MN), fl(YN)), '; joint moments (A_p, l_p):', JO.A if JO else None)
    ed = [arb(5)/3 if t == 5/3 else arb(t) for t in grid['near']]
    for la, lb, ep in zip(grid['near'][:-1], grid['near'][1:], grid['eps']):
        lb2 = lb*(1 + 1e-12)
        q = Cell(la, lb2, 1.0, None)
        r = q.near(ep)
        print('  near: lambda in [%.4f, %.4f]  C = %.3f  1 - E F <= %.5f  F + m1 Y >= %.2f (x-1)^2: %s   c, c\' = %s' % (la, lb, q.C, 1 - q.rec['B1'][0], ep, r is not None, q.rec.get('near', [0, 0, 0])[1:]), flush=True)
        recs.append(q.rec)
        assert r is not None
    ne = nn = 0
    mn = 9
    top = (n + 2)/3
    for la, lb, kN, jt in grid['main']:
        if la >= top:
            break
        lb = min(lb, top*(1 + 1e-12))
        Nm = math.sqrt(lb)
        ed = [1 + (Nm - 1)*k/kN for k in range(kN + 1)]
        row = []
        for k in range(kN):
            stack = [(la, lb, ed[k], ed[k + 1] if k < kN - 1 else None, 0)]
            while stack:
                a, b, Na, Nb, dpt = stack.pop()
                q = Cell(a, b, Na, Nb, joint=jt)
                r = q.main()
                if r is None:
                    assert dpt < 6, (a, b, Na, Nb)
                    if dpt % 2 == 0:
                        c = (a + b)/2
                        stack += [(a, c, Na, Nb, dpt + 1), (c, b, Na, Nb, dpt + 1)]
                    else:
                        c = (Na + float(q.Nb))/2
                        stack += [(a, b, Na, c, dpt + 1), (a, b, c, Nb, dpt + 1)]
                    continue
                recs.append(q.rec)
                if r == 'empty':
                    ne += 1
                    row.append('empty')
                else:
                    nn += 1
                    mn = min(mn, r)
                    row.append('%.4f' % r)
        print('  lambda in [%.4f, %.4f]:' % (la, lb), ' '.join(row), flush=True)
    print('n = %d: near cells %d, empty cells %d, cells with E F > 0: %d (smallest certified lower bound %.5f); %d intervals for polynomials, %d boxes for C; %.0f s'
          % (n, len(grid['near']) - 1, ne, nn, mn if nn else 0, CNT[0], CNT[1], time.time() - t0))
    return recs


if __name__ == '__main__':
    R = run()
    if len(sys.argv) > 2:
        json.dump(dict(n=n, joint=JO.A if JO else {}, cells=R), open(sys.argv[2], 'w'))
