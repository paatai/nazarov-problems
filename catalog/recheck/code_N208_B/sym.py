import sympy as sp
x,y,c,u,h,v,s,t=sp.symbols('x y c u h v s t',real=True)
r2=sp.sqrt(2)
Q=lambda z: sp.Rational(2,3)*z*(1-z)*(4*r2-3+4*(3-2*r2)*z)
a0=4*r2-5; a1=3-2*r2
print("Q interpolates:",[sp.simplify(Q(sp.Rational(p))-q) for p,q in((0,0),(1,0),('1/2',sp.Rational(1,2)),('1/4',r2/4))])
E=a0+4*a1*c
print("2Q(c)-Q(c-u)-Q(c+u) - (2u)^2 E(c) =",sp.simplify(sp.expand(2*Q(c)-Q(c-u)-Q(c+u)-4*u**2*E)))
print("E(1/2-v/2) - (1-2a1 v) =",sp.simplify(E.subs(c,sp.Rational(1,2)-v/2)-(1-2*a1*v)))
print("v(1-2a1v)^2 at v=1/2 minus 2a1 =",sp.simplify((v*(1-2*a1*v)**2).subs(v,sp.Rational(1,2))-2*a1))
print("d/dv = ",sp.factor(sp.diff(v*(1-2*sp.Symbol('a')*v)**2,v)))
# predecessor sec 6.5 factorisation on y=1/2
lhs=(sp.Rational(1,2)-x)**2+sp.Rational(1,4)-(2*Q(x/2+sp.Rational(1,4))-Q(x))**2
p=(34-24*r2)*x**3+(32*r2-45)*x**2+(20-14*r2)*x
print("6.5 factorisation defect:",sp.simplify(sp.expand(lhs-sp.Rational(1,4)*(1-2*x)**3*p)))
hh=sp.Rational(1,2)-x
print("agrees with h^3[2a1-h(1-2a1h)^2]:",sp.simplify(sp.expand(lhs-hh**3*(2*a1-hh*(1-2*a1*hh)**2))))
# derivative of h^2+J^2-(Q+h^2E)^2 in y for fixed h
Jf=sp.Function('J')(y); Ey=a0+4*a1*(y-h/2)
d=sp.diff(h**2+Jf**2-(Q(y)+h**2*Ey)**2,y)-(2*Jf*sp.diff(Jf,y)-2*(Q(y)+h**2*Ey)*(sp.diff(Q(y),y)+4*a1*h**2))
print("d/dy Psi formula defect:",sp.simplify(sp.expand(d)))
# F_c''
g=sp.Symbol('gamma',positive=True)
J=sp.Function('J'); F=J(c+u)**2-J(c-u)**2+4*u**2-4*J(c)**2+4*J(c)*J(c-u)
F2=sp.diff(F,u,2).doit()
JP,JM,dP,dM=sp.symbols('JP JM dP dM')
# substitute J''=-gamma/J by hand
z=sp.Dummy()
expr=2*dP**2+2*JP*(-g/JP)-2*dM**2-2*JM*(-g/JM)+8+4*sp.Symbol('Jc')*(-g/JM)
print("F'' =",sp.simplify(expr))
# J''''
Jz=sp.Function('J')(x); J2=-g/Jz
J3=sp.diff(J2,x); J4=sp.diff(J3,x).subs(sp.Derivative(Jz,(x,2)),J2)
print("J'''' + gamma(gamma+2J'^2)/J^3 =",sp.simplify(J4+g*(g+2*sp.diff(Jz,x)**2)/Jz**3))
# BIM23 Lemma 2.2, step 3 identity
l=sp.log(2); P=1+s/l+s**2/(2*l); Rr=1+s/(2*l)+(1-1/(2*l))*s**2
W=-(1-s)**2*P+(2-s)**2*Rr-1-s**2
vs=4*(l-1)**2*s**4+12*(1-l)*(2*l-1)*s**3-(17-18*l)*(2*l-1)*s**2-(12-24*l+16*l**2)*s+32*l**2-32*l+4
print("BIM23 v(s) identity defect:",sp.simplify(sp.expand(4*(1-s)**2*(1+s**2)*P-W**2+s**2*(1-s)**2/(4*l**2)*vs)), " v(0)=",sp.N(vs.subs(s,0)),"v(1)=",sp.N(vs.subs(s,1)),"coeffs",[sp.N(q,5) for q in sp.Poly(vs,s).all_coeffs()])
# predecessor, last step of Prop 6.2 for beta=1/2: f0 = y R R', need f0'<=0 on [1/8,1/2]
R=sp.expand(Q(y)/y); f0=sp.expand(y*sp.simplify(R)*sp.diff(R,y)); print("f0' coefficients (y^3..1):",[sp.N(q,6) for q in sp.Poly(sp.expand(sp.diff(sp.simplify(sp.expand(sp.cancel(f0))),y)),y).all_coeffs()],"f0'(1/2)=",sp.N(sp.diff(f0,y).subs(y,sp.Rational(1,2))))
