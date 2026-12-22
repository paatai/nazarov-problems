# Curated by Paata Ivanisvili
"""Exact check (sympy) of the closed formulas used in the text for tiles whose angles are multiples of 30 degrees, and of the
identities for the angles (60,t,120,180-t).  For a polygon with angles al = (a_1,...,a_k) the side s_j joins the corners j and j+1,
its direction is th_j, th_1 = 0, th_{j+1} = th_j + 180 - a_{j+1}.  chi(u) = u^3.  Area is measured in units sqrt(3)/4."""
import sympy as sp
R3=sp.sqrt(3); x,y,w,l,m,g,h,mu,a,b,c=sp.symbols('x y w l m g h mu a b c',real=True)
def data(al,s):
    k=len(al); th=[0]
    for j in range(1,k): th.append(th[-1]+180-al[j])
    d=[sp.pi*t/180 for t in th]
    clos=[sp.simplify(sum(s[j]*sp.cos(d[j]) for j in range(k))),sp.simplify(sum(s[j]*sp.sin(d[j]) for j in range(k)))]
    ell=sp.expand(sum(s[j]*sp.expand_complex(sp.exp(3*sp.I*d[j])) for j in range(k)))
    A=sp.expand(sp.simplify(sum(s[i]*s[j]*sp.sin(d[j]-d[i]) for i in range(k) for j in range(i+1,k))/2*4/R3))
    return clos,sp.simplify(sp.re(ell)),sp.simplify(sp.im(ell)),A
def show(name,al,s,ell=None,A=None):
    c0,re,im,Ar=data(al,s)
    ok=(c0==[0,0]) and (ell is None or (sp.simplify(re-ell[0])==0 and sp.simplify(im-ell[1])==0)) and (A is None or sp.simplify(Ar-A)==0)
    print('%-28s %-26s closed:%s  l = (%s) + i(%s)   area = %s   %s'%(name,al,c0==[0,0],re,im,sp.factor(Ar),'OK' if ok else 'MISMATCH'))
    assert ok
