# Curated by Paata Ivanisvili
"""Lemma U (Part III): J(S) < 1/2 for all S in the class U (S <= dtheta on the open upper half circle).
Part (i), B<=0: for 0=c_0<...<c_K=1 certify
   R < r_k            on {c >= c_k,       0<=b<=sin^2(om)},
   R - loss < s_k     on {c >= -c_{k+1},  0<=b<=sin^2(om), cm(b) >= c_k},
with  pi^2/2-4 + r_k + s_k < 1.  Variables (chi,eps), 0.3<=chi<=1.6, 0<=eps<=pi/2, om=chi-eps.
Part (ii), B>0: J(f) < 1/2 for -pi/2<=f<=pi/2 (one variable)."""
from ballad import *
def gfun(om):          # sin(om)*ln((1+cos om)/sin om); q=pi/2-om
    s = sin(om); return s*log((1+cos(om))/s)
def side(X):
    x, e = X
    sx, cx, se, ce = sin(x), cos(x), sin(e), cos(e)
    d = x-sx; t = d/(1-cx)
    be = t*ce-se                      # b = sin(om)*be
    R = (2*(1-cx)-x*sx-t*d)*ce+(x*(2+cx)-3*sx)*se
    k1 = (PI/2-e)*ce+se; n = (PI/2-k1)/(1+ce)
    La = n*(se+ce*(PI-e))-(2+2*ce-(PI/2-e)*se)+k1*(PI-e)
    Q = R-(PI*PI/2-4)+La               # R - loss(eps)
    return dict(be=be, R=R, Q=Q, base=cos(x-e)-2*d*se-2*t*sx*ce, over=be-sin(x-e))
def full(X):
    x, e = X; D = side(X)
    D["c"] = D["base"]-D["be"]*gfun(x-e)
    return D
def test(kind, ck, ck1, thr, bmax):
    def T(box):
        balls = [ball(*b) for b in box]; cen = [arb((lo+hi)/2) for lo, hi in box]
        om = balls[0]-balls[1]
        if bool(om < 0): return "om<0", None
        reg = bool(om > 0)
        enc, gr = enclose(full if reg else side, balls, cen)
        if neg(enc, "be"): return "b<0", None
        if pos(enc, "over"): return "b>cos^2 q", None
        if not reg:
            # 0 <= gfun <= 0.6628 (its maximum is 0.66274...)
            enc["c"] = _balls_first(enc["base"])-_balls_first(enc["be"])*ball(0, "0.6628"); gr["c"] = gr["base"]
        val = "R" if kind == "R" else "Q"; lim = ck if kind == "R" else -ck1
        if all_or(enc[val], lambda z: bool(z < thr)): return val+" small", None
        if all_or(enc["c"], lambda z: bool(z < lim)): return "c too small", None
        if kind == "Q" and reg:
            b = balls[0]; s = (balls[0]-balls[1]).sin()*_balls_first(enc["be"])
            if bool(s > bmax): return "cm(b)<c_k", None
        return None, widest(gr[val], box) if (box[0][1]-box[0][0]) < 0.05 else 0
    return T
def _balls_first(x): return x[1] if isinstance(x, tuple) else x
def all_or(x, f): return any(f(z) for z in (x if isinstance(x, tuple) else (x,)))
def cm(b):             # max over q of sin q - b G(q), attained for cos^2 q=b; decreasing in b
    b = arb(b); s = (1-b).sqrt(); return s-b*((1+s)/b.sqrt()).log()
def Jf(X):
    f, = X
    a, b = 1+sin(f), cos(f); lD = 3*PI/2-f; e = lD+b
    r0 = a/e; psi = PI/2-2*atan(r0); t = (lD*lD-a*a-b*b)/(2*e)
    return dict(J=t*(PI/2-e*arb(0.5))+psi*(b+t)-(PI/2-f)*b*arb(0.5)-arb(0.5))
if __name__ == "__main__":
    L0 = PI*PI/2-4
    # 0<=gfun(om)=cos q G(q)<=0.6628 for 0<=q=pi/2-om<pi/2: sin q G(q) increases, the maximum is at the point q*
    # with sin q* G(q*)=1 and has the value cot(q*); q*>0.9855
    G = lambda y: ((1+y.sin())/y.cos()).log()
    q0 = arb("0.9855"); assert bool(q0.sin()*G(q0) < 1) and bool(q0.cos()/q0.sin() < arb("0.6628"))
    c = [0, .1, .2, .3, .4, .5, .6, .7, .8, 1.0]
    # thresholds r_k, s_k (numerical suprema plus about 0.002)
    import sys
    from thresholds import r, s
    dom = [(0.3, 1.6), (0.0, 1.5707963267948968)]
    # chi<=0.3: R<=A1(0.3)+A2(0.3)
    x = arb("0.3"); t = (x-x.sin())/(1-x.cos()); A1 = 2*(1-x.cos())-x*x.sin()-t*(x-x.sin()); A2 = x*(2+x.cos())-3*x.sin()
    print("chi<=0.3: R <=", (A1+A2).str(5)); worst = arb(0); tot = 0
    for k in range(len(c)-1):
        # b_k with cm(b_k)<c_k : on b>b_k we have cm(b)<c_k
        bk = 1.0
        if c[k] > 0:
            lo, hi = 1e-9, 0.999
            for _ in range(60):
                m = (lo+hi)/2
                if bool(cm(m) < arb(c[k])): hi = m
                else: lo = m
            bk = hi; assert bool(cm(bk) < arb(c[k]))
        n1, c1, b1 = bnb(dom, test("R", arb(c[k]), None, arb(r[k]), None))
        n2, c2, b2 = bnb(dom, test("Q", None, arb(c[k+1]), arb(s[k]), arb(bk)))
        S = L0+arb(r[k])+arb(s[k]); ok = bool(S < 1) and not b1 and not b2; tot += n1+n2
        print("k=%2d c in [%.2f,%.2f] r=%.4f s=%.4f b_k=%.4f  sum=%s  boxes %d+%d failed %d+%d  %s" % (k, c[k], c[k+1], r[k], s[k], bk, S.str(7), n1, n2, len(b1), len(b2), "OK" if ok else "NOT OK"), c1, c2)
        if b1 or b2: print("   ", b1[:2], b2[:2])
        if bool(S > worst): worst = S
    print("part (i): 2J <=", worst.str(8), " boxes", tot)
    def T1(box):
        enc, gr = enclose(Jf, [ball(*box[0])], [arb((box[0][0]+box[0][1])/2)])
        return ("J<1/2" if neg(enc, "J") else None), 0
    n, cc, bad = bnb([(-1.5707963267948968, 1.5707963267948968)], T1)
    print("part (ii): J(f)<1/2 on [-pi/2,pi/2]: boxes", n, cc, "failed", len(bad))
