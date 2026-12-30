# Curated by Paata Ivanisvili
# Theorem 1.1 against the literature on Feynman integrals. For 0 < s < 3 let J^(d)(m1,m2,m3) be the two-loop vacuum integral
#   J^(d) = pi^(-d) int int dk dl / ((|k|^2+m1^2)(|l|^2+m2^2)(|k-l|^2+m3^2)),   d = 3 - s,   m = (|x|, |y|, |x-y|).
# (1) J^(d) = 2 Gamma(s) int_D N^(-s) dsigma. Left side: position space, a one-dimensional integral of three Macdonald functions,
#     independent of the ideal triangle; for s = 2 it is pi/(m1 m2 m3 (m1+m2+m3)).
# (2) Theorem 1.1 is then 2 Gamma((s+1)/2)^2 p_s = 4 A^2 J^(1-s) - s(s-1) J^(3-s)
#     (Davydychev-Tausk, hep-ph/9504431, (42) with 4-2 eps = 3-s; Tarasov, hep-th/9606018, (32) with d = 3-s). Evidence only.
import os, numpy as np
from scipy.special import kv
from scipy.integrate import quad
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_formula.py'), encoding='utf8').read()
exec(src[:src.index('    return A2*a, b') + len('    return A2*a, b')])          # only the quadrature "parts" of the first program
def J(m, d):
    nu = d/2 - 1; f = lambda r: r**(d - 1)*np.prod([(q/r)**nu*kv(nu, q*r) for q in m])
    r0 = 1e-9 if d < 1.2 else 1e-26; h = f(r0)*r0/(d if d < 2 else 6 - 2*d)      # below r0 the integrand is a power, r^(d-1) or r^(5-2d)
    return 2**(d/2 + 1)/gamma(d/2)*(h + quad(lambda t: f(np.exp(t))*np.exp(t), np.log(r0), 0, limit=400, epsrel=1e-12)[0] + quad(f, 1, 60/min(m), limit=400, epsrel=1e-12)[0])
K = lambda z, s: z*np.linalg.norm(z)**(-s - 1)
for s in (.4, .8, .95, 1.0, 1.5, 2.0, 2.6):
    e1 = e2 = 0
    for _ in range(40):
        x, y = rng.normal(size=3), rng.normal(size=3); m = [np.linalg.norm(v) for v in (x, y, x - y)]
        a, b = parts(x, y, s); j = J(m, 3 - s); e1 = max(e1, abs(2*gamma(s)*b - j)/j)
        p = K(x, s) @ K(y, s) + K(x, s) @ K(x - y, s) + K(y, s) @ K(y - x, s)
        if s < 1:                                   # d - 2 = 1 - s > 0: both integrals of (42)/(32) are convergent, no quadrature over D at all
            A2 = (x @ x)*(y @ y) - (x @ y)**2; e2 = max(e2, abs(4*A2*J(m, 1 - s) - s*(s - 1)*j - 2*gamma((s + 1)/2)**2*p)/(2*gamma((s + 1)/2)**2*p))
        if s == 2: e1 = max(e1, abs(j*np.prod(m)*sum(m)/np.pi - 1))
    print('s = %.2f, d = %.2f: largest relative error in (1): %.1e%s' % (s, 3 - s, e1, ', in (2) with both J from Macdonald functions: %.1e' % e2 if s < 1 else ''))
