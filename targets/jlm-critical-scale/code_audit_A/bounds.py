# Explicit bounds for J that follow from the text (evidence for the arithmetic of Section 9 and of Proposition 11 of the addition):
#  lower: Lemma 8 with W = {|y| <= w}, exponent tau < 2, plus the first event of Proposition 9 with an optimised level h;
#  upper: J_G (Gaussian tilts), and the special tilt of Proposition 10 with mean m_0(a).
import numpy as np
from scipy.optimize import minimize, brentq, minimize_scalar
from scipy.integrate import quad
phi = lambda y: np.exp(-y*y/2)/np.sqrt(2*np.pi)
yy = np.linspace(-14, 14, 28001); dy = yy[1]-yy[0]; ph = phi(yy)
def K(h):                                                                  # rate of {A_rho >= h}: Chernoff bound for sum lambda_k |zeta_k|^2 >= e^{2h}
    f = lambda b: -(b*np.exp(2*h)+np.log(1-b*ph).sum()*dy)
    return -minimize_scalar(f, bounds=(0, np.sqrt(2*np.pi)*(1-1e-9)), method="bounded").fun
def Psi(s):                                                                # rate of {A_r <= -s} from Lemma 8, tau = 2 - e^{-u}
    f = lambda p: -(2*np.exp(p[0])*(2-np.exp(-p[1]))*s-2*np.exp(p[0])*np.log(1+2*np.exp(p[1]))-np.exp(3*p[0])/3-2*np.exp(p[0])*np.log(np.sqrt(2*np.pi)/(2*np.exp(p[0]))))
    return max(0, max(-minimize(f, x0, method="Nelder-Mead").fun for x0 in ((0, 0), (1, 1), (1, 3), (-2, 0))))
def lower(d):
    if d*d/4 < .2: return 0.0
    g = lambda h: min(K(h), Psi(d*d/4-h)); hs = np.linspace(1e-3, d*d/4-1e-3, 60); v = [g(h) for h in hs]; return max(v)
def JG(d):
    a = lambda k: (k-d)*np.exp(-k*k/2); k = np.linspace(-14, 14+d, 40001); dk = k[1]-k[0]; A = a(k); ls = 1/A.max()
    B = lambda l: (A/(1-l*A)).sum()*dk; l = brentq(B, 0, ls*(1-1e-7)); s = 1/(1-l*A); return (s-1-np.log(s)).sum()*dk
def prop10(a):
    Ac = 4*np.log(a); b = np.sqrt(a*a+2*Ac); w = lambda y: np.exp(-y*y/2+a*a/2) if (y >= a or y <= -b) else np.exp(-Ac)
    n = quad(w, a, a+12)[0]+np.exp(-Ac)*(a+b)+quad(w, -b-12, -b)[0]; m = quad(lambda y: y*w(y), a, a+12)[0]+np.exp(-Ac)*(a*a-b*b)/2+quad(lambda y: y*w(y), -b-12, -b)[0]
    return m/n, quad(lambda y: .5*(a*a-y*y)+Ac, -b, a)[0], 2/3*b**3
c1 = 2.6123753486854883/(4*np.sqrt(np.pi))
if __name__ == "__main__":
    print("  a    m_0(a)   a*(a-m_0)   entropy bound   (2/3)(a^2+2A)^1.5"); 
    for a in (2, 3, 4, 6, 10, 20): m, H, H2 = prop10(a); print("%5.1f %8.4f %9.4f %14.4f %14.4f" % (a, m, a*(a-m), H, H2))
    print("delta   lower bound   J_G (upper)   (2/3)delta^3   delta^2/(2c_1)   (J_G-(2/3)delta^3)/(delta log delta)")
    for d in (.2, .5, 1, 1.5, 2, 3, 4, 6, 8, 12): j = JG(d); print("%5.1f %11.4f %13.4f %13.4f %13.4f %13s" % (d, lower(d), j, 2/3*d**3, d*d/2/c1, "%.3f" % ((j-2/3*d**3)/(d*np.log(d))) if d > 1 else "-"))
