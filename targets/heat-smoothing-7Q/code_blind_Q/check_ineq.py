# Curated by Paata Ivanisvili
# Sanity check (dimension 1, m = 1) of V' <= -2 r^{m+1} E and V'' >= -(2b/R_0)|V'| for oscillating f.
import numpy as np
from numpy.polynomial import hermite_e as He
from math import factorial
rng = np.random.default_rng(1)
z, wz = np.polynomial.hermite_e.hermegauss(120); wz = wz/np.sqrt(2*np.pi)
def run(p, d, deg, rho0, lam, s0, eps=1e-3):
    r = (p/2)**0.5; b = r-1
    co = np.zeros(deg+1)
    for k in range(d, deg+1): co[k] = rng.normal()/np.sqrt(float(factorial(k)))
    rho = np.array([rho0, rho0*lam])
    def g(s):
        a = co*np.exp(-s*np.arange(deg+1)); h = He.hermemul(a, a); h[0] += eps**2; return h
    def K0(y, s): h = g(s); return He.hermeval(y, h*np.exp(-rho[0]*(s+s0)*np.arange(len(h))))
    def V(s):
        R1 = rho[1]*(s+s0); e = np.exp(-R1); q = np.sqrt(1-e*e)
        k1 = (np.abs(K0(e*z[:, None]+q*z, s))**r) @ wz
        return np.log((k1**r) @ wz)
    hh = s0/20; s = 0.0
    v = [V(s+i*hh) for i in (-2, -1, 0, 1, 2)]
    V1 = (8*(v[3]-v[1])-(v[4]-v[0]))/(12*hh); V2 = (-v[4]+16*v[3]-30*v[2]+16*v[1]-v[0])/(12*hh*hh)
    R0 = rho[0]*s0
    # energy E = int W_{-1} |F'|^2
    R1 = rho[1]*s0; e1 = np.exp(-R1); q1 = np.sqrt(1-e1*e1); e0 = np.exp(-R0); q0 = np.sqrt(1-e0*e0)
    k1 = lambda x: (np.abs(K0(e1*x[..., None]+q1*z, 0.0))**r) @ wz
    FF = (k1(z)**r) @ wz
    W0 = lambda x: (k1(e1*x[..., None]+q1*z)**b) @ wz/FF
    x0 = z; dF = He.hermeval(e0*x0[:, None]+q0*z, He.hermeder(co))
    E = ((W0(x0)*np.abs(K0(x0, 0.0))**b)*((dF**2) @ wz)) @ wz
    return V1, V2, -2*r*r*E, -(2*b/R0)*abs(V1)
for args in [(3.0, 6, 6, 3., 7., .02), (5.0, 6, 9, 3., 7., .02), (7.0, 8, 12, 4., 9., .01), (7.5, 4, 14, 2., 7., .01), (6.0, 10, 10, 1., 7., .005)]:
    V1, V2, bd1, bd2 = run(*args)
    print(args, "V' = %.4f <= %.4f : %s ;  V'' = %.4f >= %.4f : %s" % (V1, bd1, V1 <= bd1+1e-6*abs(bd1), V2, bd2, V2 >= bd2))
