# Curated by Paata Ivanisvili
# Paper audit 1: Theorem 1.2 for radial functions in R^n, m = 1: second derivative of log E K_1^r at s = 0+ for K_0 = P_{rho_0 s} g_0, g_0 = exp(n W(|x|^2/n)) of Proposition 6.1.
# At s = 0: F = E g^q, q = r^2; (log F)'' from the derivatives of K_0, K_1 at s = 0 (radial functions of tau = |x|^2/n).
import numpy as np
from numpy.polynomial import polynomial as Po
def second(n,r,lam,w1,B):
    # K_1 = P_{lam s}((P_s g)^r); at s = 0: with L acting on functions of t = |x|^2: L phi = 4t phi''+(2n-2t) phi'
    t=np.linspace(1e-6,12*n,1600001); tau=t/n; h=t[1]-t[0]
    lg=-n*B/2*(tau-4-w1/B)**2; W1=-B*(tau-4-w1/B); W2=-B   # log g = n W(tau)
    def L_over(c0,c1,c2): return 4*t*(c2+c1**2)+(2*n-2*t)*c1      # L(e^phi)/e^phi with phi' = c1, phi'' = c2 (derivatives in t)
    p1=W1; p2=W2/n                                           # (n W(t/n))' = W', '' = W''/n
    nu=L_over(0,p1,p2)                                       # L g/g
    nup=np.gradient(nu,h); nupp=np.gradient(nup,h)
    L2=4*t*(nupp+2*nup*p1)+(2*n-2*t)*nup+nu*nu                  # L^2 g / g = L nu + 2<grad nu,grad log g> + nu^2, in t: 4t(nu''+2nu' p1)+(2n-2t)nu'+nu^2
    # u = g^r: u' (s-derivative) = r u nu; u'' = r(r-1) u nu^2 + r u L2/g
    # K_1' = lam L u + r u nu ; K_1'' = lam^2 L^2 u + 2 lam L(r u nu) + u''
    q1,q2=r*p1,r*p2; mu=L_over(0,q1,q2); mup=np.gradient(mu,h); mupp=np.gradient(mup,h)
    L2u=4*t*(mupp+2*mup*q1)+(2*n-2*t)*mup+mu*mu
    Lun=4*t*(nupp+2*nup*q1)+(2*n-2*t)*nup+nu*mu
    k1=lam*mu+r*nu; k2=lam**2*L2u+2*lam*r*Lun+r*(r-1)*nu*nu+r*L2
    lw=r*r*lg+(n/2-1)*np.log(t)-t/2; w=np.exp(lw-lw.max()); w/=w.sum(); E=lambda f:(w*f)[5:-5].sum()
    return (r*(r-1)*E(k1*k1)+r*E(k2)-(r*E(k1))**2)/n
r=3**.5; q=3.; a=q-1; w1=3/(8*q); B=1.
for n in (100000,1000000): print('n=%d, r=sqrt3: (log F)\'\'/n at 0 for lambda ='%n,' '.join('%.3g: %.4f;'%(l,second(n,r,l,w1,B)) for l in (0.,.1,1.,1.5,2.,2.5,3.,4.,6.)))
