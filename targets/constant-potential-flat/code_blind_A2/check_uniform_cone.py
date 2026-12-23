"""Theorem B, Step 2, on the Kowalski-Preiss cone {x4^2=x1^2+x2^2+x3^2} in R^4 (n=3), which is uniformly distributed:
H(x).grad g_s(x) = 4 s^2 int |pi_N(x-y)|^2 exp(-s|x-y|^2) dmu(y) at x=(1,0,0,1).
mu=H^3 on the cone; surface element sqrt2 r^2 dr dS^2 on each nappe x4=+-r."""
import numpy as np
from scipy.special import roots_legendre as leggauss
def quad_nodes(a, b, m):
    x, w = leggauss(m); return 0.5*(b-a)*x+0.5*(b+a), 0.5*(b-a)*w
def integrate(F, s):
    R = 1+9/np.sqrt(s)
    r, wr = quad_nodes(0, R, 200); c, wc = quad_nodes(-1, 1, 200)
    r, c = np.meshgrid(r, c, indexing='ij'); W = np.outer(wr, wc)*np.sqrt(2)*r**2*2*np.pi
    tot = 0
    for sg in (1, -1):                      # after averaging over the azimuth, y=(r c, perp part of length r sqrt(1-c^2), sg r)
        d2 = (1-r*c)**2+r**2*(1-c**2)+(1-sg*r)**2
        tot = tot+np.sum(W*F(r, c, sg, d2)*np.exp(-s*d2))
    return tot
nrm = np.array([1, -1])/np.sqrt(2)          # unit normal at x in the (x1,x4) plane: grad(x1^2+..-x4^2) ~ (1,0,0,-1)
# mean curvature vector of the cone over S^2(1/sqrt2) x {1/sqrt2} in S^3 at |x|^2=2: H = -(2/(|x| )) * (principal curvature) * nrm
# graph x4=|x'|: H = trace of second fundamental form; level set f=|x'|-x4: H=-div(grad f/|grad f|) nrm = -(2/r)/sqrt2 * nrm, r=1
Hn = -(2/1.0)/np.sqrt(2)
for s in (0.3, 1.0, 3.0, 10.0, 30.0):
    g1 = integrate(lambda r, c, sg, d2: -2*s*(1-r*c), s); g4 = integrate(lambda r, c, sg, d2: -2*s*(1-sg*r), s)
    lhs = Hn*(nrm[0]*g1+nrm[1]*g4)
    rhs = 4*s*s*integrate(lambda r, c, sg, d2: (nrm[0]*(1-r*c)+nrm[1]*(1-sg*r))**2, s)
    I = integrate(lambda r, c, sg, d2: 1.0, s)
    print("s=%5.1f  H.grad g_s=%.10f   4s^2 int|pi_N|^2=%.10f   g_s(x)/(pi/s)^{3/2}=%.10f" % (s, lhs, rhs, I/(np.pi/s)**1.5))
