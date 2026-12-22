# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic, python-flint) of the one- and two-variable inequalities (3.4)-(3.7) of IDEA_mean_width.md for d = 5, 6.
import sys
from flint import arb, acb, ctx
ctx.prec = 80
half = arb(1)/2

def ball(a, b):                      # interval [a,b] as a ball
    a, b = arb(a), arb(b)
    return (a+b)/2 + (b-a)/2*arb(0, 1)

def r_max(d, eps):                   # r_d(eps) of (1.2)
    tp = 1 - d*eps/(d+1)
    return ((d*d-1+tp*tp).sqrt()-tp)/(d-1)

def A1(d, tau, der=0):               # A(tau;1) for psi^sharp and its derivative in tau
    tau = arb(tau); bp = arb(d-1)/d
    def K(m, _):
        D2 = 1-2*m*tau+m*m
        return 3*m*D2**(-arb(5)/2) if der else D2**(-arb(3)/2)
    f1 = lambda m, a: (bp-m)*K(m, a)
    f2 = lambda b, a: (d-1)**2*(1-b)**2/(d*((d-1)+b))*K(-b, a)
    v = acb.integral(f1, 0, bp)+acb.integral(f2, 0, 1)
    return v.real/4

def o4(r, tau):                      # 4*o(r,tau), form that is regular for tau -> 1, r > 1 ; e = 1-tau
    Dp, Dm = (1+r*r+2*r*tau).sqrt(), (1+r*r-2*r*tau).sqrt()
    e = 1-tau
    return Dp, Dm, tau*((r+tau+Dp).log()+(r-tau+Dm).log())+2*r.log()-(Dm-1+r*tau).log()-(1+r*tau+Dp).log(), e

def J_low(d, r, tau_a, tau_b, near1=False):   # lower bound ball for J_d(tau;r), tau in [tau_a,tau_b]
    tau = ball(tau_a, tau_b); Dp, Dm, v, e = o4(r, tau)
    if near1:                        # (1-tau)log(1-tau^2) >= e_a*log(e_a*(1+tau_a)) with e_a=1-tau_a <= 0.15 (x log x decreasing on (0,1/e))
        ea = 1-arb(tau_a); extra = ea*(ea*(1+arb(tau_a))).log(); v = v+ball(extra.lower(), 0)
    else:
        v = v+e*(1-tau*tau).log()
    c = arb(d+1)/d
    return c/2+(1-arb(1)/d)*(Dp+Dm)/4+c*v/4

def run(d, e2, kappa):
    e2 = arb(e2); kappa = arb(kappa); out = []
    need = (r_max(d, e2)-1)/e2
    ts = -1+e2; a, b = A1(d, ts), A1(d, ts, 1); a0, b0 = A1(d, '-0.1'), A1(d, '-0.1', 1)
    out.append('d=%d eps2=%s: A1(ts)=%s, A1\'(ts)=%s, needed %s ; A1(-.1)=%s, A1\'(-.1)=%s' % (d, e2.str(4), a.str(6), b.str(6), need.str(6), a0.str(6), b0.str(6)))
    ok = (a > need) and (b < 0)
    # tau >= ts : (1+tau)A1(tau) > r(e2)-1 ; use tangent lines at ts (on [ts,tm]) and at -.1 (on [tm,1])
    R = r_max(d, e2)-1; tm = arb('-0.7')
    for x in (ts, tm):
        ok = ok and (((1+x)*(a+b*(x-ts))) > (R if x is tm else R*(1-arb('1e-12')))) if x is tm else ok
    ok = ok and all(((1+x)*(a0+b0*(x+arb('0.1')))) > R for x in (tm, arb(1)))
    out.append('   part I (psi sharp, eps <= eps2): %s' % ('OK' if ok else 'FAILED'))
    # part II (f_d)
    n = 0; worst = None
    stack = [(ts, arb(0))]; okk = True
    while stack:                      # tau <= 0 : r = r_d(1+tau)
        l, u = stack.pop(); tau = ball(l, u); r = r_max(d, 1+tau); n += 1
        val = J_low(d, r, l, u)-r+kappa*(r-1)*tau
        if val > 0:
            w = float(val.lower()); worst = w if worst is None else min(worst, w); continue
        if (u-l) < arb('1e-5'): okk = False; out.append('   fail at tau=%s' % l.str(5)); break
        m = ((l+u)/2).mid(); stack += [(l, m), (m, u)]
    out.append('   part II, tau<=0: %s, %d intervals' % ('OK' if okk else 'FAILED', n))
    n = 0; okk2 = True; r1, r2 = r_max(d, e2).lower(), r_max(d, arb(1)).upper()
    stack = [(arb(0), arb(1), arb(r1), arb(r2))]
    while stack:
        l, u, p, q = stack.pop(); n += 1; r = ball(p, q); near = bool(l > arb('0.85'))
        val = None
        if near or u < 1:
            val = J_low(d, r, l, u, near1=near)-r+kappa*(r-1)*ball(l, u)
            if val > 0: continue
        if n > 400000: okk2 = False; out.append('   too many cells, at tau=%s r=%s' % (l.str(5), p.str(6))); break
        if (u-l)*arb('0.3') > (q-p): m = ((l+u)/2).mid(); stack += [(l, m, p, q), (m, u, p, q)]
        else: m = ((p+q)/2).mid(); stack += [(l, u, p, m), (l, u, m, q)]
    out.append('   part II, tau>=0: %s, %d cells' % ('OK' if okk2 else 'FAILED', n))
    print('\n'.join(out), flush=True)
    return ok and okk and okk2

if __name__ == '__main__':
    res = [run(5, '0.18', '0.12'), run(6, '0.18', '0.12')]
    print('ALL OK' if all(res) else 'NOT ALL OK')
