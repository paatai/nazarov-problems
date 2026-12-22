"""Lemma 3: int_{xi<0} |h^(xi)|^2 dxi = int |Uh(l)|^2/(1+e^{2 pi l}) dl for h(x)=x^mu e^{-2 pi c x} on (0,infty), mu=m+i l0.
h^(xi)=Gamma(mu+1)(2 pi (c+i xi))^{-mu-1};  |Uh(l)|^2=|Gamma(m+1/2+i(l0-l))|^2 (2 pi c)^{-2m-1}/(2 pi)."""
from mpmath import mp, mpf, mpc, gamma, quad, exp, atan, pi, inf
mp.dps = 30
for m, l0, c in [(0, 0, 1), (0, 1.5, 1), (2, 3, 0.7), (5, -1, 2), (3, 6, 1), (10, 8, 3)]:
    m, l0, c = mpf(m), mpf(l0), mpf(c)
    lhs = abs(gamma(mpc(m+1, l0)))**2*(2*pi)**(-2*(m+1))*quad(lambda x: (c*c+x*x)**(-(m+1))*exp(2*l0*atan(x/c)), [-inf, -10*c, -c, 0])
    rhs = quad(lambda l: abs(gamma(mpc(m+0.5, l0-l)))**2/(1+exp(2*pi*l)), [-60, -30, -10, -5, 0, 5, 10, 30, 60])*(2*pi*c)**(-2*m-1)/(2*pi)
    print("m=%s l0=%s c=%s   lhs=%s   rhs=%s" % (m, l0, c, mp.nstr(lhs, 15), mp.nstr(rhs, 15)))
