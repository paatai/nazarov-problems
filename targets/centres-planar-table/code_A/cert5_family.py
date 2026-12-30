# Curated by Paata Ivanisvili
"""Part III, Lemma III.9: inequalities for the three-parameter family K(phi1,phi2,lU):
upper part  X=(1+B/cos^2)dtheta on [-phi1,phi2], |X|=lU>=I, I=phi1+phi2, |phi1|<=phi2<pi/2 (so b>=0);
lower part  a vertical edge of length t at the right end and one more edge (length l, angle psi).
  N : I<=0.2, t>=0                                          =>  J < 1/2
  Z : phi1=phi2, t>=0, a<=2.1                               =>  J < 1/2
  C : t>=0, m<=2.1                                          =>  J-mu(a sin1+(b+t)(1-cos1)-2.1) < lambda*max(2.044,m)
  B : t>=0, 0<=res<=lambda                                  =>  J < lambda*max(2.1,m)
mu=0.01, m=|V|, 0.2549583<lambda<0.2549584 (cert5_constants.py), res=a/2-r0(psi+pi/2-cos psi)-B.
B and C are certified for 0.2<=I<=2.9 (region main) and 2.9<=I<=pi (region corner); N covers I<=0.2."""
import sys, time, multiprocessing as mp
from ballad import *
LLO, LHI = arb("0.2549583"), arb("0.2549584")
MU = arb("0.01"); A = arb(1).sin(); C = 1-arb(1).cos(); D1 = arb("2.1"); M1 = arb("2.044"); half = arb(0.5)
HP = 1.5707963267948968            # a double slightly larger than pi/2
TP = 6.2831853071795872            # a double slightly larger than 2 pi
assert bool(arb(HP) > PI/2) and bool(arb(TP) > 2*PI)
def gam(x):                        # cos x * ln((1+sin x)/cos x)
    c = cos(x); return c*log((1+sin(x))/c)
def lower(a, b, lU):               # the lower part: m^2, T=lD^2-m^2 (t>=0 iff T>=0), t, r0, psi, v
    lD = 2*PI-lU; e = lD+b; m2 = sq(a)+sq(b); T = lD*lD-m2; t = T/(2*e); r0 = a/e; psi = PI/2-2*atan(r0)
    return m2, T, t, r0, psi, t*(PI/2-e*half)+psi*(b+t)+a
def quantities(mode, f1, f2, s1, c1, s2, c2, g1, g2, w1, w2, lU):
    """w_i = B/cos phi_i, g_i = gam(phi_i); J=u+v"""
    B = w2*c2; h = w1*g1+w2*g2; a = s1+s2+h; b = c1-c2+w2-w1
    u = -(s1+s2)-(sq(w1)*s1+sq(w2)*s2+B*h)*half+f1*c1+f2*c2-w1*f1-w2*f2-(c1+c2-w1-w2)*lU*half
    m2, T, t, r0, psi, v = lower(a, b, lU); J = u+v
    if mode == "Z": return dict(T=T, E1=J-half, mm=m2-D1*D1)
    if mode == "B":
        res = a*half-r0*(psi+PI/2-2*r0/(1+sq(r0)))-B
        return dict(T=T, E1=J-LLO*D1, E2=J-LLO*sqrt(m2), r1=res, r2=res-LHI)
    P = J-MU*(a*A+(b+t)*C-D1)
    return dict(T=T, E1=P-LLO*M1, E2=P-LLO*sqrt(m2), mm=m2-D1*D1)
def decide(enc, mode):
    if neg(enc, "T"): return "t<0"
    if neg(enc, "E1") or ("E2" in enc and neg(enc, "E2")): return "inequality"
    if mode == "B" and (neg(enc, "r1") or pos(enc, "r2")): return "first-order condition"
    if mode in "CZ" and pos(enc, "mm"): return "m>2.1"
    return None
def main_fun(mode):                # variables I, phi2, lU (and gam(phi2) as independent variable near pi/2)
    def F(X):
        I, f2, lU = X[:3]; f1 = I-f2; K = (lU-I)/sin(I); c1, c2 = cos(f1), cos(f2)
        return quantities(mode, f1, f2, sin(f1), c1, sin(f2), c2, gam(f1), X[3] if len(X) > 3 else gam(f2), K*c2, K*c1, lU)
    return F
def gam_range(lo, hi):             # gam decreases on [1,pi/2] (gam'=1-sin*G<0 there), gam(pi/2)=0
    return (arb(0) if hi >= 1.5707 else gam(arb(hi))).union(gam(arb(lo)))
def test_main(mode):
    F = main_fun(mode)
    def T(box):
        (I0, I1), (p0, p1), (l0, l1) = box
        if l1 < I0 or p1 < I0/2: return "outside", None
        balls = [ball(*b) for b in box]; cen = [arb((lo+hi)/2) for lo, hi in box]
        if p1 > 1.45:
            if p0 < 1.0: return None, 1
            g = gam_range(p0, p1); balls.append(g); cen.append(arb(g.mid()))
        enc, gr = enclose(F, balls, cen)
        r = decide(enc, mode)
        return (r, None) if r else (None, widest(gr["E1"], box))
    return T
def gy(y0, y1):                    # gam(pi/2-y)=sin y ln((1+cos y)/sin y) increases on [0,0.5]
    f = lambda y: y.sin()*((1+y.cos())/y.sin()).log()
    return (arb(0) if y0 <= 0 else f(arb(y0))).union(f(arb(y1)))
