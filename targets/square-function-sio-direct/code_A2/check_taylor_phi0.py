# Curated by Paata Ivanisvili
# Check of 8.4 in constructor_A2.md for the Riesz kernel (n=1).  Taylor terms of order k:
#   d^k/de^k [ (u+e h).h g(|u+e h|) ] at e=0,  kappa_i(v) = v_i g(|v|),  h = z-x,  u.h = -p q c.
# The part depending on (p,c) is d^k/de^k psi(e), psi(e) = (-p c + e) g(sqrt(p^2 - 2 e p c + e^2)); Phi_0 integrates it
# against p^{s-1} (1-c^2)^{(s-3)/2} dp dc.  Expected: 0 for k = 1, 3, 5 (for even k trivially, by parity).
# g(r) = r^{-s-1} chi(r), chi(r) = ((r-1/2)(2-r))^12 on (1/2,2); Gauss-Legendre in p and in theta.
import numpy as np, sympy as sp
e, p, c, S = sp.symbols('e p c S', real=True)
r2 = p**2 - 2*e*p*c + e**2
r = sp.sqrt(r2)
psi = (-p*c + e) * r**(-S - 1) * ((r - sp.Rational(1, 2)) * (2 - r))**12
xg, wg = np.polynomial.legendre.leggauss(200)
P = 0.5 + 0.75*(xg + 1); WP = 0.75*wg
TH = 0.5*np.pi*(xg + 1); WT = 0.5*np.pi*wg
for k in (1, 3, 5):
    fk = sp.lambdify((p, c, S), sp.diff(psi, e, k).subs(e, 0), 'numpy')
    for s in (1.5, 2.5):
        PP, TT = np.meshgrid(P, TH, indexing='ij')
        val = fk(PP, np.cos(TT), s) * PP**(s - 1) * np.sin(TT)**(s - 2)
        W = np.outer(WP, WT)
        I, A = np.sum(W*val), np.sum(W*np.abs(val))
        print(f"s={s}, k={k}: Phi_0 = {I:+.3e}, integral of |.| = {A:.3e}, ratio {abs(I)/A:.1e}")
