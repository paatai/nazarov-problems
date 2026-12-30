# Curated by Paata Ivanisvili
# w_tau is the law of X cosh s + i Y sinh s with exp(2 tau) = cosh 2s; orthogonality of H_k(zeta) in L2(w_tau), norm^2 = k! exp(2 k tau)
from sympy import *
tau=symbols('tau',positive=True); L=symbols('L',positive=True); A=(L+1)/2; B=(L-1)/2
def mom(k,V): return 0 if k%2 else factorial2(k-1)*V**(k//2) if k else Integer(1)
def E(P,y,e):
    P=Poly(expand(P),y,e); return sum(c*mom(i,A)*mom(j,B) for (i,j),c in P.terms())
y,e,x=symbols('y e x',real=True)
H=[Integer(1),x]
for k in range(1,6): H.append(expand(x*H[k]-k*H[k-1]))
ok=True
for m in range(6):
    for k in range(6):
        v=simplify(E(expand(H[m].subs(x,y+I*e))*expand(H[k].subs(x,y-I*e)),y,e)-(factorial(k)*L**k if m==k else 0)); ok&=(v==0)
print('orthogonality for degrees <= 5:',ok)
s=symbols('s',real=True); print(simplify(cosh(s)**2-(cosh(2*s)+1)/2),simplify(sinh(s)**2-(cosh(2*s)-1)/2))
