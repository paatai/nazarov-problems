# Curated by Paata Ivanisvili
# Exact verification of the matrix used in Section 6 (rational arithmetic), and of the rank 7 of the derivative.
import sympy as sp
t=[0,9,10,12]; g=[0,1,2,-4]; a=[132,-105,48,0]; h=[-2058,291,67,0]
n=lambda i,j,a,g,h: a[i]-a[j]+h[j]*(g[i]-g[j])
K=[[0 if i==j else sp.Rational(n(i,j,a,g,h),t[i]-t[j]) for j in range(4)] for i in range(4)]
print("Curated by Paata Ivanisvili"); print("K =",K)
print("row sums",[sum(r) for r in K],"column sums",[sum(K[i][j] for i in range(4)) for j in range(4)])
print("S =",sum(K[i][j]*(1 if t[i]>t[j] else -1) for i in range(4) for j in range(4) if i!=j))
A=sp.symbols('a0:4'); G=sp.symbols('g0:4'); H=sp.symbols('h0:4'); X=list(A)+list(G)+list(H)
R=[sum(n(i,j,A,G,H)/sp.Integer(t[i]-t[j]) for j in range(4) if j!=i) for i in range(4)]
C=[sum(n(i,j,A,G,H)/sp.Integer(t[i]-t[j]) for i in range(4) if i!=j) for j in range(4)]
J=sp.Matrix(R+C).jacobian(X).subs(dict(zip(X,a+g+h)))
print("rank of the derivative of (row sums, column sums):",J.rank())
