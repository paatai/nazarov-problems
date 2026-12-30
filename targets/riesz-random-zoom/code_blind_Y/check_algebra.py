# Curated by Paata Ivanisvili
# Algebraic facts used in the blind reconstruction of Theorem Y (N052(a)).
import sympy as sp
d=4; s,k,t=sp.symbols('s kappa t',positive=True)
v=sp.symbols('v1:5',real=True); r=sp.sqrt(sum(a*a for a in v)); K=[a*r**(-s-1) for a in v]
num={v[0]:sp.Rational(3,10),v[1]:sp.Rational(-7,10),v[2]:sp.Rational(11,10),v[3]:sp.Rational(2,5),s:sp.Rational(27,10)}
div=sum(sp.diff(K[i],v[i]) for i in range(d)); dl=d-1-s
print('div K - delta |v|^(-s-1) =',sp.N((div-dl*r**(-s-1)).subs(num)))
lap=sum(sp.diff(K[0],a,2) for a in v); print('Lap K_1 + (s+1) delta v_1 |v|^(-s-3) =',sp.N((lap+(s+1)*dl*v[0]*r**(-s-3)).subs(num)))
# jump of T n over a plane: F+ = e, F- = e - kappa n
e=sp.Matrix(sp.symbols('e1:5',real=True)); n=sp.Matrix([0,0,0,1]); Tn=lambda F: F*(F.dot(n))-sp.Rational(1,2)*F.dot(F)*n
print('T+ n - T- n - (kappa e - kappa^2 n/2) =',sp.simplify(Tn(e)-Tn(e-k*n)-(k*e-k**2*n/2)).T)
# E, M: T_hh = 1/2 - E, T_ij = -delta_ij/2 + M_ij, M = q q + G/2, |q|^2 + G/2 = E
p=sp.symbols('p'); q=sp.Matrix(sp.symbols('q1:4')); F2=p**2+q.dot(q); E=(1-p**2+q.dot(q))/2; G=1-F2
print(sp.simplify(p**2-F2/2-(sp.Rational(1,2)-E)),sp.simplify(q.dot(q)+G/2-E))
# d_ij(Q_i Q_j) = Lap |Q|^2/2 for Q = grad W, W harmonic
x=sp.symbols('x1:4'); W=x[0]**3-3*x[0]*x[1]**2+x[0]*x[1]*x[2]+x[1]**2-x[2]**2; Q=[sp.diff(W,a) for a in x]
print('Lap W =',sp.simplify(sum(sp.diff(W,a,2) for a in x)),' identity:',sp.expand(sum(sp.diff(Q[i]*Q[j],x[i],x[j]) for i in range(3) for j in range(3))-sum(sp.diff(sum(c*c for c in Q),a,2) for a in x)/2))
# constant in the Laplacian of the field of a plane: d*(2/omega) int (1+|y|^2)^(-(d+2)/2) dy = 1
for D in (3,4,5,7):
    om=2*sp.pi**sp.Rational(D,2)/sp.gamma(sp.Rational(D,2)); om1=2*sp.pi**sp.Rational(D-1,2)/sp.gamma(sp.Rational(D-1,2)); y=sp.symbols('y',positive=True)
    I=sp.gamma(sp.Rational(D-1,2))*sp.gamma(sp.Rational(3,2))/(2*sp.gamma(sp.Rational(D,2)+1)); print('d =',D,' constant',sp.simplify(D*2/om*om1*I))
