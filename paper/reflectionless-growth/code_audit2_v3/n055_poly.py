# Curated by Paata Ivanisvili
# Independent exact check of Lemma 14.7 (polynomial) and of the product in Remark 14.22(a).
import sympy as sp
x, u, e = sp.symbols('x u eta', real=True)
W = sp.Integer(1)
for k in range(1, 5): W *= (x + k + sp.I*e)
for k in range(0, 5): W *= (4*x + 19 + 4*k - 4*sp.I*e)
W = sp.expand(W)
re = sp.expand(sp.re(W))
P = sp.Poly(re, x, e)
coef = {}
for (i, j), c in P.terms():
    assert j % 2 == 0
    coef.setdefault(i, {})[j//2] = c
claimed = {9: {0:1024}, 8: {0:44800}, 7: {1:4096,0:842880}, 6: {1:158720,0:8920800},
 5: {2:6144,1:2385280,0:58292052}, 4: {2:207360,1:17842400,0:242630115},
 3: {3:4096,2:2241920,1:69644888,0:639031370}, 2: {3:117760,2:9332000,1:131403870,0:1017815225},
 1: {4:1024,3:699520,2:11746052,1:82656530,0:878489574},
 0: {4:24320,3:410400,2:-2175405,1:-24507625,0:307245960}}
print('expansion of 4^5 Re W agrees with the text:', coef == claimed)
p0 = sum(c*u**j for j, c in claimed[0].items())
sq = 5*(4864*(u**2 + sp.Rational(135, 16)*u - 85)**2 + 45524*u**2 + 2075275*u + 26306792)
print('formula for p_0 agrees:', sp.expand(p0 - sq) == 0)
print('real roots of p_0:', sp.Poly(p0, u).nroots())
print('sign of p_0 by Sturm on (0,oo):', sp.Poly(p0, u).count_roots(0, None))
pr = sp.Integer(1)
for k in range(5): pr *= (k + 3*sp.I)*(k + 5 - 3*sp.I)
print('product of Remark 14.22(a):', sp.expand(pr))
