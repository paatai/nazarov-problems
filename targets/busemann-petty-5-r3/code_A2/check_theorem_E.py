# Curated by Paata Ivanisvili
# symbolic check of the coefficients in Theorem E of constructor_A2.md
from sympy import *
h,R,s=symbols('h R s',positive=True)
x=R**2-h**2
def lemma(F):
    """F(h,R): E[F f_K] = E[S] + E[c A_h[P,P]] with (1.3)"""
    G1=simplify(integrate(simplify(s*F.subs(R,s)),(s,h,R))/x)
    G2=simplify(h*G1-x*diff(G1,h))
    S=simplify(2*h*G2-x*diff(G2,h)); c=simplify(diff(G1,h)-diff(G2,R)/R)
    assert simplify(2*G1+x*diff(G1,R)/R-F)==0
    return S,c
S,c=lemma((R**2-h**2)/(h*R**3))                       # |grad log rho|^2 * h/R^3
print('(a) scalar part - [2(R-h)/h+2R|P|^2/h^3] =',simplify(S-(2*(R-h)/h+2*R*x/h**3)),'; coefficient of A_h[P,P] + 2/(R h^2) =',simplify(c+2/(R*h**2)))
S,c=lemma(h*log(R)/R**3)                              # log rho * h/R^3
print('(c) scalar part - [log h-|P|^2/h^2] =',simplify(expand_log(S-(log(h)-x/h**2),force=True)),'; coefficient of A_h[P,P] - 1/(hR(R+h)) =',simplify(expand_log(c-1/(h*R*(R+h)),force=True)))
S,c=lemma(h/R**3)                                     # total mass
print('(mass) scalar part - 1 =',simplify(S-1),'; coefficient =',simplify(c))
S,c=lemma(h)                                          # 3|K|: volume, F=h
print('(vol) scalar part =',simplify(S),'; coefficient =',simplify(c))
