"""Exact (symbolic) checks of the identities used; all in Q(sqrt2) or Q(ln2)."""
from sympy import *
x,y,h,t,s,u,c,k=symbols('x y h t s u c k',real=True)
r2=sqrt(2)
a0=4*r2-5; a1=3-2*r2
Q=lambda z: Rational(2,3)*z*(1-z)*(4*r2-3+4*a1*z)
def zero(e): return simplify(expand(e))==0
print('Q(1/2)=1/2',zero(Q(Rational(1,2))-Rational(1,2)),' Q(1/4)=2^(-3/2)',zero(Q(Rational(1,4))-r2/4),' Q(0)=Q(1)=0',Q(0)==0 and Q(1)==0)
print("Q' formula",zero(diff(Q(x),x)-(Rational(2,3)*(4*r2-3)-4*a0*x-8*a1*x**2)),"Q''",zero(diff(Q(x),x,2)-(-4*a0-16*a1*x)))
T=a0+4*a1*y-2*a1*h
print('2Q(y-h/2)-Q(y-h)-Q(y)=h^2 T',zero(2*Q(y-h/2)-Q(y-h)-Q(y)-h**2*T))
R=1-2*Q(y)*T-h**2*T**2
print('h^2+Q(y)^2-(2Q(y-h/2)-Q(y-h))^2=h^2 R',zero(h**2+Q(y)**2-(2*Q(y-h/2)-Q(y-h))**2-h**2*R))
print('R_hh formula',zero(diff(R,h,2)-(-2*T**2+16*a1*h*T-8*a1**2*h**2)))
print('R(0,1/2-t)',zero(R.subs(h,0).subs(y,Rational(1,2)-t)-(1-Rational(1,3)*(1-4*t**2)*(1-4*a1*t)*(3-4*a1*t))))
# x=0, i.e. h=y : R(y,y)*y^2 = y^2+Q(y)^2-(2Q(y/2))^2
print('R(y,y) y^2',zero(R.subs(h,y)*y**2-(y**2+Q(y)**2-(2*Q(y/2))**2)))
Ry=Poly(expand(R.subs(h,y)),y)
q,rem=div(Ry,Poly(Rational(1,2)-y,y))
print('R(y,y) divisible by (1/2-y): remainder',simplify(rem.as_expr()))
q=Poly([radsimp(simplify(z)) for z in q.all_coeffs()],y)
print('cofactor',[ (z,N(z,12)) for z in q.all_coeffs()])
# y=1/2 (used in QJQ)
R12=expand(R.subs(y,Rational(1,2)))
print('R(h,1/2)=h(2a1-h(1-2a1 h)^2)',zero(R12-h*(2*a1-h*(1-2*a1*h)**2)),' zero at h=1/2',zero(2*a1-(1-a1)**2/2))
# p_beta of [9,6.5] at beta=1/2
b=Rational(1,2)
p=(18-3*2**(3+b)+2**(3+2*b))*x**3+(2**(5+b)-3*2**(2+2*b)-21)*x**2+(8+3*2**(1+2*b)-7*2**(1+b))*x+2-2**(2*b)
print('factorisation of [9,6.5]',zero((Rational(1,2)-x)**2+Rational(1,4)-(2*Q(x/2+Rational(1,4))-Q(x))**2-Rational(1,4)*(1-2*x)**3*p),'p coefficients',[N(z,8) for z in Poly(expand(p),x).all_coeffs()],'p(1/4)=',N(p.subs(x,Rational(1,4)),8))
# predecessor 6.2: p_y(h)
A=a0+4*a1*y
lhs=h*(2*Q(y-h/2)-Q(y-h))-(diff(Q(x),x).subs(x,y-h)-diff(Q(x),x).subs(x,y-h/2))*(h**2+Q(y)**2)
py=4*a1*h**3-A*h**2+6*a1*Q(y)**2*h-2*A*Q(y)**2+Q(y)
print('p_{y,1/2}(h) formula',zero(lhs-h*py))
# predecessor 6.2.2, h=y: f=1+r(y)^2-r(y/2)^2, f0=y r r'
r=Rational(2,3)*(1-y)*(4*r2-3+4*a1*y)
f0=y*r*diff(r,y)
print("f0''(1/4)=",N(diff(f0,y,2).subs(y,Rational(1,4)),8),"(claim >3.2)  f0'(1/2)=",N(diff(f0,y).subs(y,Rational(1,2)),8),"(claim <-0.6)  f0''(1/8)=",N(diff(f0,y,2).subs(y,Rational(1,8)),8)," f0'''(1/8),(1/2)=",N(diff(f0,y,3).subs(y,Rational(1,8)),6),N(diff(f0,y,3).subs(y,Rational(1,2)),6), " f0'(1/8)=",N(diff(f0,y).subs(y,Rational(1,8)),8))
# ---- BIM Lemma 2.2 at beta=1/2 ----
l=symbols('l',positive=True) # l = ln 2
P=1+s/l+s**2/(2*l); K=1/(2*l); Rr=1+K*s+(1-K)*s**2
D=(2-s)**2*Rr-(1-s)**2*P-1-s**2
v=4*(l-1)**2*s**4+12*(1-l)*(2*l-1)*s**3-(17-18*l)*(2*l-1)*s**2-(12-24*l+16*l**2)*s+32*l**2-32*l+4
print('BIM polynomial identity',simplify(expand(4*(1-s)**2*(1+s**2)*P-D**2+s**2*(1-s)**2/(4*l**2)*v))==0)
print('v coefficients at l=ln2',[N(z.subs(l,log(2)),10) for z in Poly(v,s).all_coeffs()],' v(1)=',N(v.subs(s,1).subs(l,log(2)),10), simplify(v.subs(s,1)-(32*l**2-32*l+1)))
# derivatives of L
X=symbols('X',positive=True); L=X*sqrt(log(1/X)/log(2)); ell=log(1/X)
print("L''",simplify(diff(L,X,2)+(ell+Rational(1,2))/(2*sqrt(log(2))*X*ell**Rational(3,2)))==0,
      "L'''",simplify(diff(L,X,3)-(ell**2-Rational(3,4))/(2*sqrt(log(2))*X**2*ell**Rational(5,2)))==0,
      "L''''",simplify(diff(L,X,4)-(-ell**3+ell**2/4+Rational(3,4)*ell-Rational(15,16))/(sqrt(log(2))*X**3*ell**Rational(7,2)))==0)
# derivatives of J from J J''=-g
g=symbols('g',positive=True); J=Function('J')
def red(e): 
    for _ in range(4): e=e.subs(diff(J(x),x,2),-g/J(x)).doit()
    return simplify(e)
J2=-g/J(x); J3=red(diff(J2,x)); J4=red(diff(J3,x))
print("J''''",simplify(J4+g*(g+2*diff(J(x),x)**2)/J(x)**3)==0,"  ((J')^2)''",simplify(red(diff(-2*g*diff(J(x),x)/J(x),x))-2*g*(g+diff(J(x),x)**2)/J(x)**2)==0)
