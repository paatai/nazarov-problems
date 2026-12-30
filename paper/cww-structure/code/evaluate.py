# Curated by Paata Ivanisvili
"""Computes B(x) for 1<x<sqrt3 by the recursion of the paper (multiprecision, NOT a certificate).   Usage: python3 evaluate.py x [level]
A label s = k/2^n of zone i is the pair (k,n) in lowest terms.  arc(i,(k,n),xi) = (Y, G, dY/dxi): coordinate of X_s(xi), defect G_{H_s} there and
derivative; it solves  a = X_{s-}(xi-Ph(a,b)), b = X_{s+}(xi-Rh(a,b))  by Newton's method, starting from the previous solution."""
import sys, scaled, chain
from scaled import *
Q = chain.run(verbose=False); scaled.ctx.prec = 240; SC = [Scale(arb(t.mid())) for t in Q["T"][:9]]; last = {}; corners = {}; TOL = 1e-10
m = lambda x: arb(x.mid())
def start(key, xi, a, b):
    """first guess: linear extrapolation from the last solution"""
    if key not in last: return a, b
    x0, a0, b0, a1, b1 = last[key]; return m(a0+a1*(xi-x0)), m(b0+b1*(xi-x0))
def newton(S, A, B, key, xi, a, b):
    """solve a=A(P), b=B(R); A,B return (Y,G,dY); derivatives of Ph,Rh in Y are -pa,-pb,-ra,-rb"""
    a, b = start(key, xi, a, b); done = False
    while True:
        R, P, _g = S.RPg(a, b); ra, rb, pa, pb, Ma, Mb = S.slopes(a, b); u, v = A(m(-P)), B(m(-R)); F, G = u[2], v[2]; D = 1-pa*F-rb*G+(pa*rb-pb*ra)*F*G
        if done: break
        f, g = m(u[0]-a), m(v[0]-b); da, db = m((f*(1-G*rb)+g*F*pb)/D), m((g*(1-F*pa)+f*G*ra)/D); a, b = m(a+da), m(b+db); done = abs(float(da))+abs(float(db)) < TOL
    a1, b1 = m(F*(1-(rb-pb)*G)/D), m(G*(1+(ra-pa)*F)/D); last[key] = (xi, a, b, a1, b1)
    return m(S.yM(a, b)), m((u[1]+v[1])/2-S.psih(a, b)), m(Ma*a1+Mb*b1)
def integer(i, xi):
    """the point of the integer arc i with lambda-value xi T_i^4, unit T_i"""
    if i == 0: return ONE, m(Q["G"][0]), arb(0)
    S = SC[i-1]; rho = m(SC[i].T/S.T); r4 = m(rho**4); key = ("int", i); a, b = start(key, xi, ONE, m(1-2*Q["z"][i-1])); done = False
    while True:
        R, P, g = S.RPg(a, b); ra, rb, pa, pb, Ma, Mb = S.slopes(a, b); u = integer(i-1, m(g)); F = u[2]; q = 1+F*(ra-pa); D = -rb*q+ra*F*(rb-pb)
        if done: break
        f = m(u[0]-a); h = m(xi*r4-R); da, db = m((-f*rb-h*F*(rb-pb))/D), m((h*q+f*ra)/D); c = min(1.0, 0.03/max(1e-9, abs(float(db)))); a, b = m(a+da*c), m(b+db*c); done = abs(float(da))+abs(float(db)) < TOL
    a1, b1 = m(-r4*F*(rb-pb)/D), m(r4*q/D); last[key] = (xi, a, b, a1, b1)
    return m(S.yM(a, b)/rho), m((u[1]/2-S.psih(a, b))/rho**5), m((Ma*a1+Mb*b1)/rho)
def corner(i):
    """lambda-value, coordinate and defect at the left end x_c of dom_1, zeta_c as in zone_graph.py"""
    if i not in corners:
        S = SC[i]; a = ONE; b = arb(["-1.074", "-0.6", "-0.412", "-0.354", "-0.342", "-0.338"][min(i, 5)])       # 1-2 zeta_c
        for _ in range(30): a = integer(i, m(S.RPg(a, b)[2]))[0]
        corners[i] = (m(S.RPg(a, b)[0]), m(S.yM(a, b)), m(integer(i, m(S.RPg(a, b)[2]))[1]/2-S.psih(a, b)))
    return corners[i]
def arc(i, s, xi):
    k, n = s
    if n == 0:
        if k == 0: return integer(i, xi)
        if xi >= corner(i)[0]: return corner(i)[1], corner(i)[2], arb(0)
        r = m(SC[i+1].T/SC[i].T); Y, G, d = integer(i+1, m(xi/r**4)); return m(Y*r), m(G*r**5), m(d/r**3)
    u, v = red(k-1, n), red(k+1, n); key = (i, s); g = (ONE, ONE) if key in last else (arc(i, u, xi)[0], arc(i, v, xi)[0])
    return newton(SC[i], lambda p: arc(i, u, m(xi+p)), lambda q: arc(i, v, m(xi+q)), key, xi, *g)
def red(k, n):
    while n > 0 and k % 2 == 0: k //= 2; n -= 1
    return (k, n)
