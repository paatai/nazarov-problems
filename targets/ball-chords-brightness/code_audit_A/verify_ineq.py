# Curated by Paata Ivanisvili
# Hostile audit A: independent rigorous verification of (7.2) and (7.3) of constructor_A.md in ball arithmetic (Arb through python-flint, all roundings outward).
# Written without reading code_A.  Unlike the constructor I do not use the relaxation (5.4) with a parameter mu: f_p(a,w) itself is bounded from below on boxes in (Q,a,w).
#   p=1:  f_1 > min(2+2 D_1(eta), 4)     for 9/4 <= Q <= 80,    m(Q)   <= a <= 1, all w >= 1
#   p=2:  f_2 > min(2+2 D_2(eta), 2.62)  for 100/81 <= Q <= 80, m(Q)^2 <= a <= 1, all w >= 1
# Monotonicity used (checked by hand): eta(Q) is increasing, D_p(eta) is increasing, the first term of f_p increases in Q, a, w, the denominator z = rho_1+(w-1) rho_3^+ increases in w.
import sys, time
from flint import arb, acb, ctx
ctx.prec = 64
def R(x, y=None):                       # exact rational number
    from flint import fmpq
    return arb(fmpq(x, y)) if y else arb(x)
def hull(lo, hi): return lo.union(hi)
def up(x): return x.mid()+x.rad()       # upper end point (exact ball arithmetic: enclose, then take .upper())
def eta(Q): return 1-1/Q.sqrt() if Q <= 9 else R(1, 2)+Q/54      # called at exact end points only
def integral(g): return acb.integral(lambda t, d: g(t), acb(1), acb(2)).real
def D1(e): return integral(lambda t: (1-(-2*e*t.log()).exp())**2+acb(e)/2*(1-(-4*e*t.log()).exp()))
def D2(e): return e/2*integral(lambda t: (2-(-4*e*t.log()).exp()).log())
L2 = arb(2).log()
def m_low(Q0, Q1):                      # lower bound of m(Q) on [Q0,Q1]
    e1 = eta(Q1); b = (-2*e1*L2).exp().lower()
    if Q0 >= 9:
        q = hull(1/Q1.sqrt(), 1/Q0.sqrt()); g = 1-3*q
        if g > 0:
            lam = 2*g*(1-q)
            if lam < 2:
                c = (-(1+lam*L2+lam*lam/(2-lam)).log()/g).exp().lower()
                if c > b: b = c
    return b
def Jup(p, q, a):                       # upper bound of J_p^+ on balls q, a
    J = (2-3*q)*(1-a)-q*a*a/4 if p == 1 else 3*(1-q)-(R(5, 2)-3*q)*a-q*a*a/4
    J = J.upper(); return J if J > 0 else arb(0)
def fine(p, Q0, Q1, a0, a1, w0, w1, G):
    q0 = (1/Q1.sqrt()).lower(); q = hull(1/Q1.sqrt(), 1/Q0.sqrt()); a = hull(a0, a1)
    first = Q0*a0*a0*((1+w0)/2)**2 if p == 1 else Q0*a0*w0
    if first > G: return True
    if w1 is None: return False
    b0 = 2-a1; z = 1-q0*a0/2+(w1-1)*Jup(p, q, a)/b0
    return bool(first+(b0**4 if p == 1 else b0**3)/(4*z*z) > G)
def slab(p, Q0, Q1, G, stat):
    m = m_low(Q0, Q1); m = m if p == 1 else (m*m).lower()
    amin = m; w_max = 2/(Q0*amin*amin).sqrt()*2 if p == 1 else 3/(Q0*amin)   # beyond w_max the first term alone exceeds G; this is verified, not assumed
    w_max = arb(int(float(w_max.upper()))+2); st = [(amin, arb(1), arb(1), w_max)]
    if not fine(p, Q0, Q1, amin, arb(1), w_max, None, G): return False
    while st:
        a0, a1, w0, w1 = st.pop(); stat[0] += 1
        if fine(p, Q0, Q1, a0, a1, w0, w1, G): continue
        if float(a1-a0) < 2e-4 and float(w1-w0) < 2e-4: return False
        if float((a1-a0)/a0) > float((w1-w0)/w0): c = ((a0+a1)/2).mid(); st += [(a0, c, w0, w1), (c, a1, w0, w1)]
        else: c = ((w0+w1)/2).mid(); st += [(a0, a1, w0, c), (a0, a1, c, w1)]
    return True
def run(p, num, den, Qend, cap):
    # Q is covered by [Q_i,Q_{i+1}] with exact dyadic end points; the first left end point is rounded down
    Q0 = R(num, den).lower(); n = 0; stat = [0]; step = 2.0**-6; t = time.time(); tight = (9, None)
    while Q0 < Qend:
        h = step
        while True:
            Q1 = (Q0+arb(h)).mid(); Q1 = arb(Qend) if Q1 > Qend else Q1
            if Q0 < 9 and Q1 > 9: Q1 = arb(9)
            G = (2+2*(D1 if p == 1 else D2)(eta(Q1))).upper(); G = G if G < cap else cap
            if slab(p, Q0, Q1, G, stat): break
            h /= 2
            if h < 1e-6: print('FAILED at Q =', Q0); return False
        n += 1; step = min(h*2, 2.0); 
        if h < tight[0]: tight = (h, float(Q0))
        Q0 = Q1
    print('p=%d: verified for %d/%d <= Q <= %d; %d slabs in Q, %d boxes, smallest slab %.1e near Q=%.3f, %.0f s' % (p, num, den, Qend, n, stat[0], tight[0], tight[1], time.time()-t)); return True
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n')
    for e in (R(1, 3), R(1, 2), R(2, 3), R(3, 2)): print('D_1(%s) = %s,  D_2 = %s' % (e, D1(e), D2(e)))
    run(1, 9, 4, 80, arb(4)); sys.stdout.flush(); run(2, 100, 81, 80, R(262, 100))
