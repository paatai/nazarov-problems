# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, l. 2700-2737: the "sharper" parity test is derived with an algebra error.
#   max_s [ 2sp - (1+H/lam)s^2 - g lam (p-s)^2 ] = p^2 (1+g lam-g H)/(1+H/lam+g lam),  printed: p^2 (1-g H)/(1+H/lam+g lam).
# Exact counterexample and the effect on the constants K_e, K_o for gamma_0=3.3, b_1=1.00707.  Usage: python3 parity_constant.py
from fractions import Fraction as F
import sympy as sp
s, p, H, l, g = sp.symbols('s p H lambda gamma', positive=True)
f = 2*s*p-(1+H/l)*s**2-g*l*(p-s)**2
s0 = sp.solve(sp.diff(f, s), s)[0]; mx = sp.simplify(f.subs(s, s0)); true = p**2*(1+g*l-g*H)/(1+H/l+g*l)
print('maximum over s equals p^2(1+g lam-g H)/(1+H/lam+g lam):', sp.simplify(mx-true) == 0)
P, HH, L, G = F(1), F(2), F(1), F(1, 10); s1 = P*(1+G*L)/(1+HH/L+G*L); val = 2*s1*P-(1+HH/L)*s1**2-G*L*(P-s1)**2
print('example p=1,H=2,lambda=1,gamma=.1: value at s=%s is %s = %.5f, printed bound %.5f' % (s1, val, float(val), float((1-G*HH)/(1+HH/L+G*L))))
def solve(n, kind, g0=3.3, b=1.00707):
    g = g0/n; lo, hi = 1., 50.
    for _ in range(200):
        k = (lo+hi)/2; h = k/(1+g*k)
        rhs = (b*b-g*h)/(b+h+g) if kind == 'printed' else (b*b+g*b-g*h)/(b+h+g) if kind == 'corrected' else b*b/(1+h) if kind == 'weak' else b*b*(1+g*b-g*h)/(b+h+g*b*b)
        if g*k*k/(1+g*k) > rhs: hi = k
        else: lo = k
    return hi, (hi+b)/(1+g*hi)
print('   n   K_e printed / corrected (same form) / corrected (exact maximum) / weaker test l.2717     K_o printed / corrected')
for n in (90, 100, 115, 116, 123, 124, 140, 164):
    a, c, e, w = solve(n, 'printed'), solve(n, 'corrected'), solve(n, 'exact'), solve(n, 'weak')
    print('%4d   %.5f / %.5f (+%.2f%%) / %.5f / %.5f     %.5f / %.5f (+%.2f%%)' % (n, a[0], c[0], 100*(c[0]/a[0]-1), e[0], w[0], a[1], c[1], 100*(c[1]/a[1]-1)))
