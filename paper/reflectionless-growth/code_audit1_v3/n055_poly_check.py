# Curated by Paata Ivanisvili
# Paper audit 1, N055 (paper/reflectionless-growth, version 3): Lemma 14.7 re-computed from scratch (exact), written
# without looking at code/gamma_phase_exact.py.
from sympy import symbols, I, Rational, expand, re, Poly, simplify, prod, factor
x,eta=symbols('x eta',real=True); u=symbols('u',nonnegative=True)
W=1
for k in range(1,5): W=expand(W*(x+k+I*eta))
for k in range(0,5): W=expand(W*(x+Rational(19,4)+k-I*eta))
R=expand((W+W.subs(I,-I))/2)          # real part (x, eta real)
R=expand(4**5*R)
P=Poly(R,x)
paper={9:1024,8:44800,7:4096*u+842880,6:158720*u+8920800,5:6144*u**2+2385280*u+58292052,4:207360*u**2+17842400*u+242630115,
3:4096*u**3+2241920*u**2+69644888*u+639031370,2:117760*u**3+9332000*u**2+131403870*u+1017815225,
1:1024*u**4+699520*u**3+11746052*u**2+82656530*u+878489574,0:24320*u**4+410400*u**3-2175405*u**2-24507625*u+307245960}
ok=True
for j in range(0,10):
    c=P.coeff_monomial(x**j)
    d=expand(c-paper[j].subs(u,eta**2) if hasattr(paper[j],'subs') else c-paper[j])
    print(j,'difference:',d); ok&=(d==0)
print('degree in x:',P.degree(),' all equal:',ok)
sq=5*(4864*(u**2+Rational(135,16)*u-85)**2+45524*u**2+2075275*u+26306792)
print('p0 formula difference:',expand(sq-paper[0]))
