# Curated by Paata Ivanisvili
# symbolic check of (5.4): for unimodular u1,u2,u3 the sum over vertices of 2 Re[K(u_i-u_j) conj K(u_i-u_k)] equals |e1|^2 - 2,
# and of Lemma 3.1 (sum over vertices of K c + c K vanishes) for general points (z, conj z independent)
import sympy as sp
u1,u2,u3=sp.symbols('u1 u2 u3')
Kb=lambda a,b:(1/a-1/b)/(a-b)**2
Kc=lambda a,b:(a-b)/(1/a-1/b)**2
U=[u1,u2,u3]; p=0
for i in range(3):
    j,k=[x for x in range(3) if x!=i]
    p+=Kb(U[i],U[j])*Kc(U[i],U[k])+Kb(U[i],U[k])*Kc(U[i],U[j])
e1=u1+u2+u3; e2=u1*u2+u1*u3+u2*u3; e3=u1*u2*u3
print("p - (|e1|^2-2) =",sp.simplify(p-(e1*e2/e3-2)))
z=sp.symbols('z1:4'); w=sp.symbols('w1:4')
K=lambda i,j:(w[i]-w[j])/(z[i]-z[j])**2
c=lambda i,j:1/(z[i]-z[j])
s=0
for i in range(3):
    j,k=[x for x in range(3) if x!=i]
    s+=K(i,j)*c(i,k)+K(i,k)*c(i,j)
print("Lemma 3.1 sum =",sp.simplify(s))
