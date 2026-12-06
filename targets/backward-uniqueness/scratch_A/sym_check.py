"""Symbolic sanity checks for constructor_A (not part of any proof).

Epoch coordinates (e_n, e_{n+1}); A restricted to the plane is q^n diag(1, q).
Curve parameter: Theta (log-radius); ell = Theta - nL; phi = phi(ell); eta = phi'(ell).
"""
import sympy as sp

l, k, n, eps = sp.symbols('ell k n epsilon', positive=True)
phi = sp.Function('phi')(l)
q = 1 - k
Theta = sp.Symbol('Theta')

E = sp.Matrix([sp.cos(phi), sp.sin(phi)])
Ed = E.diff(l)
Amat = q**n * sp.diag(1, q)
AEE = (E.T * Amat * E)[0]

Gamma = E - Amat * (E - Ed) / AEE
eta = phi.diff(l)
a = 1 - k*sp.sin(phi)**2
sig = sp.sin(phi)*sp.cos(phi)
Gamma_claim = sp.Matrix([-sp.sin(phi)*(k*sig + eta), sp.cos(phi)*(k*sig + q*eta)]) / a
print("Gamma - claimed formula:", sp.simplify(Gamma - Gamma_claim).T)

# <AE,E> = q^n a(phi)
print("<AE,E> - q^n a:", sp.simplify(AEE - q**n * a))

# g = A x'(t) + x with x(t) = eps e^{-Theta} E(Theta),  dt/dTheta = <AE,E>
y = eps*sp.exp(-l)*E   # use ell as the running variable inside one epoch (Theta = nL + ell)
xdot_t = y.diff(l) / AEE
g = Amat * xdot_t + y
print("g - eps e^{-Theta} Gamma:", sp.simplify(g - eps*sp.exp(-l)*Gamma).T)

# derivative of Gamma: claimed formula
etad = eta.diff(l)
F1 = -sp.sin(phi)*(k*sig + eta)
F2 = sp.cos(phi)*(k*sig + q*eta)
Gd = Gamma_claim.diff(l)
Gd1_claim = -(eta*sp.cos(phi)*(k*sig + eta) + sp.sin(phi)*(k*eta*sp.cos(2*phi) + etad))/a \
            - 2*k*sig*eta/a**2 * sp.sin(phi)*(k*sig + eta)
Gd2_claim = (-eta*sp.sin(phi)*(k*sig + q*eta) + sp.cos(phi)*(k*eta*sp.cos(2*phi) + q*etad))/a \
            + 2*k*sig*eta/a**2 * sp.cos(phi)*(k*sig + q*eta)
print("dGamma1 - claim:", sp.simplify(Gd[0] - Gd1_claim))
print("dGamma2 - claim:", sp.simplify(Gd[1] - Gd2_claim))

# Gamma at nodes: phi=0, eta=0 and phi=pi/2, eta=0
p, e_ = sp.symbols('p e_')
Gs = Gamma_claim.subs(eta, e_).subs(phi, p)
print("Gamma(phi=0,eta=0):", sp.simplify(Gs.subs({p: 0, e_: 0})).T,
      " Gamma(phi=pi/2,eta=0):", sp.simplify(Gs.subs({p: sp.pi/2, e_: 0})).T)

# polar decomposition check: Gamma = -m eta e + (m + (b/a) eta) e_perp
b = 1 - k*sp.cos(phi)**2
m = k*sig/a
eperp = sp.Matrix([-sp.sin(phi), sp.cos(phi)])
print("polar form check:", sp.simplify(Gamma_claim - (-m*eta*E + (m + b/a*eta)*eperp)).T)
