"""Exact symbolic check of the n = 2 identity for (D_4) in section 5 (polynomial identity in the inner products; test space R^3 has enough free inner products because the identity is checked for all coordinates)."""
import sympy as sp
k=3
m=sp.Matrix(sp.symbols('m0:%d'%k)); b1=sp.Matrix(sp.symbols('b0:%d'%k)); b2=sp.Matrix(sp.symbols('d0:%d'%k)); c=sp.Matrix(sp.symbols('c0:%d'%k))
F=0
for x1 in (1,-1):
    for x2 in (1,-1):
        g=m+b1*x1+b2*x2+2*c*x1*x2           # u = b1 x1 + b2 x2 + c x1 x2, g = m + Delta u
        v1=x1*(b1+c*x2); v2=x2*(b2+c*x1)
        F+=(g.dot(g))**2-(m.dot(m)+v1.dot(v1)+v2.dot(v2))**2
F=sp.expand(F/4)
R=4*c.dot(c)*m.dot(m)+12*c.dot(c)**2+4*(b1.dot(b1)*c.dot(c)-b1.dot(c)**2)+4*(b2.dot(b2)*c.dot(c)-b2.dot(c)**2)+4*(m.dot(b1)+2*b2.dot(c))**2+4*(m.dot(b2)+2*b1.dot(c))**2+4*(2*m.dot(c)+b1.dot(b2))**2
print('n=2 identity holds:',sp.expand(F-R)==0)
