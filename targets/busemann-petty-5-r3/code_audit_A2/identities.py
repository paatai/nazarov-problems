# Curated by Paata Ivanisvili
# Audit of constructor_A2.md, Theorem E: the exact identities (1.4), (1.5), for bodies far from the ball and for polytopes (floating point).
import numpy as np
from scipy.integrate import dblquad, quad
def grid(m):
    z, g = np.polynomial.legendre.leggauss(m); ph = (np.arange(2*m) + .5)*np.pi/m; Z, F = np.meshgrid(z, ph, indexing='ij'); s = np.sqrt(1 - Z*Z)
    return np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3), np.repeat(g/2, 2*m)/(2*m)
print('--- shifted ellipsoids: 0 inside, not the centre')
for ax, c, m in (((1, 2, 3), (.3, -.5, 1.1), 300), ((1, 1, 6), (.2, .1, 3.), 500), ((1, 5, 5), (.5, 1., -2.), 500)):
    U, W = grid(m); D2 = np.diag(np.array(ax, float)**2); c = np.array(c); E = lambda f: np.sum(W*f)
    q = np.sqrt(np.einsum('ij,jk,ik->i', U, D2, U)); X = U@D2/q[:, None] + c; h = np.sum(X*U, 1); R = np.linalg.norm(X, axis=1); P = X - h[:, None]*U; p2 = np.sum(P*P, 1)
    APP = np.einsum('ij,jk,ik->i', P, D2, P)/q - np.sum((U@D2)*P, 1)**2/q**3                      # Hessian of h in R^3 on the tangent vector P
    I2 = np.linalg.inv(D2); a = np.einsum('ij,jk,ik->i', U, I2, U); b = U@I2@c; rho = (b + np.sqrt(b*b + a*(1 - c@I2@c)))/a; N = (rho[:, None]*U - c)@I2
    t2 = np.sum(N*N, 1)/np.sum(N*U, 1)**2 - 1
    l4, r4 = E(t2), E(2*(R - h)/h + 2*R*p2/h**3) - 2*E(APP/(R*h*h)); l5, r5 = E(np.log(h)) - E(np.log(rho)), E(p2/h**2) - E(APP/(h*R*(R + h)))
    print('axes %s: (1.4) %.10f = %.10f   (1.5) %.10f = %.10f   D_psi %.4f D_phi %.4f' % (ax, l4, r4, l5, r5, E(p2/h**2), l4))
print('--- cube: the curvature sits on the edges, <A grad h, grad h> du -> q^2 dq dL (q = coordinate along the edge)')
# one face / one vertex cone and symmetry; directions w in the cone over the face x3 = 1: density of sigma is 1/(4 pi) (1+a^2+b^2)^(-3/2) da db
f = lambda g: 6*dblquad(lambda a, b: g(a, b)/(4*np.pi*(1 + a*a + b*b)**1.5), -1, 1, -1, 1, epsabs=1e-11, epsrel=1e-11)[0]
Elr = f(lambda a, b: .5*np.log(1 + a*a + b*b)); Dphi = f(lambda a, b: a*a + b*b)                  # rho = |(a,b,1)|, normal e3
v = lambda a, b: (1 + abs(a) + abs(b))/np.sqrt(1 + a*a + b*b)                                    # h of the cube is the l1 norm
f4 = lambda g: 24*dblquad(lambda a, b: g(v(a, b))/(4*np.pi*(1 + a*a + b*b)**1.5), 0, 1, 0, 1, epsabs=1e-11, epsrel=1e-11)[0]; R = np.sqrt(3)
Elh = f4(np.log); Dpsi = f4(lambda h: 3/h**2 - 1); first = f4(lambda h: 2*(R - h)/h + 2*R*(3 - h*h)/h**3)
ed = lambda g: 12/(4*np.pi)*dblquad(lambda q, be: q*q*g(np.cos(be) + np.sin(be), np.sqrt(2 + q*q)), 0, np.pi/2, -1, 1, epsabs=1e-11, epsrel=1e-11)[0]
print('(1.5) E log(h/rho) = %.9f, D_psi - edges = %.9f   (D_psi = %.6f)' % (Elh - Elr, Dpsi - ed(lambda h, r: 1/(h*r*(r + h))), Dpsi))
print('(1.4) D_phi        = %.9f, first - 2 edges = %.9f' % (Dphi, first - 2*ed(lambda h, r: 1/(r*h*h))))
print('--- sharpness: ball cut by two planes at distance cos(eps)')
for ep in (.5, .2, .05, .01):
    I = lambda g: quad(lambda s: g(s)*np.sin(s), 0, ep, epsabs=1e-16, epsrel=1e-12)[0]
    e = I(lambda s: np.log(np.cos(ep - s)*np.cos(s)/np.cos(ep))); d = I(lambda s: np.tan(ep - s)**2); p = I(lambda s: np.tan(s)**2)
    print('eps %.2f: e/D_psi = %.6f, D_phi/D_psi = %.6f, e/(eps^4/24) = %.5f' % (ep, e/d, p/d, 2*e/(ep**4/12)/2))