def test_corner(mode):             # phi1=pi/2-y1, phi2=pi/2-y2; variables (y1, q=sin y2/sin y1 in [0,1], lU)
    def T(box):
        (y0, y1), (q0, q1), (l0, l1) = box
        Y1 = ball(y0, y1); q = ball(q0, q1); lU = ball(l0, l1)
        lo_, hi_ = (arb(q0)*arb(y0).sin()).asin(), (arb(q1)*arb(y1).sin()).asin(); Y2 = lo_.union(hi_)
        if bool(lU-(PI-Y1-Y2) < 0): return "outside", None
        c1 = Y1.sin(); s1 = Y1.cos(); s2 = Y2.cos(); c2 = q*c1
        w2 = (lU-(PI-Y1-Y2))/(s2+s1*q); w1 = w2*q        # B=w1 c1=w2 c2 and lU-I=B(tan phi1+tan phi2)
        g2 = gy(max(0.0, float(lo_.lower()))*(1-1e-12), float(hi_.upper())*(1+1e-12)+1e-300)
        Q = quantities(mode, PI/2-Y1, PI/2-Y2, s1, c1, s2, c2, gy(y0, y1), g2, w1, w2, lU)
        r_ = decide(Q, mode); w = [3*(y1-y0), 0.3*(q1-q0), l1-l0]
        return (r_, None) if r_ else (None, w.index(max(w)))
    return T
def test_narrow(box):
    """V=(a,-b), a=lU*rr*cos(tau), b=lU*rr*sin(tau), 0<=tau<=pi/2, rr in [cos(I/2),1], I<=0.2,
    u<=lU^2 I/8-lU(k(tau)-(pi/4)I^2-0.0936 I^3)"""
    I = arb("0.2"); err = PI/4*I*I+arb("0.0936")*I**3
    def F(X):
        tau, lU, rr = X; a = lU*rr*cos(tau); b = lU*rr*sin(tau)
        m2, T, t, r0, psi, v = lower(a, b, lU)
        return dict(T=T, E1=lU*lU*I/8-lU*(tau*sin(tau)+cos(tau)-err)+v-half)
    enc, gr = enclose(F, [ball(*b) for b in box], [arb((lo+hi)/2) for lo, hi in box])
    r = decide(enc, "N")
    return (r, None) if r else (None, widest(gr["E1"], box))
def test_Z(box):                   # phi1=phi2=f, variables (f,lU); f>=1.5: natural extension with the range of gam
    f0, f1 = box[0]
    if box[1][1] < 2*f0: return "outside", None
    balls = [ball(*b) for b in box]; cen = [arb((lo+hi)/2) for lo, hi in box]
    def F(X):
        f, lU = X[:2]; s, c = sin(f), cos(f); w = (lU-2*f)/(2*s); g = X[2] if len(X) > 2 else gam(f)
        return quantities("Z", f, f, s, c, s, c, g, g, w, w, lU)
    if f1 > 1.45:
        if f0 < 1.0: return None, 0
        g = gam_range(f0, f1); balls.append(g); cen.append(arb(g.mid()))
    enc, gr = enclose(F, balls, cen); r = decide(enc, "Z")
    return (r, None) if r else (None, widest(gr["E1"], box))
def run(arg):
    mode, region, box = arg
    T = test_narrow if mode == "N" else test_Z if mode == "Z" else test_main(mode) if region == "main" else test_corner(mode)
    return bnb(box, T)
def grid(lo, hi, n):
    g = [lo+(hi-lo)*i/n for i in range(n+1)]; g[-1] = hi
    return list(zip(g[:-1], g[1:]))
def cover(mode, region):
    if mode == "N":
        assert bool(arb("0.1").cos() > arb(0.995))
        return [[x, y, (0.995, 1.0)] for x in grid(0.0, HP, 24) for y in grid(0.0, TP, 24)]
    if mode == "Z": return [[x, y] for x in grid(0.1, HP, 16) for y in grid(0.0, TP, 24)]
    if region == "main":
        return [[x, y, z] for x in grid(0.2, 2.9, 24) for y in grid(0.1, HP, 12) if y[1] >= x[0]/2 for z in grid(x[0], TP, 16)]
    return [[x, y, z] for x in grid(0.0, 0.2416, 6) for y in grid(0.0, 1.0, 8) for z in grid(2.9, TP, 20)]
if __name__ == "__main__":
    assert bool(PI-arb("2.9") < arb("0.2416"))
    jobs = [("N", ""), ("Z", ""), ("C", "corner"), ("B", "corner"), ("B", "main"), ("C", "main")]
    if len(sys.argv) > 1: jobs = [tuple((sys.argv[1]+",").split(",")[:2])]
    for mode, region in jobs:
        t0 = time.time(); boxes = cover(mode, region); tot = 0; cnt = {}; bad = []
        with mp.Pool() as p:
            for n, c, b in p.imap_unordered(run, [(mode, region, x) for x in boxes], chunksize=1):
                tot += n; bad += b
                for k, v in c.items(): cnt[k] = cnt.get(k, 0)+v
        print("mode %s %-7s initial boxes %5d  processed %8d  accepted: %s  FAILED %d  (%.0f s)" % (mode, region, len(boxes), tot, cnt, len(bad), time.time()-t0), flush=True)
        for b in bad[:4]: print("   failed box", b, flush=True)
