# Curated by Paata Ivanisvili
"""Certified inequalities for the pairs 0<a<1, M(a,b)>1 (that is ab>1), b<=a+2/a  (Lemma 7.7).  c=c_* .
Region 1: 0<a<=0.4,  beta=ab in [1,2+a^2]:
   f = 1/(1+a^2)-4 c phi(1)(beta-1)/(4a^2+(beta-a^2)^2)-2.5 c exp(-3.125 beta^2)/beta > 0.
Region 2: 0.4<=a<=0.75, 1/a<=b<=a+2/a :  2(c Phi(m)-e_up(m))-1/(1+a^2)-c Phi(b) > 0,
   e_up(m)=max of the chord between (Phi(1),c Phi(1)-1/2) and (Phi(a_1),e_1), and e_1 ; e_1=c Phi(a_1)-H_1(a_1)=e_0/2-c psi(1,b_0).
Region 3: 0.75<=a<=1, 1/a<=b<=3.42 :  c phi(m) exp(-0.04843) U/d^{3/2} > 2a/(1+a^2)^2."""
from scaled import *
from leftfun import load_chain
from flint import ctx
ctx.prec = 80
def U(a, b): return arb(a).union(arb(b))
T, z = load_chain()
c = arb("1.2861124774389", "1e-12")
def M(a, b):
    h = (b-a)/2; return (a+b)/2/(1+h*h).sqrt()
b0 = 1+2*T[0]*z[0]; a1 = S3-T[1]
e0 = c*Phi(arb(1))-arb("0.5"); e1 = e0/2-c*((Phi(arb(1))+Phi(b0))/2-Phi(a1))
t1 = Phi(arb(1)); ta = Phi(a1)
print("e_0", e0.str(8), "e_1", e1.str(8))
def split(X):
    m = arb(X.mid()); return U(lo(X), m), U(m, hi(X))
def cover(test, A, B, dep):
    """adaptive bisection of closed boxes; returns min lower bound and number of boxes"""
    st = [(A, B, dep)]; mn = None; n = 0
    while st:
        X, Y, d = st.pop(); v = test(X, Y)
        if v is None: continue
        if v > 0:
            n += 1; mn = lo(v) if mn is None or lo(v) < mn else mn; continue
        if d == 0: raise AssertionError((X, Y, v))
        for x in split(X):
            for y in split(Y): st.append((x, y, d-1))
    return mn, n
def r1(a, be):
    if lo(be) > 2+hi(a)**2: return None
    return 1/(1+a*a)-4*c*phi(arb(1))*(be-1)/(4*a*a+(be-a*a)**2)-arb("2.5")*c*(-arb("3.125")*be*be).exp()/be
def r2(a, th):
    b = 1/a+th*(a+1/a)                               # th in [0,1] : b from 1/a to a+2/a
    h = (b-a)/2; d = 1+h*h
    # M(a,b) by the mean value form in (a,th)
    am, tm = arb(a.mid()), arb(th.mid()); bm = 1/am+tm*(am+1/am)
    Ma = (1+b*h)/(2*d*d.sqrt()); Mb = (1-a*h)/(2*d*d.sqrt()); ba = -1/a**2+th*(1-1/a**2); bt = a+1/a
    m = M(am, bm)+(Ma+Mb*ba)*(a-am)+Mb*bt*(th-tm)
    P = Phi(m)
    if m < a1: e = e1+(e0-e1)*(P-ta)/(t1-ta)
    elif m > a1: e = e1
    else: e = e1.union(e1+(e0-e1)*(hi(P)-ta)/(t1-ta))
    return 2*(c*P-e)-1/(1+a*a)-c*Phi(b)
def r3(a, th):
    b = 1/a+th*(arb("3.42")-1/a); h = (b-a)/2; d = 1+h*h; m = (a+b)/2/d.sqrt()
    return c*phi(m)*(-arb("0.04843")).exp()*(1+b*h)/(d*d.sqrt())-2*a/(1+a*a)**2
if __name__ == "__main__":
    assert arb("0.1686")*(S3-1)**4 < arb("0.04843") and arb("0.75")+2/arb("0.75") < arb("3.42")
    v = cover(r1, U(0, "0.4"), U(1, "2.16"), 12); print("region 1: min", v[0].str(5), "boxes", v[1])
    v = cover(r2, U("0.4", "0.75"), U(0, 1), 12); print("region 2: min", v[0].str(5), "boxes", v[1])
    v = cover(r3, U("0.75", "1"), U(0, 1), 12); print("region 3: min", v[0].str(5), "boxes", v[1])
    print("CERTIFIED")
