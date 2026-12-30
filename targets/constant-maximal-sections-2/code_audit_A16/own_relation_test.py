# Curated by Paata Ivanisvili
# Hostile audit: independent exact test of the relation l0(D_phi)=0 (Lemma 53 (b), (2.1), (2.2) of A14; second-order form of l0(P_K-A_K)=0) for phi = tr x^3 and phi = tr x^5, tr x^3 tr x^2-type.
# D_phi(u) = (1/2) int_{C_u} (d_u phi)^2 is computed by Gaussian calculus on u^perp, without (1.1).
# phi=tr x^3: d_u phi = 3 tr(theta^2 u).  X Gaussian in E, orthogonal to u: tr(X^2 u)=sum u_i d_i^2+sum_{i<j}(u_i+u_j)|X_ij|^2, d=diag X ~ N(0,C), C=I-J/4-uu^T, |X_ij|^2 ~ Exp(1).
import sympy as sp
s,y,e=sp.symbols('s y e'); R=sp.Rational
rho2=(1-4*s**2-2*y**2)/2                                   # |u|=1, u=(rho+s,-s+y,-s-y,-rho+s)
rho=sp.Symbol('rho')
u=[rho+s,-s+y,-s-y,-rho+s]
U=sp.diag(*u); J=sp.ones(4,4); uu=sp.Matrix(u)*sp.Matrix(u).T; C=sp.eye(4)-J/4-uu
w=(U*C).trace()**2+2*(U*C*U*C).trace()+sum((u[i]+u[j])**2 for i in range(4) for j in range(i+1,4))
w=sp.expand(w)
P=sp.Poly(w,rho); assert all(m[0]%2==0 for m in P.monoms()),"odd powers of rho"
w=sp.expand(sum(co*rho2**(m[0]//2) for m,co in P.terms()))
Q=sp.Poly(w,s,y); c=lambda i,j: Q.coeff_monomial(s**i*y**j)
print("w=E (tr X^2 u)^2 as polynomial in S,Y:",w)
print("l0 =",R(1425,2)*c(0,0)-51*c(2,0)-57*c(0,2)+3*c(4,0)-3*c(2,2)+15*c(0,4))
