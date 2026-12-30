# Curated by Paata Ivanisvili
"""Enclosures of the constants of Part I (Theorem I) and Part II (Theorem II) by ball arithmetic (python-flint).
Part I: for given k, eta in (k/2,k) is the only solution of (1.1) with tau=0:
  1-sqrt(1-eta^2)=c[arccosh(k/c)-arccosh(1/eta)], c=eta(k-eta)
(the difference left side minus right side is negative at k/2 and positive near k, Lemma I.1).
C(0)=(1/2)[k sqrt(k^2-c^2)-(k-eta)^2 sqrt(1-eta^2)+c^2(arccosh(k/c)-arccosh(1/eta))]+k(arcsin k-arcsin eta)+sqrt(1-k^2)-sqrt(1-eta^2),
m(k)=2 sqrt(1-k^2)-2k arccos k-2k-2C(0),  L(K_k)=2+2[sqrt(k^2-c^2)-(k-eta)sqrt(1-eta^2)+pi/2-arcsin eta].
k4: the zero of the strictly decreasing function m; k3: the zero of m(k)+k L(K_k)/2 in (k4,0.78] (Theorem I(d))."""
from flint import arb, ctx
ctx.prec = 220
PI = arb.pi()
def bisect(F, lo, hi, n):
    """F(lo)<0<F(hi) certified; returns a ball that contains a zero"""
    lo, hi = arb(lo), arb(hi); assert bool(F(lo) < 0) and bool(F(hi) > 0)
    for _ in range(n):
        m = arb(((lo+hi)/2).mid()); v = F(m)
        if bool(v < 0): lo = m
        elif bool(v > 0): hi = m
        else: break
    return lo.union(hi)
def eta(k):
    def F(e): c = e*(k-e); return 1-(1-e*e).sqrt()-c*((k/c).acosh()-(1/e).acosh())
    return bisect(F, (k*arb("0.5000001")).mid(), (k*arb("0.9999")).mid(), 150)
def body(k):
    k = arb(k); e = eta(k); c = e*(k-e); r = (1-e*e).sqrt(); q = (k*k-c*c).sqrt()
    C0 = (k*q-(k-e)**2*r+c*c*((k/c).acosh()-(1/e).acosh()))/2+k*(k.asin()-e.asin())+(1-k*k).sqrt()-r
    return 2*(1-k*k).sqrt()-2*k*k.acos()-2*k-2*C0, 2+2*(q-(k-e)*r+PI/2-e.asin()), e
if __name__ == "__main__":
    k4 = bisect(lambda k: -body(k)[0], "0.3889", "0.39", 80)
    print("k4 =", k4.str(20), "   [cases (2),(4)]; k4/2 =", (k4/2).str(20))
    k3 = bisect(lambda k: -(body(k)[0]+k*body(k)[1]/2), "0.70", "0.78", 80)
    lo, hi = arb(k3.lower().mid()), arb(k3.upper().mid())
    L = body(lo)[1].union(body(hi)[1]); m = body(lo)[0].union(body(hi)[0])
    # C3 = min over k of pi k^2/(4|m(k)|) (Theorem I(d)): every k gives an upper bound; at k3 equality
    C3 = PI*k3*k3/(4*abs(m))
    print("k3 =", k3.str(20), "  L(K_k3) =", L.str(16), "  C3 =", C3.str(16), "[case (3)]   check pi k3/(2L) =", (PI*k3/(2*L)).str(16))
    f = bisect(lambda x: x+2*x.sin()+x.cos()*((1+x.sin())/x.cos()).log()-PI, "0.9", "0.92", 150)
    J = (2-f.cos())*(PI-f)-3*f.sin()
    print("phi6 =", f.str(25), "  C6 =", (J/(4*PI)).str(22), "[case (6)]")
