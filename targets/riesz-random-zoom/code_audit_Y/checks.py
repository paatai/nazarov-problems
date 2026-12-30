# Curated by Paata Ivanisvili
# Hostile audit of Theorem Y (N052): three small checks.
import numpy as np, sympy as sp
from scipy.special import gamma
# (a) Lemma 5(i): the spherical mean of K over v + rho S^{d-1} has modulus at most |v|^{-s}, and |Kbar - K| <= C rho^2 |v|^{-s-2} for |v| >= 2 rho
print('(a) d, eps: max of |Kbar_rho(v)| |v|^s (claimed <= 1); max of |Kbar-K| |v|^(s+2)/rho^2 for |v| >= 2 rho')
gx, gw = np.polynomial.legendre.leggauss(12); cut = np.concatenate([[-1], -1 + 2.0**-np.arange(60, -1, -1), [1]]); lo, hi = cut[:-1, None], cut[1:, None]      # cells shrink towards x = -1
x = ((lo + hi)/2 + (hi - lo)/2*gx).ravel(); w = ((hi - lo)/2*gw).ravel(); om = ((lo + 1) + (hi - lo)/2*(1 + gx)).ravel()   # om = 1 + x without cancellation
for d in (3, 4, 6):
    for eps in (0.02, 0.1, 0.3, 0.5):
        s = d - 1 - eps; W = w*(om*(1 - x))**((d - 3)/2); W = W/W.sum(); R = np.concatenate([np.linspace(.02, .98, 60), np.linspace(1.02, 1.98, 60), np.linspace(2, 30, 200)])
        f = np.array([(W*(r - 1 + om)*((r - 1)**2 + 2*r*om)**(-(s + 1)/2)).sum() for r in R]); far = R >= 2
        print('   ', d, eps, '%.5f' % np.max(np.abs(f)*R**s), '  %.3f' % np.max(np.abs(f[far] - R[far]**-s)*R[far]**(s + 2)))
# (b) planar density |y|^{-eps} on R^k, s = k - eps: field on the plane = c(eps) y/|y|; from |x|^{-a} * |x|^{-b} with a = s-1, b = eps
print('(b) c(eps)/eps for the density |y|^(-eps) (nonzero: the planar density is not reflectionless)')
for k in (2, 3, 5):
    out = []
    for eps in (1e-3, .01, .1, .3, .5):
        a, b = k - 1 - eps, eps; C = np.pi**(k/2)*gamma((k - a)/2)*gamma((k - b)/2)*gamma((a + b - k)/2)/(gamma(a/2)*gamma(b/2)*gamma(k - (a + b)/2)); s = k - eps; out.append(-C/(s - 1)/eps)
    print('    k =', k, [round(float(v), 4) for v in out])
# (c) (8.2) by an expansion u = h + sqrt(eps) psi(y) + eps a(y,h), h > 0, psi harmonic, Laplace(a) = 1/h  (div F = eps V, V -> 1/h)
y1, y2, h, t = sp.symbols('y1 y2 h t', positive=True); psi = y1**3 - 3*y1*y2**2 + 2*y1*y2 + y1; a = h*sp.log(h) - h + (y1**2 - y2**2)*h + y1*y2*h**1 - 3*y1
lap = lambda f: sp.diff(f, y1, 2) + sp.diff(f, y2, 2) + sp.diff(f, h, 2); assert sp.simplify(sp.diff(psi, y1, 2) + sp.diff(psi, y2, 2)) == 0 and sp.simplify(lap(a) - 1/h) == 0
u = h + t*psi + t**2*a; F2 = sum(sp.diff(u, v)**2 for v in (y1, y2, h)); r = sp.series(sp.expand((1 - F2)/2), t, 0, 3).removeO().coeff(t, 2)
Dw = sum(sp.diff(psi, p, q)**2 for p in (y1, y2) for q in (y1, y2)); print('(c) Laplace(r + log h) + |Dw|^2 =', sp.simplify(lap(r + sp.log(h)) + Dw))
# (d) the tensor identity (4.3): F.F - |F|^2/2 I = (e.e - I/2) + [-g e.e + e.m + m.e + N]
f1, f2, fh = sp.symbols('f1 f2 fh', real=True); F = sp.Matrix([f1, f2, fh]); T = F*F.T - (F.dot(F)/2)*sp.eye(3); rr = (1 - F.dot(F))/2; g = rr + f1**2 + f2**2
B = sp.zeros(3); B[2, 2] = -g; B[0, 2] = B[2, 0] = fh*f1; B[1, 2] = B[2, 1] = fh*f2; B[0, 0] = f1**2 + rr; B[1, 1] = f2**2 + rr; B[0, 1] = B[1, 0] = f1*f2
print('(d) tensor identity:', sp.simplify(T - (sp.diag(0, 0, 1) - sp.eye(3)/2) - B) == sp.zeros(3))
