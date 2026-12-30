# Curated by Paata Ivanisvili
# Exact certificate for Lemma C (concavity of g on the chamber) and Lemma M (positive mean).
# Needs only sympy; every step is exact arithmetic over Q or Q(sqrt 2). Exit code 0 = all assertions hold.
import sympy as sp, random
from fractions import Fraction as Fr
X,Y,Z,a,b,c=sp.symbols('X Y Z a b c')
def Ups(x,y):              # Upsilon(X,Y) for x>=y>=0
    return (x**2-y**2)*(x**3-y**3)*y**2
pi=(X**2-Y**2)*(X**2-Z**2)*(Y**2-Z**2)
num=Ups(X,Y)+Ups(Y,Z)-Ups(X,Z)             # Upsilon(Z,X)=-Upsilon(X,Z)
q=Y**4+Y**3*Z+Y**2*Z**2+Y*Z**3+Z**4
g=X-Y**2*Z**2/((X+Y)*(X**2-Z**2))-q/((X**2-Z**2)*(Y+Z))
assert sp.cancel(sp.together(num/pi-g))==0
assert sp.expand(sp.diff(pi,X,2)+sp.diff(pi,Y,2)+sp.diff(pi,Z,2))==0
assert sp.cancel(sp.together(X*sp.diff(g,X)+Y*sp.diff(g,Y)+Z*sp.diff(g,Z)-g))==0      # homogeneous of degree 1
print('g = Upsilon^#/pi, pi harmonic, Euler relation: ok')
den={'YY':(X+Y)**3*(X**2-Z**2)*(Y+Z)**3,'ZZ':(X+Y)*(X**2-Z**2)**3*(Y+Z)**3,'det':(X+Y)**4*(X**2-Z**2)**4*(Y+Z)**4}
gyy,gzz,gyz=sp.diff(g,Y,2),sp.diff(g,Z,2),sp.diff(g,Y,Z)
expr={'YY':-gyy,'ZZ':-gzz,'det':gyy*gzz-gyz**2}
P={}
for k in expr:
    n=sp.cancel(sp.together(expr[k]*den[k])); assert sp.denom(n)==1
    p=sp.Poly(sp.expand(sp.expand(n).subs({X:a+b+c,Y:b+c,Z:c},simultaneous=True)),a,b,c)
    P[k]=p; cs=p.coeffs()
    print(k,': numerator homogeneous of degree',p.total_degree(),', terms',len(cs),', min coeff',min(cs),', max coeff',max(cs))
    assert p.is_homogeneous and all(t.is_Integer and t>0 for t in cs)
    assert any(m[2]==0 for m in p.monoms())      # does not vanish identically on Z=0
# independent check of the three identities at random rational points (plain Fractions, derivatives by hand-made jets)
class J:
    def __init__(s,v,p=0,q=0,r=0,t=0,u=0): s.c=[Fr(v),Fr(p),Fr(q),Fr(r),Fr(t),Fr(u)]   # value,Y,Z,YY,YZ,ZZ
    @staticmethod
    def w(o): return o if isinstance(o,J) else J(o)
    def __add__(s,o): return J(*[x+y for x,y in zip(s.c,J.w(o).c)])
    __radd__=__add__
    def __neg__(s): return J(*[-x for x in s.c])
    def __sub__(s,o): return s+(-J.w(o))
    def __rsub__(s,o): return J.w(o)-s
    def __mul__(s,o):
        A,B=s.c,J.w(o).c
        return J(A[0]*B[0],A[1]*B[0]+A[0]*B[1],A[2]*B[0]+A[0]*B[2],A[3]*B[0]+2*A[1]*B[1]+A[0]*B[3],A[4]*B[0]+A[1]*B[2]+A[2]*B[1]+A[0]*B[4],A[5]*B[0]+2*A[2]*B[2]+A[0]*B[5])
    __rmul__=__mul__
    def __truediv__(s,o):
        A=J.w(o).c;i=1/A[0]
        return s*J(i,-A[1]*i*i,-A[2]*i*i,-A[3]*i*i+2*A[1]**2*i**3,-A[4]*i*i+2*A[1]*A[2]*i**3,-A[5]*i*i+2*A[2]**2*i**3)
    def __pow__(s,n):
        r=J(1)
        for _ in range(n): r=r*s
        return r
random.seed(1)
for _ in range(200):
    av,bv,cv=[Fr(random.randint(1,50),random.randint(1,50)) for _ in range(3)]
    x,y,z=av+bv+cv,bv+cv,cv; jy,jz=J(y,1,0),J(z,0,1); xx=x
    u=lambda s,t:(s**2-t**2)*(s**3-t**3)*t**2
    jx=J(x); G=(u(jx,jy)+u(jy,jz)-u(jx,jz))/((jx**2-jy**2)*(jx**2-jz**2)*(jy**2-jz**2))
    YY,YZ,ZZ=G.c[3],G.c[4],G.c[5]
    D={'YY':(x+y)**3*(x*x-z*z)*(y+z)**3,'ZZ':(x+y)*(x*x-z*z)**3*(y+z)**3,'det':(x+y)**4*(x*x-z*z)**4*(y+z)**4}
    val={'YY':-YY*D['YY'],'ZZ':-ZZ*D['ZZ'],'det':(YY*ZZ-YZ*YZ)*D['det']}
    for k in val:
        s=sum(Fr(int(co))*av**m[0]*bv**m[1]*cv**m[2] for m,co in P[k].terms()); assert s==val[k]
print('independent jet check at 200 random rational points: ok')
# Lemma M: int_{S^2} pi*Upsilon = 8*(I10/672)*J, J=int_0^{pi/4} tau cos2t (143 sin^2 2t-32) dt
def mono(p,q):  # int_0^{pi/4} cos^p sin^q, p+q odd, exact in Q(sqrt2)
    s=sp.Symbol('s'); h=sp.sqrt(2)/2
    if p%2: f=sp.expand((1-s**2)**((p-1)//2)*s**q); F=sp.integrate(f,s); return sp.expand(F.subs(s,h)-F.subs(s,0))
    f=sp.expand((1-s**2)**((q-1)//2)*s**p); F=sp.integrate(f,s); return sp.expand(F.subs(s,1)-F.subs(s,h))
C,S=sp.symbols('C S')
tau=(C**2-S**2)*(C**3-S**3)*S**2
integrand=sp.Poly(sp.expand(tau*(C**2-S**2)*(143*4*S**2*C**2-32*(C**2+S**2)**2)),C,S)
Jv=sp.nsimplify(sp.expand(sum(co*mono(m[0],m[1]) for m,co in integrand.terms())))
print('J =',Jv,'=',sp.N(Jv,20)); 
A_,B_=Jv.as_independent(sp.sqrt(2)); print('exact form:',sp.simplify(Jv))
assert Jv.is_positive or sp.N(Jv,30)>0
for k in P: print(k,'=',P[k].as_expr())
print('ALL ASSERTIONS HOLD')
