# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic, python-flint) of the inequalities for d = 4 in IDEA_mean_width.md, Section 5:
# J(tau;r) > r + c_i tau for r in [r_i,r_{i+1}], -1+eps_4(r_i) <= tau <= 1, function g_+-, (rho,sigma,a*) = (.9,1.25,.95).
import numpy as np
from flint import arb, ctx
from check_d5_d6 import ball, r_max, A1
ctx.prec = 80
Q = lambda s: arb(s)
def xlogx(x, x_up):                  # enclosure of x log x for a ball x contained in [0,x_up]
    if x > 0: return x*x.log()
    assert x_up < arb('0.36'); return ball((x_up*x_up.log()).lower(), 0)

class Prim:                          # primitives S0,S1,S2,SL of (5.3) at the point m, for tau (ball), e = 1-tau with upper bound e_up
    def __init__(s, tau, e, e_up):
        s.t, s.e = tau, e; s.x = e*(1+tau); s.xl = xlogx(e, e_up)
        s.eL = s.xl+e*(1+tau).log()                 # (1-tau)log(1-tau^2)
        s.xL = (1+tau)*s.eL                         # (1-tau^2)log(1-tau^2)
    def at(s, m):
        t = s.t; D = (s.x+(m-t)*(m-t)).sqrt()
        S0 = (m-t)/D; S1 = (m*t-1)/D
        c2 = s.x; sg = 1 if (m-t) > 0 else (-1 if (m-t) < 0 else 0)
        if sg == 0: ash = c2*((m-t+D).log())-s.xL/2 if s.x > 0 else None
        else: ash = sg*(c2*(abs(m-t)+D).log()-s.xL/2)
        S2 = t*t*(m-t)/D-2*t*c2/D+ash-c2*(m-t)/D
        am = abs(m); L = am.log()
        u, w = D+m-t, D+t-m
        if m > 0 and (m*t-1) > 0: T = (D-1+m*t).log()-t*u.log()
        elif (m-t) > 0: T = 2*L+s.x.log()-(D+1-m*t).log()-t*u.log()
        else: T = 2*L+s.eL-(D+1-m*t).log()+t*w.log()
        SL = (S1-1)*L+T
        return S0, S1, S2, SL
    def zero(s): t = s.t; return -t, -arb(1), None, s.xl+(1+t).log()-arb(2).log()
    def pinf(s): t = s.t; return arb(1), t, None, (1+t).log()-t*arb(2).log()
    def minf(s): t = s.t; return -arb(1), -t, None, s.xl-t*(1+t).log()+t*arb(2).log()

def J(d, r, tau, e, e_up, par):
    rho, sig, as_ = par; bp = (d-1)*r/d; k = arb(d+1)/d; a2 = bp/(1-sig/d); b1, b2, b3 = rho*as_, sig*as_, sig*a2; L = sig-1/sig
    w1 = lambda a, b: (1/a+1/b)*(bp+k*b)
    gm1, gm2 = w1(as_, b1)-2, w1(as_, b2)-2
    gm3 = gm2+bp*(1/b3-1/b2)+k*sig*(b3/b2).log(); gp2 = 2-bp*(1/as_-1/a2)-k*sig*(a2/as_).log()
    p = Prim(tau, e, e_up)
    pts = dict(mi=p.minf(), m3=p.at(-b3), m2=p.at(-b2), m1=p.at(-b1), z=p.zero(), s=p.at(as_), a2=p.at(a2), pi=p.pinf())
    def I(lo, hi, c0, c1, cL, c2=None):
        A, B = pts[lo], pts[hi]; v = c0*(B[0]-A[0])+c1*(B[1]-A[1])+cL*(B[3]-A[3])
        return v if c2 is None else v+c2*(B[2]-A[2])
    v = I('z', 's', bp, 2-bp/as_+k*rho*as_.log(), -k*rho)
    v += I('s', 'a2', bp, 2-bp/as_+k*sig*as_.log(), -k*sig)
    v += I('a2', 'pi', arb(0), gp2+L*a2.log(), -L)
    v += I('m1', 'z', bp, -(gm1-bp/b1-k*rho*b1.log()), -k*rho)
    v += I('m2', 'm1', bp, -(bp/as_+k-2), arb(0), k/as_)
    v += I('m3', 'm2', bp, -(gm2-bp/b2-k*sig*b2.log()), -k*sig)
    v += I('mi', 'm3', arb(0), -(gm3-L*b3.log()), -L)
    return v/4

PAR = (Q('0.9'), Q('1.25'), Q('0.95'))
def eps_of_r(d, r):                  # inverse function of r_d
    Y = (d-1)*r; tp = (d*d-1-Y*Y)/(2*Y); return (1-tp)*(d+1)/d

