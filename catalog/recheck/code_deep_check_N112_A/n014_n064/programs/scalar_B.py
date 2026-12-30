# Curated by Paata Ivanisvili
"""The scalar inequality behind V <= 3.2 Delta (constant B of the transport inequality, small entropy).  With t=x-1, l=t-log x, w(x)=(x-1)_+ one has H=l, F=t^3/3 for x>1 and H=F=0 for x<=1.  Claim, for all x>0:
    3.2 l + b [ 2H^2 - 2(H-kt)^2/(1+ct) - F/x ] >= t^2,      b=2.8, k=.277, c=.95.
Divide by t^2; p=l/t^2=int_0^1 s/(1+st)ds decreases in t, u=l/t increases on t>0.
  t<0:  3.2 p - 2bk^2/(1+ct) - 1 >= 0.      t>0:  3.2 p + b[(2ct u^2+4ku-2k^2)/(1+ct) - t/(3(1+t))] - 1 >= 0.
Ball arithmetic (python-flint).   usage: python3 scalar_B.py"""
from flint import arb, fmpq, ctx
ctx.prec = 100
al, b, k, c = fmpq(16, 5), fmpq(14, 5), fmpq(277, 1000), fmpq(19, 20)
def p(t):
    """l/t^2 at an exact rational t>-1, t!=0; for |t|<=1/10 by the alternating or geometric series sum (-t)^j/(j+2)"""
    if abs(t) <= fmpq(1, 10): return sum((arb((-t)**j/(j+2)) for j in range(40)), arb(0))+arb(0, 1e-38)
    return (arb(t)-arb(1+t).log())/arb(t*t)
def cover(f, x, y):
    """f(x,y)>0 (a lower bound on [x,y]) on a subdivision of [x,y]"""
    st = [(x, y)]; n = 0; lo = None
    while st:
        x, y = st.pop(); v = f(x, y)
        if v > 0: n += 1; lo = v if lo is None or v < lo else lo; continue
        assert y-x > fmpq(1, 10**7), (x, y, v); m = (x+y)/2; st += [(x, m), (m, y)]
    return n, float(lo.lower())
P = lambda t: arb(fmpq(1, 2)) if t == 0 else p(t)
neg = lambda x, y: arb(al)*P(y)-arb(2*b*k*k/(1+c*x))-1                                               # x<=t<=y<=0: p>=p(y), 1/(1+ct)<=1/(1+cx)
def pos(x, y):                                                                                       # 0<=x<=t<=y: p>=p(y), u=tp(t)>=u(x)=:v; the fraction is (2u^2)-(2(u-k)^2/(1+ct)); it increases in u
    v = arb(x)*P(x); return arb(al)*P(y)+arb(b)*(min((2*arb(c*z)*v*v+4*arb(k)*v-2*arb(k*k))/arb(1+c*z) for z in (x, y))-arb(y/(3*(1+y))))-1      # for fixed u monotone in t: smallest value at an end point
if __name__ == '__main__':
    e = fmpq(1, 1000); r = cover(neg, -1+e, fmpq(0)); print('-1+1/1000 <= t <= 0: %d intervals, smallest bound %.4f' % r)
    v = arb(al)*p(-1+e)-arb(2*b*k*k/(1-c))-1; assert v > 0; print('t <= -1+1/1000: %.3f > 0' % float(v.lower()))
    T = fmpq(1000); r = cover(pos, fmpq(0), T); print('0 <= t <= 1000: %d intervals, smallest bound %.4f' % r)
    u = arb(T)*p(T); v = arb(b)*(2*arb(c*T/(1+c*T))*u*u-arb(fmpq(1, 3)))-1; assert v > 0; print('t >= 1000: %.3f > 0' % float(v.lower())); print('V <= 3.2 Delta: PROVED;  1-1/(1+3.2/6) = %.5f <= .35' % (1-1/(1+3.2/6)))
