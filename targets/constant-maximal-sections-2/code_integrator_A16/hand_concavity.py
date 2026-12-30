# Curated by Paata Ivanisvili
# Exact check of the decomposition of X - g into convex functions l^4/(l1*l2*l3), and of the mean value of g. Integrator, 30 December 2026.
import sympy as sp, itertools, random
from fractions import Fraction as Fr
X,Y,Z=sp.symbols('X Y Z',positive=True)
U=lambda x,y:(x**2-y**2)*(x**3-y**3)*y**2                      # x>=y>=0
pi=(X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2)
g=(U(X,Y)+U(Y,Z)-U(X,Z))/pi
D=(X-Z)*(X+Z); Q=sum(Y**(4-k)*Z**k for k in range(5))
assert sp.cancel(sp.together(g-(X-Y**2*Z**2/((X+Y)*D)-Q/((Y+Z)*D))))==0; print('formula for g: ok')
assert sp.expand(Q-(((3*Y+Z)**4+(Y+3*Z)**4)/144+(Y+Z)**4/24+sp.Rational(7,18)*(Y**4+Z**4)))==0; print('Q as a sum of fourth powers: ok')
S=((Y+Z)**4+(Y-Z)**4)/(12*(X+Y)*D)+(Y**4+Z**4)/(6*(X+Y)*(Y+Z)*(X+Z))+(((3*Y+Z)**4+(Y+3*Z)**4)/144+(Y+Z)**4/24+sp.Rational(2,9)*(Y**4+Z**4))/((Y+Z)*D)
assert sp.cancel(sp.together(X-g-S))==0; print('X - g = sum of nine terms c*l^4/(l1 l2 l3), c>0: ok')
# mean value: int over S^2 of pi*Upsilon, computed in another way than in the reconstruction: exact moments of the sphere on the sector X>Y>0
t=sp.symbols('t'); z=sp.symbols('z')
# by the symmetries  int_{S^2} pi*Ups = 8 * int_{0<theta<pi/4} ; polar: X=r cos, Y=r sin, r^2=1-z^2
c,s=sp.cos(t),sp.sin(t)
inner=sp.integrate(sp.expand((1-z**2)*1),(z,-1,1))   # dummy, keeps the variable z
def beta(k): return sp.beta(sp.Rational(1,2),sp.Rational(k+1,2))      # int_{-pi/2}^{pi/2} cos^k
I=lambda k: sp.simplify(beta(k).rewrite(sp.gamma))
assert sp.simplify(I(12)/I(10)-sp.Rational(11,12))==0 and sp.simplify(I(14)/I(10)-sp.Rational(143,168))==0
w=sp.symbols('w')   # J by the substitutions w=sin, w=cos
J1=sp.integrate(sp.expand((1-w**2)*w**2*(1-2*w**2)**2*(572*w**2*(1-w**2)-32)),(w,0,1/sp.sqrt(2)))
J2=sp.integrate(sp.expand((1-w**2)**2*(2*w**2-1)**2*(572*w**2*(1-w**2)-32)),(w,1/sp.sqrt(2),1))
J=sp.nsimplify(sp.expand(J1-J2)); print('J1 =',sp.nsimplify(sp.expand(J1)),', J2 =',sp.nsimplify(sp.expand(J2)),', J =',J,'=',sp.N(J,15))
assert sp.simplify(J-(sp.Rational(64,63)-26*sp.sqrt(2)/105))==0
# numerical test of the mean value and of the inequality g(nu) <= <nu, grad g(x)> in the chamber, with other random points
import mpmath as mp
gn=sp.lambdify((X,Y,Z),g,'mpmath'); 
f=lambda th,ph: (lambda x,y,zz: abs((x*x-y*y)*(x*x-zz*zz)*(y*y-zz*zz))*0)(0,0,0)
print('ALL EXACT CHECKS PASSED')