def test_formula():
    M = 400000; th = (np.arange(M)+.5)/M*np.pi-np.pi/2; cb = np.cos(th); tb = np.tan(th); d = 4; mx = 0
    for r in (1.01, 1.08, 1.165):
        rho, sig, as_ = .9, 1.25, .95; bp = .75*r; k = 1.25; a2 = bp/(1-sig/4); b1, b2, b3 = rho*as_, sig*as_, sig*a2; L = sig-1/sig
        w1 = lambda a, b: (1/a+1/b)*(bp+k*b); gm1, gm2 = w1(as_, b1)-2, w1(as_, b2)-2
        gm3 = gm2+bp*(1/b3-1/b2)+k*sig*np.log(b3/b2); gp2 = 2-bp*(1/as_-1/a2)-k*sig*np.log(a2/as_)
        gp = lambda a: np.where(a < as_, 2+bp*(1/a-1/as_)+k*rho*np.log(as_/a), np.where(a < a2, 2-bp*(1/as_-1/a)-k*sig*np.log(a/as_), gp2-L*np.log(a/a2)))
        gm = lambda b: np.where(b < b1, gm1+bp*(1/b-1/b1)-k*rho*np.log(b1/b), np.where(b < b2, w1(as_, b)-2, np.where(b < b3, gm2+bp*(1/b-1/b2)+k*sig*np.log(b/b2), gm3+L*np.log(b/b3))))
        x = np.exp(np.linspace(-7, 6, 1500)); a, b = np.meshgrid(x, x, indexing='ij'); W = np.maximum(a, bp+b/4)+b
        print('   r=%.3f: min of (1/a+1/b)W-g_+(a)-g_-(b) on a grid: %.1e' % (r, ((1/a+1/b)*W-gp(a)-gm(b)).min()))
        for t in (-.95, -.5, .1, .7, .97, .9999):
            m = t+np.sqrt(1-t*t)*tb; A = np.abs(m); num = (cb*A*np.where(m >= 0, gp(A), gm(A))).sum()*np.pi/M/4
            mx = max(mx, abs(num-float(J(4, Q(r), Q(t), 1-Q(t), 1-Q(t), PAR).mid())))
    print('   closed form of J against numerical integration: largest difference %.1e' % mx)

def hull_c(r):                       # non-rigorous choice of the slope c
    t0 = float(eps_of_r(4, Q(r)).mid())-1; ta = np.concatenate([t0+(1-t0)*np.linspace(0, .999, 60), [.9999]])
    y = np.array([float(J(4, Q(r), Q(t), 1-Q(t), 1-Q(t), PAR).mid()) for t in ta]); lo, hi = -2., 2.
    f = lambda c: (y-c*ta).min()
    for _ in range(60):
        a, b = lo+(hi-lo)/3, hi-(hi-lo)/3
        lo, hi = (a, hi) if f(a) < f(b) else (lo, b)
    return (lo+hi)/2, f((lo+hi)/2)-r

if __name__ == '__main__':
    test_formula()
    # small eps : psi sharp, eps <= .05
    d = 4; e2 = Q('0.05'); ts = -1+e2; R = r_max(d, e2)-1; a, b = A1(d, ts), A1(d, ts, 1); a0, b0 = A1(d, '-0.1'), A1(d, '-0.1', 1); tm = Q('-0.8')
    a8, b8 = A1(d, '-0.85'), A1(d, '-0.85', 1)
    ok = bool(a > R/e2) and bool(b < 0) and bool(a8*(1+ts) > 0)
    # on [-.95,1]: A1 >= A1(-.1)+A1'(-.1)(tau+.1) ; (1+tau)A1 > R there once (1+ts)*(a0+b0*(ts+.1)) + ... ; use two tangents
    x1 = Q('-0.9'); ok = ok and bool((1+x1)*(a+b*(x1-ts)) > R) and bool((1+x1)*(a0+b0*(x1+Q('0.1'))) > R) and bool(b0 > 0)
    print('small eps (eps<=.05, r<=%s): A1(-.95)=%s > %s, A1\'(-.95)=%s ; A1(-.1)=%s, A1\'(-.1)=%s : %s' % ((1+R).str(6), a.str(6), (R/e2).str(6), b.str(5), a0.str(6), b0.str(5), 'OK' if ok else 'FAILED'))
    rc = Q('1.165'); n = 31; cells = 0; allok = ok; mmin = 9
    grid = [Q('1.01')+(rc-Q('1.01'))*i/n for i in range(n+1)]
    for i in range(n):
        r0, r1 = grid[i], grid[i+1]; c, marg = hull_c(float((r0+r1).mid())/2); mmin = min(mmin, marg); c = Q(round(c, 4))
        lo = (-1+eps_of_r(d, r0)).lower(); stack = [(arb(lo), arb(1), r0, r1)]
        while stack:
            l, u, p, q = stack.pop(); cells += 1
            if cells > 3000000: allok = False; print('   too many cells'); break
            val = None
            try:
                tau = ball(l, u); e = ball(1-u, 1-l); val = J(d, ball(p, q), tau, e, 1-l, PAR)-ball(p, q)-c*tau
            except (AssertionError, TypeError, ValueError): val = None
            if val is not None and val.is_finite() and val > 0: continue
            if (u-l) < Q('1e-7'): allok = False; print('   failure near tau=%s r=%s' % (l.str(6), p.str(6))); break
            if (u-l) > 2*(q-p): m = ((l+u)/2).mid(); stack += [(l, m, p, q), (m, u, p, q)]
            else: m = ((p+q)/2).mid(); stack += [(l, u, p, m), (l, u, m, q)]
    print('eps>=.05: r in [1.01,1.165], %d subintervals, %d cells, smallest margin (not rigorous) %.4f : %s' % (n, cells, mmin, 'OK' if allok else 'FAILED'))
    print('eps_4(1.165) = %s' % eps_of_r(4, rc).str(6)); print('ALL OK' if allok else 'NOT ALL OK')