show('right trapezoid',(60,90,90,120),(x+l/2,R3*l/2,x,l),(sp.Rational(3,2)*l,-R3*l/2))
show('trapezoid 60,30',(60,30,150,120),(x+2*l,R3*l,x,l),(3*l,R3*l))
show('trapezoid 120,30',(60,150,30,120),(x,R3*l,x+l,l),(0,R3*l),(2*x+l)*l)
show('kite type',(60,90,120,90),(R3*x-y,x+R3*y,x-R3*y,R3*x+y),(2*R3*x,-2*R3*y),4*(x**2-y**2))
show('30 opposite 150',(60,30,120,150),(R3*x-y,x,x-R3*y,y),(R3*x,R3*y),x**2-y**2)
show('30,90,120,120',(30,90,120,120),(R3*(x+y),x,y,2*x+y),(R3*(x+y),-3*x))
show('  with x+y=sqrt3 r x',(30,90,120,120),(3*g,h,R3*g-h,R3*g+h),(3*g,-3*h),3*g**2-h**2+2*R3*g*h)
show('30,120,90,120',(30,120,90,120),(x+R3*y,x,y,y+R3*x),(R3*y,-R3*x),x**2+y**2+2*R3*x*y)
show('60,60,90,150',(60,60,90,150),(x+R3*w,x,3*w,x-R3*w),(3*x,-3*w),x**2-3*w**2+2*R3*x*w)
show('60,90,60,150',(60,90,60,150),(g,h,R3*g-h,R3*h-g),(R3*h,-R3*g),2*R3*g*h-g**2-h**2)
show('pentagon 60,90,120,150,120',(60,90,120,150,120),((1+mu)*(R3*g+h),g-R3*h,g+R3*h,mu*(R3*g+h),R3*g-h),(2*R3*g,2*R3*h),2*mu*(3*g**2-h**2)+4*(g**2-h**2))
show('pentagon 60,90,150,120,120',(60,90,150,120,120),((c+1)*(a-R3*b),3*b,a-R3*b,c*a-(c+1)*R3*b,a+R3*b),(3*a,-3*b),(2*c+1)*a**2-(6*c+9)*b**2)
show('pentagon 120,60,60,150,150',(120,60,60,150,150),(x,y,x-w,R3*w,y-x-w),(3*x,R3*w),x*(2*y-x)-w**2)
# general solutions of the closure equations have the right dimension: check that the parametrisations are complete
# (60,t,120,180-t): (a+c) sin(30-t/2) = (b-d) sin(30+t/2) and 3(ad+bc) = (a+d)^2-(b-c)^2 , area = ad+bc
t=sp.symbols('t',real=True); A_,B_,C_,D_=sp.symbols('A B C D',real=True)
z=sp.pi/6; th=[0,sp.pi-t,sp.pi-t+sp.pi/3,4*sp.pi/3]; s=[A_,B_,C_,D_]
re=sum(s[j]*sp.cos(th[j]) for j in range(4)); im=sum(s[j]*sp.sin(th[j]) for j in range(4)); f=t/2-z
e1=sp.expand_trig(sp.expand(sp.sin(f)*re+sp.cos(f)*im))
print('closure times e^{i(t/2-30)}, imaginary part + (a+c) sin(30-t/2) - (b-d) sin(30+t/2) =',sp.simplify(sp.expand_trig(e1+(A_+C_)*sp.sin(z-t/2)-(B_-D_)*sp.sin(z+t/2))))
ar=sp.simplify(sp.expand_trig((A_*D_*sp.sin(sp.pi/3)+B_*C_*sp.sin(2*sp.pi/3))/2*4/R3)); print('area =',ar)
bd=sp.expand((A_+D_)**2-(B_-C_)**2-3*(A_*D_+B_*C_)); print('(a+d)^2-(b-c)^2-3(ad+bc) = ',bd,' = |BD|^2 - |BD|^2 = 0 by the law of cosines')
# general (60,t,120,180-t): sides through f = a+d-(b-c), q = a+d+(b-c), T = sqrt3 tan(t/2)
f,q,T=sp.symbols('f q T',real=True)
side=[(f/T+f+q-q*T/3)/4,(f/T-f+q+q*T/3)/4,(f/T+f-q+q*T/3)/4,(-f/T+f+q+q*T/3)/4]
assert sp.simplify(side[0]+side[3]-side[1]+side[2]-f)==0 and sp.simplify(side[0]+side[3]+side[1]-side[2]-q)==0
sub=[x.subs(T,R3*sp.tan(t/2)) for x in side]
r1=sp.simplify(sp.expand_trig(sp.expand(sum(sub[j]*sp.cos(th[j]) for j in range(4)))).rewrite(sp.exp)); r2=sp.simplify(sp.expand_trig(sp.expand(sum(sub[j]*sp.sin(th[j]) for j in range(4)))).rewrite(sp.exp))
print('sides (60,t,120,180-t) through f, q, sqrt3 tan(t/2): closure',r1,r2); assert r1==0 and r2==0
X=sp.symbols('X'); pol=sp.Poly(X**3+9*X**2-9*X-9,X); print('sqrt3 tan 40:',pol.as_expr(),'irreducible:',pol.is_irreducible,' value',sp.N(pol.eval(R3*sp.tan(2*sp.pi/9)),30)); assert pol.is_irreducible
assert sp.simplify(sp.expand_trig(sp.tan(3*x))-(3*sp.tan(x)-sp.tan(x)**3)/(1-3*sp.tan(x)**2))==0   # tan 120 = -sqrt3 gives the polynomial
xj,yj=sp.symbols('xj yj'); dv=[y,-x,x,y]          # relation vector for f = x-y, q = x+y
print('relation y a - x b + x c + y d =',sp.simplify(sum(dv[j]*side[j].subs({f:x-y,q:x+y}) for j in range(4))))
# pentagon 60,90,120,150,120: closing defect of the vector of sqrt3-parts
v=[(1+mu)*g,-h,h,mu*g,g]; d5=[0,sp.pi/2,5*sp.pi/6,sp.pi,4*sp.pi/3]
print('defect - e^{-i60}(g-ih) =',sp.simplify(sp.expand_complex(sum(v[j]*sp.exp(sp.I*d5[j]) for j in range(5))-sp.exp(-sp.I*sp.pi/3)*(g-sp.I*h))))
