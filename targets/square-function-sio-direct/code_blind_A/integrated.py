# Curated by Paata Ivanisvili
# Blind reconstruction A.  phi = 1_[0,1): the integrated symmetrized kernel of the averaged square function in closed form (Section 2.3, 5.2).
# F_0 = sum over vertices of (x-y).(x-z) Psi(|x-y|,|x-z|),  Psi(r1,r2) = int_0^oo t^(-2s-2) psi(r1/t) psi(r2/t) dt/t,  psi(r) = min(1, r^(-s'-1))/(s'+1), s' = s+eta.
# usage: python3 integrated.py
import numpy as np
from kernels import tri, sides
def Psi(r1, r2, s, eta):
    r1, r2 = np.minimum(r1, r2), np.maximum(r1, r2); sp = s+eta
    I1 = (r1*r2)**(-sp-1)*r1**(2*eta)/(2*eta)
    I2 = r2**(-sp-1)*(r1**(eta-s-1)-r2**(eta-s-1))/(s+1-eta)
    I3 = r2**(-2*s-2)/(2*s+2)
    return (I1+I2+I3)/(sp+1)**2
def F(x, y, z, s, eta):
    dot = lambda a, b: np.real(a*np.conj(b)); P = lambda a, b: Psi(np.abs(a), np.abs(b), s, eta)
    return dot(x-y, x-z)*P(x-y, x-z)+dot(y-x, y-z)*P(y-x, y-z)+dot(z-x, z-y)*P(z-x, z-y)
def F_raw(x, y, z, s):                                   # no averaging: psi = phi = 1_[0,1)
    dot = lambda a, b: np.real(a*np.conj(b)); P = lambda a, b: np.maximum(np.abs(a), np.abs(b))**(-2*s-2)/(2*s+2)
    return dot(x-y, x-z)*P(x-y, x-z)+dot(y-x, y-z)*P(y-x, y-z)+dot(z-x, z-y)*P(z-x, z-y)
rng = np.random.default_rng(3)
print("s < 1: min over 4*10^5 triangles of F * L^(2s) (averaged), and without averaging")
for s in (0.2, 0.5, 0.8, 0.9):
    row = []
    for eta in (0.01, 0.05, 0.1, (1-s)/2):
        m = np.inf
        for flat in (False, True):
            x, y, z = tri(200000, flat); L = np.max(sides(x, y, z), axis=0); m = min(m, np.min(F(x, y, z, s, eta)*L**(2*s)))
        row.append("eta %.3f: %8.3f" % (eta, m))
    m = np.inf
    for flat in (False, True):
        x, y, z = tri(200000, flat); L = np.max(sides(x, y, z), axis=0); m = min(m, np.min(F_raw(x, y, z, s)*L**(2*s)))
    print("  s = %.1f  " % s, " | ".join(row), " | raw phi: %.3f" % m)
print("s = 1: F at equally spaced collinear points 0, 1, 2 (should be < 0 for every eta), and the minimum over triangles")
for eta in (0.01, 0.05, 0.2, 0.5):
    x, y, z = np.array([0j]), np.array([1+0j]), np.array([2+0j]); f0 = F(x, y, z, 1.0, eta)[0]
    m = np.inf
    for flat in (False, True):
        a, b, c = tri(200000, flat); L = np.max(sides(a, b, c), axis=0); m = min(m, np.min(F(a, b, c, 1.0, eta)*L**2))
    print("  eta = %.2f : F(0,1,2) = %+.4f ; min F L^2 = %+.4f" % (eta, f0, m))
