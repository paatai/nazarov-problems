# Curated by Paata Ivanisvili
# Independent numerical checks for the hostile audit (evidence only; no proof depends on them).
import math
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_gegenbauer, gammaln

def lam(l, n): return l*(l+n-2)
def nu(l, n):
    if l % 2: return Fr(0)
    v = Fr((-1)**(l//2))
    for j in range(1, l//2+1): v *= Fr(2*j-1, n-3+2*j)
    return v

print("1. nu_l against the Legendre polynomials P_l(0) in dimension n; monotonicity of |nu_l|")
def P(l, n, t):
    a = (n-2)/2
    return eval_gegenbauer(l, a, t)/eval_gegenbauer(l, a, 1.0)
print("   max |nu_l - P_l(0)|, n=3..40, l<=20:", max(abs(float(nu(l, n))-P(l, n, 0.0)) for n in range(3, 41) for l in range(0, 21)))

print("2. (5.2): multipliers of Theta by direct quadrature against (lambda_l nu_l)^2")
def dens_const(n): return math.exp(gammaln(n/2)-gammaln((n-1)/2))/math.sqrt(math.pi)
for n in (9, 12, 25, 60):
    Zn = dens_const(n)
    # c_n = 1/E(1-t^2)^{-1/2}
    cn = 1/(2*Zn*quad(lambda x: math.sin(x)**(n-3), 0, math.pi/2)[0])
    def Theta(z): return cn*((n-3)**2*z**-.5-(n-4)*(4*n-18)*z**-1.5+3*(n-4)*(n-6)*z**-2.5)
    out = []
    for l in range(0, 13, 2):
        f = lambda x: Theta(math.sin(x)**2)*P(l, n, math.cos(x))*math.sin(x)**(n-2)
        val = 2*Zn*quad(f, 0, math.pi/2, limit=400, epsabs=1e-13)[0]
        ex = float((lam(l, n)*nu(l, n))**2)
        out.append(abs(val-ex)/max(1e-3, ex))
    print("   n=%d c_n=%.4f in (0,1): %s, largest relative error l=0..12: %.1e" % (n, cn, 0 < cn < 1, max(out)))

print("3. (5.2) once more: power series coefficients theta_j, exact, and the bound |theta_j| <= C (j+1)^2 n^2")
mx = 0
for n in (8, 9, 20, 100, 1000):
    for j in range(0, 200):
        e = Fr(math.comb(2*j, j), 4**j)
        th = e*((n-3)**2-(n-4)*(4*n-18)*(2*j+1)+(n-4)*(n-6)*(2*j+1)*(2*j+3))
        mx = max(mx, abs(float(th))/((j+1)**2*n*n))
print("   sup |theta_j|/(c_n (j+1)^2 n^2) =", round(mx, 3))

print("4. Section 7.3: beta = max lambda_l|nu_l| over l=6,10,14,...; smallest n with beta=lambda_6|nu_6| and n0 for the ratio claim")
def ratio(l, n): return Fr(lam(l+4, n), lam(l, n))*abs(nu(l+4, n))/abs(nu(l, n))
bad = [(n) for n in range(5, 120) if any(ratio(l, n) >= 1 for l in range(6, 402, 2))]
print("   n for which some ratio (even 6<=l<=400) is >= 1:", bad)
good = [n for n in range(5, 60) if max(lam(l, n)*abs(nu(l, n)) for l in range(6, 602, 4)) == lam(6, n)*abs(nu(6, n))]
print("   n in [5,60) with beta = lambda_6|nu_6|:", good[:5], "...")
print("   n^2*beta for n = 10,20,50,1000:", [round(float(n*n*max(lam(l, n)*abs(nu(l, n)) for l in range(6, 402, 4))), 2) for n in (10, 20, 50, 1000)])
print("   sup_l lambda_l|nu_l| finite? growth for n=3,4,5,6 between l=100 and l=400:", [round(float(lam(400, n)*abs(nu(400, n))/(lam(100, n)*abs(nu(100, n)))), 2) for n in (3, 4, 5, 6)])

print("5. Laplacian of z^{-s} on zonal functions, finite differences")
err = 0
for n in (5, 9, 20):
    for s in (.5, 1.5, 2.2):
        for t in (.1, .5, .8):
            f = lambda t: (1-t*t)**(-s); h = 1e-4
            f1 = (f(t+h)-f(t-h))/(2*h); f2 = (f(t+h)-2*f(t)+f(t-h))/h**2
            L = (1-t*t)*f2-(n-1)*t*f1; z = 1-t*t
            R = 2*s*(n-2-2*s)*z**-s-2*s*(n-3-2*s)*z**(-s-1)
            err = max(err, abs(L-R)/(1+abs(R)))
print("   largest relative error: %.1e" % err)

print("6. 7.2: sup of R1_Q/sigma(Q) against 4/sin s")
w = 0
for n in (4, 10, 50, 400):
    for s in (1.0, .5, .1, .01):
        I = lambda m, a: quad(lambda x: (math.sin(x)/math.sin(a) if a < math.pi/2 else math.sin(x))**m, 0, a, limit=500)[0]*(math.sin(a)**m if a < math.pi/2 else 1)
        num = quad(lambda x: (math.sin(x)/math.sin(s))**(n-3), 0, s, limit=500)[0]
        den = quad(lambda x: (math.sin(x)/math.sin(s))**(n-2), 0, s, limit=500)[0]*math.sin(s)
        In = quad(lambda x: math.sin(x)**(n-2), 0, math.pi)[0]; In1 = quad(lambda x: math.sin(x)**(n-3), 0, math.pi)[0]
        w = max(w, num/In1*In/den*math.sin(s)/4)
print("   largest quotient (must be <= 1):", round(w, 4))
