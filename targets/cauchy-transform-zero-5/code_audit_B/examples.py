# Curated by Paata Ivanisvili
# Explicit combs and embeddings (m = 1, S = R/2pi Z).  mpmath, 30 digits.
from mpmath import mp, mpf, mpc, quad, exp, cosh, sinh, sqrt, pi, log, cos, sin, atan, atan2, acosh, linspace
mp.dps = 30; I = mpc(0, 1)
print("A. segment: H = J = 0, tau(v) = -v, Z = 2cosh W, K = [-2,2]")
Z = lambda W: 2*cosh(W); Zu = lambda W: 2*sinh(W)
c = mpf(2); area = quad(lambda u: quad(lambda v: abs(Zu(u+I*v))**2, [0, pi, 2*pi]), [0, c])
print("  (E3): int|Z_u|^2 over 0<u<c =", mp.nstr(area, 12), " area of the ellipse Z(u<c) =", mp.nstr(pi*2*cosh(c)*2*sinh(c), 12))
v0 = mpf(1); r = mpf(10)**-6; b = r*Zu(I*v0)
W = [mpc(1, .5), mpc(-1, .5), mpc(-.3, -.9)]
Zr = lambda w: Z(r*w.real+I*(v0+r*w.imag)) if w.real > 0 else Z(-r*w.real+I*(-v0-r*w.imag))
print("  blow-up (Z^r-x_0)/b_r - W at three points:", [mp.nstr(abs((Zr(w)-Z(I*v0))/b-w), 3) for w in W])
print("B. two segments p^{-1}[-2,2], p = z^2-A, A = 3: H = 0, tau(v) = -v, J = 0 or h = acosh(A/2)/2")
A = mpf(3); h = acosh(A/2)/2
def ZB(u, v):          # branch with Z e^{-W} -> 1
    W = u+I*v; q = sqrt(1+A*exp(-2*W)+exp(-4*W)); return exp(W)*q     # argument stays off the cut for u>0, |v|<pi/2 and by continuity elsewhere
u = h/2; ZBu = lambda u, v: sinh(2*(u+I*v))*2/ZB(u, v)
i1 = quad(lambda v: ZBu(u, v), linspace(-pi/2, pi/2, 9)); print("  (E2) at a level below h: closed class curve, |int_C Z_u dv| =", mp.nstr(abs(i1), 3))
print("  Z(u,1)-Z(u,-1) - i int =", mp.nstr(abs(ZB(u, 1)-ZB(u, -1)-I*quad(lambda v: ZBu(u, v), [-1, 0, 1])), 3))
print("  across the gap (v1=1.2, v2=2pi-1.2 in the class of 0): Z(v2)-Z(v1) - i int over [v1,v2] n C =", mp.nstr(abs(ZB(u, -mpf(6)/5)-ZB(u, mpf(6)/5)-I*(quad(lambda v: ZBu(u, v), [mpf(6)/5, pi/2])+quad(lambda v: ZBu(u, v), [-pi/2, -mpf(6)/5]))), 3))
print("  (E4): |e(v)-e(-v)| =", mp.nstr(abs(ZB(mpf(10)**-25, mpf(1))-ZB(mpf(10)**-25, mpf(-1))), 3))
print("C. (T0) without (T): H = k|v|, J = k max(|v|,|w|), tau(v) = -v; F = Cc nu = (z-b)^{al/pi-1}(z-a)^{-al/pi}, tan(al) = 1/k")
for k in (mpf(0), mpf(1)/2, mpf(2)):
    al = pi/2 if k == 0 else atan(1/k); a, b = mpf(-1), mpf(1)
    absF = lambda x: (b-x)**(al/pi-1)*(x-a)**(-al/pi)
    # end point singularities (b-x)^(al/pi-1), (x-a)^(-al/pi) are removed by x = b - s^p, x = a + s^q
    p = pi/al; q = 1/(1-al/pi)
    right = lambda fn, x1: quad(lambda s: fn(b-s**p)*p*s**(p-1), [0, (b-x1)**(1/p)/2, (b-x1)**(1/p)])     # int_{x1}^b fn
    left = lambda fn, x1: quad(lambda s: fn(a+s**q)*q*s**(q-1), [0, (x1-a)**(1/q)/2, (x1-a)**(1/q)])      # int_a^{x1} fn
    absR = lambda s: p*(2-s**p)**(-al/pi)                                                                  # |F| dx at x = b-s^p
    absL = lambda s: q*(2-s**q)**(al/pi-1)
    x0 = mpf('0.3'); g = lambda x: absF(x)*sin(al)/pi; c0 = sin(al)/pi
    R = lambda x1, w: quad(lambda s: absR(s)*w(b-s**p), [0, (b-x1)**(1/p)/2, (b-x1)**(1/p)])
    Lf = lambda x1, w: quad(lambda s: absL(s)*w(a+s**q), [0, (x1-a)**(1/q)/2, (x1-a)**(1/q)])
    tot = R(mpf(0), lambda x: 1)+Lf(mpf(0), lambda x: 1)
    e = mpf('0.2'); pv = quad(lambda s: (g(x0-s)-g(x0+s))/s, [mpf(10)**-15, e/4, e])+c0*(R(x0+e, lambda x: 1/(x0-x))+Lf(x0-e, lambda x: 1/(x0-x)))
    print("  k =", mp.nstr(k, 3), " mass of nu =", mp.nstr(tot*sin(al)/pi, 10), " slope check |W(a)-W(b)| =", mp.nstr(tot, 8), "= pi sqrt(1+k^2) =", mp.nstr(pi*sqrt(1+k*k), 8), " p.v. C(nu)(0.3) =", mp.nstr(pv, 8), " -|F|cos(al) =", mp.nstr(-absF(x0)*cos(al), 8))
