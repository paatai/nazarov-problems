# Curated by Paata Ivanisvili
"""Checks of the closed formulas of Part III: (a) symbolic check of the formula (3.13) for u; (b) 30-digit checks."""
import sympy as S
x,p,q,B=S.symbols('x p q B',real=True)          # arc [-p,q]
G=S.Function('G')                                # G'(x)=1/cos x, G odd
kap=lambda y:y+B*S.tan(y); k=lambda y:y*S.sin(y)+S.cos(y)
# primitives (each is verified by differentiation)
P0=S.sin(x); P1=k(x)-B*S.cos(x)
P2=x**2*S.sin(x)+2*x*S.cos(x)-2*S.sin(x)+2*B*(S.sin(x)-x*S.cos(x))+B**2*(G(x)-S.sin(x))
P3=k(x)*kap(x)-(x**2*S.sin(x)+2*x*S.cos(x)-2*S.sin(x))-B*(S.sin(x)-x*S.cos(x))
def D(f): return S.diff(f,x).subs(S.Derivative(G(x),x),1/S.cos(x))
print('primitives:',S.simplify(D(P1)-kap(x)*S.cos(x)),S.simplify(D(P2)-kap(x)**2*S.cos(x)),S.simplify(D(P3)-k(x)*S.diff(kap(x),x)))
br=lambda P:P.subs(x,q)-P.subs(x,-p).subs(G(-p),-G(p))
k1,k2=kap(-p),kap(q)
u=((k1+k2)*br(P1)-br(P2)-k1*k2*br(P0))/2-br(P3)
l=p+q+B*(S.tan(p)+S.tan(q)); w1,w2=B/S.cos(p),B/S.cos(q); h=B*(G(p)+G(q)); s1,s2,c1,c2=S.sin(p),S.sin(q),S.cos(p),S.cos(q)
uc=-(s1+s2)-(w1**2*s1+w2**2*s2+B*h)/2+p*c1+q*c2-w1*p-w2*q-(c1+c2-w1-w2)*l/2
# rational form: sin, cos as variables with s^2=1-c^2
A1,A2,C1,C2,g1,g2=S.symbols('A1 A2 C1 C2 g1 g2')
def rat(e):
    e=e.rewrite(S.tan) if False else e
    e=e.subs({S.tan(p):A1/C1,S.tan(q):A2/C2,S.sin(p):A1,S.sin(q):A2,S.cos(p):C1,S.cos(q):C2,G(p):g1,G(q):g2})
    return e
d=S.together(rat(S.expand(u))-rat(uc)); n=S.expand(S.numer(d))
n=S.rem(S.Poly(n,A1),S.Poly(A1**2+C1**2-1,A1)).as_expr(); n=S.rem(S.Poly(S.expand(n),A2),S.Poly(A2**2+C2**2-1,A2)).as_expr()
print('u - closed formula =',S.expand(n))
from mpmath import mp, mpf, quad, sin, cos, tan, log, pi, diff, findroot, nstr
mp.dps=30
g=lambda y:log((1+sin(y))/cos(y)); kk=lambda y:y*sin(y)+cos(y)
def uq(f1,f2,B):
    ka=lambda y:y+B*tan(y)
    return quad(lambda y:(ka(y)+ka(f1))*(ka(f2)-ka(y))*cos(y),[-f1,0,f2])/2-quad(lambda y:kk(y)*(1+B/cos(y)**2),[-f1,0,f2])
def ucl(f1,f2,B):
    l=f1+f2+B*(tan(f1)+tan(f2)); s1,s2,c1,c2=sin(f1),sin(f2),cos(f1),cos(f2); w1,w2=B/c1,B/c2; h=B*(g(f1)+g(f2))
    return -(s1+s2)-(w1**2*s1+w2**2*s2+B*h)/2+f1*c1+f2*c2-w1*f1-w2*f2-(c1+c2-w1-w2)*l/2
print('u by quadrature:',[nstr(uq(*map(mpf,t))-ucl(*map(mpf,t)),3) for t in ((.7,1.2,.3),(-.4,.9,1.3),(1.1,1.3,.05))])
def fam(f):
    s,c=sin(f),cos(f); B=(pi-f-s)/(g(f)+s/c); return B,2*s+2*B*g(f),2*B*(g(f)-s)+B*B*(s/c**2-g(f)),(1+c)*(1-B/c)
for f in (mpf('.5'),mpf('1.0'),mpf('1.4')):
    B_,a,j,p_=fam(f); print('j=u+a:',nstr(ucl(f,f,B_)+a-j,3),' j\'=p a\':',nstr(diff(lambda y:fam(y)[2],f)-p_*diff(lambda y:fam(y)[1],f),3),' perimeter:',nstr(2*f+2*B_*tan(f)+a-2*pi,3))
# Lemma III.6 and the second derivative of l1(1-cos om) (III.8), by finite differences along the ellipse motion
def curve(t,l1,p1,l2,p2):
    X=l1*cos(p1)+l2*cos(p2); Y=l1*sin(p1)+l2*sin(p2); T=tan((p2-p1)/2)
    r=findroot(lambda x_,y_:((l1+t)*cos(x_)+(l2-t)*cos(y_)-X,(l1+t)*sin(x_)+(l2-t)*sin(y_)-Y),(p1+t*T/l1,p2+t*T/l2)); return r[0],r[1]
for t4 in ((1.3,-.7,2.2,.6),(.9,-1.2,1.8,.1),(2.0,-1.4,2.1,1.3)):
    l1,p1,l2,p2=map(mpf,t4); e=mpf('1e-6'); de=p2-p1; s=l1+l2; pb=(p1+p2)/2; sg=de-sin(de); T=tan(de/2); om=1-pi/2-p1
    J=lambda t:(lambda r:(l1+t)*kk(r[0])+(l2-t)*kk(r[1])-(l1+t)*(l2-t)*(sin(r[1])-sin(r[0]))/2)(curve(t,l1,p1,l2,p2))
    f=lambda t:(l1+t)*(1-cos(1-pi/2-curve(t,l1,p1,l2,p2)[0]))
    fac=4*l1*l2*cos(de/2)/T; dd=lambda F:(F(e)-2*F(0)+F(-e))/e**2*fac
    print('III.6:',nstr(dd(J)-(cos(pb)*s*(s-2*sg)+sin(pb)*(l1-l2)*T*(s-2*sg-4*sin(de))),3),' III.8:',nstr(dd(f)-(4*l2*sin(de/2)*cos(om)-2*sin(om)*(l1+l2*cos(de))/cos(de/2)),3))
