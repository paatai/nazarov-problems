# Curated by Paata Ivanisvili
"""Numerical test of the tested transport identity (A.1) and of (A.2) in dimension two, for an explicit convex-gradient map
T = grad phi of the standard Gaussian, phi = c|x|^2/2 + sum w_k log cosh(a_k.x) (not separable).  The target potential V is defined by
the Monge-Ampere equation V(T(x)) = |x|^2/2 + log det D^2 phi(x); P = tau (D^2V o T) tau is computed from it by differentiation."""
import numpy as np, sympy as sp
x, y = sp.symbols('x y', real=True); X = (x, y)
phi = R = sp.Rational(4, 5)*(x**2+y**2)/2 + sp.Rational(1, 4)*sp.log(sp.cosh(x+y/2)) + sp.Rational(1, 5)*sp.log(sp.cosh(sp.Rational(7, 10)*x-y))
tau = sp.Matrix(2, 2, lambda i, j: sp.diff(phi, X[i], X[j])); W = (x**2+y**2)/2 + sp.log(tau.det())
gW = sp.Matrix([sp.diff(W, v) for v in X]); hW = sp.Matrix(2, 2, lambda i, j: sp.diff(W, X[i], X[j])); VT = tau.inv()*gW
P = hW - sp.Matrix(2, 2, lambda i, j: sum(VT[k]*sp.diff(tau[i, j], X[k]) for k in range(2)))
C = [[[sp.diff(tau[i, j], X[k]) for k in range(2)] for j in range(2)] for i in range(2)]
fn = sp.lambdify(X, [tau[0, 0], tau[0, 1], tau[1, 1], P[0, 0], P[0, 1], P[1, 0], P[1, 1]]+[C[i][j][k] for i in range(2) for j in range(2) for k in range(2)], 'numpy', cse=True)
g = np.arange(-8.5, 8.5001, .1); w = np.exp(-g*g/2); w = w/w.sum(); Xs, Ys = np.meshgrid(g, g); Ws = np.outer(w, w)
v = [np.broadcast_to(np.asarray(q, float), Xs.shape) for q in fn(Xs, Ys)]
t = np.stack([np.stack([v[0], v[1]], -1), np.stack([v[1], v[2]], -1)], -2); Pm = np.stack([np.stack([v[3], v[4]], -1), np.stack([v[5], v[6]], -1)], -2)
Cm = np.stack(v[7:], -1).reshape(Xs.shape+(2, 2, 2)); lam, Q = np.linalg.eigh(t); E = lambda f: (Ws*f).sum()
Ce = np.einsum('...ai,...bj,...ck,...abc->...ijk', Q, Q, Q, Cm)
print("smallest eigenvalue of P: %.4f (V convex: %s); spectrum of tau in [%.3f, %.3f]" % (np.linalg.eigvalsh((Pm+np.swapaxes(Pm, -1, -2))/2).min(), np.linalg.eigvalsh((Pm+np.swapaxes(Pm, -1, -2))/2).min() > 0, lam.min(), lam.max()))
def both(G, dG):
    GM = np.einsum('...ai,...i,...bi->...ab', Q, G(lam), Q); left = E(np.trace(GM@(np.eye(2)-Pm), axis1=-2, axis2=-1)); right = 0
    for i in range(2):
        for j in range(2):
            a, b = lam[..., i], lam[..., j]; dd = np.where(np.abs(a-b) > 1e-6, (G(a)-G(b))/np.where(np.abs(a-b) > 1e-6, a-b, 1), dG((a+b)/2))
            for k in range(2): right = right + E(Ce[..., i, j, k]**2*(G(a)/(lam[..., j]*lam[..., k])+dd/lam[..., k]))
    return left, right
for nm, G, dG in (("G=1", lambda s: 1+0*s, lambda s: 0*s), ("G=x^2", lambda s: s*s, lambda s: 2*s), ("G=1/x", lambda s: 1/s, lambda s: -1/s**2), ("G=log x", np.log, lambda s: 1/s)):
    l, r = both(G, dG); print("  %-8s E tr[G(tau)(I-P)] = %.10f   right side of (A.1) = %.10f" % (nm, l, r))
# (A.2) with w = a + b x:  F = int_0^x w^2, G = F/x, H = a log x + b x + const
for a, b in ((1., 0.), (0., 1.), (.5, .7)):
    G = lambda s: a*a+a*b*s+b*b*s*s/3; H = lambda s: a*np.log(s)+b*s; HM = np.einsum('...ai,...i,...bi->...ab', Q, H(lam), Q); EH = np.einsum('ab,abij->ij', Ws, HM)
    GM = np.einsum('...ai,...i,...bi->...ab', Q, G(lam), Q)
    print("  (A.2) w=%g+%gx: 2E|H-EH|^2 = %.6f <= %.6f <= %.6f" % (a, b, 2*E(((HM-EH)**2).sum((-1, -2))), E(np.trace(GM@(np.eye(2)-Pm), axis1=-2, axis2=-1)), E(G(lam).sum(-1))))
