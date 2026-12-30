# Curated by Paata Ivanisvili
"""Certificate (C7), Theorem 8.1: pairs a < 1 < M(a,b).   d = 1+h^2, h=(b-a)/2, m^2-1 = (ab-1)/d.
p_min = c_* exp(-0.1686 (sqrt3-1)^4),  p_c = (1/2-B(a_1))/(Phi(1)-Phi(a_1)),  B(a_1) = c_*(Phi(a_1)-phi(sqrt3)T_1^5 G_1).
(8.2)  p_min phi(m)(1+bh)/d^{3/2} > 2a/(1+a^2)^2            for 1<=b<=3.5, 1/b<=a<=1;
(8.3)  a^2/(1+a^2) > 2p_c(Phi(1)-Phi(m)) + c_* Phi(b)       for 3.5<=b<=20, 1/b<=a<=1.
Boxes in (b,s), a = 1/b + s(1-1/b), 0<=s<=1; then ab-1 = s(b-1)."""
import scaled, chain
from scaled import *
def cover(boxes, test):
    n = 0; st = list(boxes)
    while st:
        x, y = st.pop(); n += 1; assert n < 10**6
        if test(x, y): continue
        if x.rad() > y.rad()*up(x): c = arb(x.mid()); st += [(hull(lo(x), c), y), (hull(c, up(x)), y)]
        else: c = arb(y.mid()); st += [(x, hull(lo(y), c)), (x, hull(c, up(y)))]
    return n
def main():
    q = chain.run(verbose=False); scaled.ctx.prec = 100; c = +q["c"]; T1 = +q["T"][1]; a1 = S3-T1; T0 = S3-1
    B1 = c*(PhiG(a1)-PH3*T1*T1*T1*T1*T1*q["G"][1]); pc = (arb("0.5")-B1)/(PhiG(ONE)-PhiG(a1)); pm = c*(-arb("0.1686")*T0*T0*T0*T0).exp(); f1 = (-arb("0.5")).exp()
    M35 = arb("2.25")/(1+arb("1.5625")).sqrt()                                       # M(1,3.5)
    print("B(a_1)=%s p_c=%s p_min=%s" % (B1.str(12, radius=False), pc.str(8, radius=False), pm.str(8, radius=False)))
    ok = M35 < a1 and pc*f1 < arb("0.76") and pm*f1 > arb("0.74")
    print("M(1,3.5)=%s < a_1=%s;  p_c phi(1) < 0.76;  p_min phi(1) = %s > 0.74: %s" % (M35.str(6, radius=False), a1.str(6, radius=False), (pm*f1).str(6, radius=False), ok))
    def geo(b, s):
        ib = hull(1/up(b), 1/lo(b)); a = ib+s*(1-ib); a = hull(max(lo(a), arb(0)), min(up(a), ONE)); h = (b-a)/2; d = 1+sq(h); return a, h, d, s*(b-1)/d
    def g1(b, s):
        a, h, d, e = geo(b, s); u = 1+sq(a); return pm*(-(1+e)/2).exp()*(1+b*h)/(d*d.sqrt()) > 2*a/(u*u)
    def g2(b, s):
        a, h, d, e = geo(b, s); m = (1+e).sqrt(); D = amin(up(f1*e/(1+m)), up(PhiG(ONE)-PhiG(m)), up(PhiG(ONE)-PhiG(up(m)))); return sq(a)/(1+sq(a)) > 2*pc*max(D, arb(0))+c*PhiG(lo(b))
    n1 = cover([(b, s) for b in cells(1, "3.5", 25) for s in cells(0, 1, 10)], g1); print("(8.2) %d boxes" % n1, flush=True)
    n2 = cover([(b, s) for b in cells("3.5", 20, 60) for s in cells(0, 1, 20)], g2); print("(8.3) %d boxes" % n2)
    print("(C7) CERTIFIED" if ok else "(C7) FAILED")
if __name__ == "__main__": main()
