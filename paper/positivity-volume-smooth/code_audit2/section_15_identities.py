# Curated by Paata Ivanisvili
# identities of Section 15 (Euclidean metric, n = 3): (15.2), the conjugation u = U/v, the density sigma_1, det A
import sympy as sp
x=sp.symbols('x1:4');L=sp.symbols('Lambda',positive=True)
U=sp.Function('U')(*x);v=sp.Function('v')(*x);be=sp.Function('beta')(*x);si=sp.Function('sigma')(*x);ph=sp.Function('phi')(*x)
g=lambda f:[sp.diff(f,y) for y in x]
dv=lambda F:sum(sp.diff(F[i],x[i]) for i in range(3))
lap=lambda f:dv(g(f))
R=lap(U)+L*U
Y=L*U**2+sum(a*a for a in g(U))
b=1-ph*U; s=1-ph*U+dv([ph*a for a in g(U)])/L
print('(15.2):',sp.simplify(sp.expand(dv([b*a for a in g(U)])+L*s*U-(R-ph*Y))))
u=U/v;b1=be*v**2;s1=si*v**2+v*dv([be*a for a in g(v)])/L
expr=dv([b1*a for a in g(u)])+L*s1*u - v*(dv([be*a for a in g(U)])+L*si*U)
print('(15.5):',sp.simplify(sp.expand(expr)))
# sigma_1 = (beta v^2)^q when -div(beta grad v)+L beta^q v^p - L sigma v = 0, q=3,p=5
D=L*be**3*v**5-L*si*v
print('sigma_1:',sp.simplify(si*v**2+v*D/L-(be*v**2)**3))
# det A for A = b1(Id+(t-1)P_perp), rank n-1
for n in range(3,7):
    B,S=sp.symbols('B S',positive=True)
    t=(S**(n-2)*B**(-n))**sp.Rational(1,n-1)
    print(n,sp.simplify(B**n*t**(n-1)-S**(n-2)))
# Prop 16.3: Laplacian of f(u) with u=w_N on the round sphere
N,r,uu=sp.symbols('N r u',positive=True)
print('d/dr:',sp.simplify(sp.diff(N**2*(r**(2*N-2)-uu**2),r)))
# exponents of Prop 14.3
n=sp.symbols('n');G=5*n**2+10*n+8;Bp=n*(G+9)+(n+1)*(G+1)+1;m=Bp+G+9
print('net exponent:',sp.expand(n*m+(n+1)*(G+1-Bp)),' Gamma-6-n(5n+10):',sp.expand(G-6-n*(5*n+10)))
