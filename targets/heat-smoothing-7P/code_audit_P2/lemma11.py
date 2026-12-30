# Curated by Paata Ivanisvili
# Lemma 11 symbolic; the constants in Theorem 3(b)
import sympy as sp
s1,s2,s3,s4,e,u,th=sp.symbols('s1 s2 s3 s4 e u theta',positive=True)
S,Sp=s1+s2,s3+s4; d,dp=(s1-s2)/2,(s4-s3)/2; t,tp=2*d/S,2*dp/Sp; E=e*t*tp/(1-th*t*tp)
lhs=u*E/2+2*E*d*dp/u-E*(S+Sp)/2+2*e*d*dp/u; rhs=E*(S-u)*(Sp-u)/(2*u)+e*(1-th)/(2*u)*S*Sp*t**2*tp**2/(1-th*t*tp)
print("Lemma 11: lhs-rhs =",sp.simplify(lhs-rhs))
p,A,B=sp.symbols('p A B',positive=True); al=1-2/p
print("Thm 3(b), opposite signs:",sp.simplify(A**2+B**2+2*A*B-(2/p)*((A+B)**2+al*(A-B)**2)-((p-2)**2/p**2*(A**2+B**2)+(2-8/p**2)*A*B)),"; 4(p-1)/p^2-(2/p)(1+al) =",sp.simplify(4*(p-1)/p**2-(2/p)*(1+al)))
R,Rb,U=sp.symbols('R Rb U'); Phi=sp.Function('Phi'); f=sp.diff(Phi(R*Rb),R,2,Rb,2).doit(); g=sp.diff(U**2*sp.diff(Phi(U),U,2),U,2)
P5=lambda ex:sp.simplify(ex)
F=sp.exp; test=lambda ph:sp.simplify(sp.diff(ph(R*Rb),R,2,Rb,2)-sp.diff(U**2*sp.diff(ph(U),U,2),U,2).subs(U,R*Rb))
print("(U^2 Phi'')'' formula, Phi=exp, log(1+U), U^5:",[test(ph) for ph in (sp.exp,lambda z:sp.log(1+z),lambda z:z**5)])
# homogeneity of the certificate scaling and the trivial certificate beta=1/2, a=S/4, c=0
a=(s1+s2+s3+s4)/4; b=sp.Rational(1,2); K=a+(b+b/2)*u-b*(s1+s2+s3+s4)/2+2*b*d*dp/u; print("trivial certificate: kernel =",sp.factor(sp.simplify(K-(sp.Rational(3,4)*u+d*dp/u))),"+ 3u/4 + dd'/u")