chk = lambda S, xi: (1-(-xi*S.T4).exp())/S.T4
def D(i, s, xi):
    """D_s(xi) of (6.1), its derivative, the coordinate of X_s(xi)"""
    Y, G, d = arc(i, s, xi); S = SC[i]; t = S.dPhi(Y, arb(0)); return m(chk(S, xi)*t-G), m(t*(-xi*S.T4).exp()), Y
def cross(i, s, t, xi):
    """the value xi with D_s = D_t, and the two points"""
    for _ in range(60):
        a, da, Ys = D(i, s, xi); b, db, Yt = D(i, t, xi); e = m((a-b)/(da-db)); xi = m(xi-e)
        if abs(float(e)) < 1e-10: break
    return xi, Ys, Yt
def value(i, Y, G): S = SC[i]; x = S3-S.T*Y; return m(Q["c"]*(PhiG(x)-PH3*S.T**5*G))
def on_arc(i, s, Y, xi):
    for _ in range(80):
        y, G, d = arc(i, s, xi); e = m((Y-y)/d); xi = m(xi+e)
        if abs(float(e)) < 1e-10: break
    return arc(i, s, xi)[1]
def B(x, level=4):
    """B(x) and a description of the position of x"""
    x = arb(x); i = 0
    while True:                                                                  # zone: r_i <= x < r_{i+1}
        S = SC[i]; Y = m((S3-x)/S.T); X0 = [0.158, 0.134, 0.116, 0.111, 0.11][min(i, 4)]; s, t = (0, 0), (1, 0); xi = cross(i, s, t, arb(X0))
        if i == 0 and x == 1: return arb("0.5"), "I_0"
        ql = None; st = (s, t, xi)
        for n in range(level+1):
            s, t, (xi, Ys, Yt) = st; k = s[0]*2**(n-s[1])
            if n == level: break
            u = (2*k+1, n+1); c1 = cross(i, s, u, xi); c2 = cross(i, u, t, xi)
            if Y >= c1[2]: st = (s, u, c1)
            elif Y >= c2[1]: G = on_arc(i, u, Y, xi); return value(i, Y, G), "arc I_{%d+%d/%d}" % (i, 2*k+1, 2**(n+1))
            else: st = (u, t, c2)
        if t == (1, 0) and Y < Yt:                                               # right of q_{i+1}: arc I_{i+1} or the next zone
            r = cross(i+1, (0, 0), (1, level) if level else (1, 0), arb([0.158, 0.134, 0.116, 0.111, 0.11][min(i+1, 4)]))
            if S3-SC[i+1].T*r[1] >= x: return value(i, Y, on_arc(i, t, Y, xi)), "arc I_%d" % (i+1)
            i += 1; continue
        if s == (0, 0) and Y > Ys: return value(i, Y, on_arc(i, s, Y, xi)), "arc I_%d" % i
        t0 = S.dPhi(Y, arb(0)); d = D(i, s, xi)[0]; return value(i, Y, m(chk(S, xi)*t0-d)), "gap of level %d after label %d+%d/%d" % (level, i, k, 2**level)
def end(i, s, side, n):
    """end point of the arc of s (side=1: r_s, side=-1: q_s): zero of the one-sided slope d_s^+-, the terms of level > n of (6.8) replaced by a geometric series"""
    k = s[0]*2**(n-s[1]); u = red(k+side, n); xi = [arb("0.158"), arb("0.134"), arb("0.116"), arb("0.111")][i]
    for lev in range(n+1):                                                       # start: descend to the gap next to s
        j = s[0]*2**(lev-s[1]) if lev >= s[1] else None
        if j is not None: xi = cross(i, s, red(j+side, lev), xi)[0]
        else: v = 2**lev*s[0]//2**s[1]; xi = cross(i, red(v, lev), red(v+1, lev), xi)[0]
    for _ in range(40):
        a, da, Ya = D(i, s, xi); b, db, Yb = D(i, u, xi); g = SC[i].psih(max(Ya, Yb, key=float), min(Ya, Yb, key=float)); e = m((b-a+arb(16)/7*g*(-xi*SC[i].T4).exp())/(db-da)); xi = m(xi-e)
        if abs(float(e)) < 1e-14: break
    return S3-SC[i].T*D(i, s, xi)[2], xi*SC[i].T4
def table(n):
    print("  s     q_s             r_s             log c - L(q_s)   log c - L(r_s)      (depth %d)" % n)
    for i in range(3):
        for s in ((1, 2), (1, 1), (3, 2), (1, 0)):
            q = end(i, s, -1, n); r = end(i+1, (0, 0), 1, n) if s == (1, 0) else end(i, s, 1, n)
            print("%5.2f  %s  %s  %s  %s" % (i+s[0]/2**s[1], q[0].str(11, radius=False), r[0].str(11, radius=False), q[1].str(8, radius=False), r[1].str(8, radius=False)), flush=True)
    print("log c - L(1+) = %s" % end(0, (0, 0), 1, n)[1].str(9, radius=False))
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "table": table(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif len(sys.argv) > 1:
        for lev in ([int(sys.argv[2])] if len(sys.argv) > 2 else range(1, 5)): v, w = B(sys.argv[1], lev); print("level %d: B(%s) = %s   (%s)" % (lev, sys.argv[1], v.str(14, radius=False), w))
