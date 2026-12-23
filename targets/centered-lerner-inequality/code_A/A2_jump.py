# Curated by Paata Ivanisvili
# N023, second question (constructor_A2.md, Lemma 8.2 and Section 9).  Numerical check only; not used in any proof.
# Gain of one jump: A_r |.|^{2-n}(x) for K = sqrt(d+2) B^d x [-sqrt3, sqrt3], |x| = 1, r = |y|/sqrt(d+2), n = d+1, z = sqrt(n-2)|t|.
# Printed: (total mass of the tilted density, which must be 1; value of the average).  'trunc': the part |y'| < R_* = 0.1/sqrt(d) removed.
import numpy as np
from scipy import stats, special
def sd(a, d):   # P(xi_1 > a), xi uniform on S^{d-1}
    # xi_1^2 ~ Beta(1/2,(d-1)/2)
    return 0.5*stats.beta.sf(a**2, 0.5, (d-1)/2)
def inner(lo, hi, D):   # int_lo^hi (1+s^2)^{-D/2} ds ; s = T/sqrt(D-1), T student with D-1 dof
    nu = D-1
    C = np.sqrt(np.pi)*np.exp(special.gammaln(nu/2)-special.gammaln(D/2))
    return C*(stats.t.cdf(hi*np.sqrt(nu), nu)-stats.t.cdf(lo*np.sqrt(nu), nu))
def ratio(d, z, Rstar=0.0, c=1.0):
    D = d-1; t = z/np.sqrt(D); y = np.sqrt(1-t*t)
    r = y/np.sqrt(d+2); a = np.sqrt(3)*r
    rho = np.linspace(1e-9, 2*y, 6001)
    if d > 200: rho = np.linspace(1e-9, min(2*y, 60/np.sqrt(d)), 6001)
    dens = d/y**2*rho*sd(rho/(2*y), d)
    val = dens*inner((t-a)/rho, (t+a)/rho, D)/(2*a)
    val[rho < Rstar] = 0
    h = rho[1]-rho[0]
    mass = np.sum(dens)*h
    return mass, y**(2-d)*np.sum(val)*h
for d in (10, 20, 50, 200, 1000, 19999):
    print(d, [tuple(round(float(q),4) for q in ratio(d, z)) for z in (0.0, 0.8, 1.1, 1.3, 1.5, 1.6)], 'trunc', round(float(ratio(d,1.1,0.1/np.sqrt(d))[1]),4), round(float(ratio(d,1.5,0.1/np.sqrt(d))[1]),4))
print('limit', [round(float(np.sqrt(np.pi/6)*np.exp(z*z/2)),4) for z in (0,.8,1.1,1.3,1.5,1.6)])
