# Curated by Paata Ivanisvili
# Check: Fourier/Funk-Hecke transform of the kernel of Q_p against the Gamma formula.
import numpy as np
from scipy.special import loggamma, eval_gegenbauer, gammaln
from scipy.integrate import quad
from math import gamma, pi

def m_formula(l, xi, d, s, g):
    beta = s-1-g
    C1 = pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2)
    lg = (loggamma((l+beta+1j*xi)/2)+loggamma((l+g-1j*xi)/2)
          -loggamma((l+d-beta-1j*xi)/2)-loggamma((l+d-g+1j*xi)/2))
    return C1/(pi*(s-1))*((g-1j*xi)*np.exp(lg)).real

def P(l, c, d):
    lam = (d-2)/2
    return eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0)

def khat(l, xi, d, s, g):
    kap = s-1-2*g
    area = 2*pi**((d-1)/2)/gamma((d-1)/2)   # |S^{d-2}|
    # graded grid: c = cos(phi), phi and u graded near 0
    n = 1400
    x, w = np.polynomial.legendre.leggauss(n)
    v = 0.5*(x+1); wv = 0.5*w
    phi = pi*v**3; wphi = pi*3*v**2*wv
    U = 60.0
    u = U*v**5; wu = U*5*v**4*wv
    uu, pp = np.meshgrid(u, phi, indexing='ij')
    c = np.cos(pp)
    D2 = 4*np.sinh(uu/2)**2+4*np.sin(pp/2)**2
    br = -2*np.sinh((kap-1)*uu/2)*np.sinh(uu/2)+2*np.sin(pp/2)**2*np.cosh(kap*uu/2)
    # cosh((k/2-1)u)-cosh(k u/2) = -2 sinh((k-1)u/2) sinh(u/2)
    k = 2*D2**(-(s+1)/2)*br
    ang = area*np.sin(pp)**(d-2)*P(l, c, d)
    val = np.einsum('i,j,ij->', wu*np.cos(xi*u), wphi, k*ang)
    return 2*val   # u in R, even

if __name__ == '__main__':
    for (d, s, g) in [(5, 3.8, 0.1), (6, 4.5, 0.2), (7, 4.9, 0.05)]:
        for l in (0, 1, 2, 5):
            for xi in (0.0, 0.3, 2.0, 5.0):
                a = khat(l, xi, d, s, g)/(2*pi)
                b = m_formula(l, xi, d, s, g)
                print(d, s, g, 'l', l, 'xi', xi, '%.6e %.6e ratio %.5f' % (a, b, a/b))
