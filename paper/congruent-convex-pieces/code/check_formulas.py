# Curated by Paata Ivanisvili
"""Symbolic check (sympy, exact) of the closed formulas used in Sections 4-9 of the paper.  None of it is needed for the proofs, which contain
the derivations or state formulas that can be verified by hand.

A k-gon with the angles (a_1,...,a_k) has the sides s_1,...,s_k (s_j joins the corners j and j+1); its directions are th_1 = 0,
th_{j+1} = th_j + 180 - a_{j+1}.  A(s) = area/(sqrt3/4).  For angles that are multiples of 30 degrees l(s) = sum of eta_j s_j with
eta_1 = 1, eta_{j+1} = -eta_j/c_{j+1}, c = i,-1,-i,1,i for the angles 30,60,90,120,150."""
from sympy import *
r3=sqrt(3); x,y,z,l,T,q,n,g,h,X,Y=symbols('x y z l T q n g h X Y'); th0=symbols('theta',positive=True)
def dirs(al):
    t=[0]
    for a in al[1:]: t.append(t[-1]+180-a)
    return t
deg=pi/180
def zero(e): return simplify(expand_trig(expand(e)))==0
C30={30:I,60:-1,90:-I,120:1,150:I}
def eta(al):
    e=[Integer(1)]
    for a in al[1:]: e.append(simplify(-e[-1]/C30[a]))
    return e
def show(name,al,s,A=None,L=None):
    t=dirs(al)
    for f in (cos,sin): assert zero(sum(a*f(b*deg) for a,b in zip(s,t))),(name,'not closed')
    if A is not None: assert zero(2/r3*sum(s[i]*s[j]*sin((t[j]-t[i])*deg) for i in range(len(s)) for j in range(i+1,len(s)))-A),(name,'area')
    if L is not None: assert zero(sum(a*b for a,b in zip(eta(al),s))-L),(name,'l')
    print('  %-22s %s  s = %s%s%s'%(name,tuple(al),s,'' if A is None else '  A = %s'%A,'' if L is None else '  eta = %s  l = %s'%(eta(al),L)))
print('Section 4: weights for the four sets {a, b, phi, 360-2 phi} (order a, b, phi, psi)')
def reps(al,t):
    out=[]
    def rec(j,rem,m):
        if j==len(al)-1:
            if rem%al[j]==0: out.append(tuple(m+[rem//al[j]]))
            return
        for c in range(rem//al[j]+1): rec(j+1,rem-c*al[j],m+[c])
    rec(0,t,[]); return out
for al,w in [((30,80,110,140),(3,-4,-1,2)),((30,66,96,168),(1,0,1,-2)),((30,72,102,156),(1,0,1,-2)),((20,72,92,176),(1,0,1,-2))]:
    c,hv,fu=reps(al,60),reps(al,180),reps(al,360); dot=lambda m: sum(a*b for a,b in zip(w,m))
    assert sum(w)==0 and all(dot(m)>0 for m in c) and all(dot(m)>=0 for m in hv+fu) and al[1]==al[2]-al[0] and al[3]==360-2*al[2]
    print('  ',al,'w =',w,' half types',hv,' full types',fu)
print('Section 5: pentagons')
s2,s3,s4,s5,p1,p2,p3,p4,p5=symbols('s2 s3 s4 s5 p1 p2 p3 p4 p5',positive=True); S,C=sin(pi/12),cos(pi/12)
show('(P2)',(60,90,120,150,120),(s4+(r3*s3+s5)/2,(r3*s5-s3)/2,s3,s4,s5)); show('(P3)',(60,90,150,120,120),(s4+(s3+s5)/2,r3*(s5-s3)/2,s3,s4,s5))
u,v,w=p3,p4,p5
show('a b c d e',(30,90,120,135,165),(r3/2*u+C*v+r3/2*w,w/2-u/2+S*v,u,v,w))                      # cd=u, de=v, ea=w ; bc from the sine equation
d=2*p2+u+2*S*v; show('a b c e d',(30,90,120,165,135),(r3/2*u+C*v+r3/2*d,p2,u,v,d))               # bc=p2, ce=u, ed=v
d=2*p2+sqrt(2)*u+v; show('a b d e c',(30,90,135,165,120),(sqrt(2)/2*u+r3/2*(v+d),p2,u,v,d))       # bd=p2, de=u, ec=v
d=2*p2+2*C*u+v; show('a b e d c',(30,90,165,135,120),(S*u+r3/2*(v+d),p2,u,v,d))                   # be=p2, ed=u, dc=v
d=2*p2+2*C*u+2*S*v; show('a b e c d',(30,90,165,120,135),(S*u+C*v+r3/2*d,p2,u,v,d))               # be=p2, ec=u, cd=v
show('a b d c e',(30,90,135,120,165),(sqrt(2)/2*u+C*v+r3/2*w,S*v+w/2-sqrt(2)/2*u,u,v,w))           # dc=u, ce=v, ea=w
print('Section 6')
show('60,150,30,120',(60,150,30,120),(x,r3,x+1,1),2*x+1,I*r3); show('60,60,90,150',(60,60,90,150),(2*x-y,x,r3*(x-y),y))
a4=(s2*sin(40*deg)+s3*sin(20*deg))/sin(60*deg); al=(60,40,160,100); s=(s2*cos(40*deg)+s3*cos(20*deg)+a4/2,s2,s3,a4); t=dirs(al)
assert all(abs(N(sum(a.subs({s2:Rational(7,5),s3:Rational(3,11)})*f(b*deg) if a not in (s2,s3) else {s2:Rational(7,5),s3:Rational(3,11)}[a]*f(b*deg) for a,b in zip(s,t)),60))<1e-50 for f in (cos,sin))
print('   (60, 40, 160, 100): closing equations checked with 60 digits;  constants',N(cos(40*deg)+sin(40*deg)/(2*sin(60*deg)),6),N(cos(20*deg)+sin(20*deg)/(2*sin(60*deg)),6))
print('Section 8: sides of (60,theta,120,180-theta) through X = a+d+b-c, Y = a+d-b+c')
tt=tan(th0/2); al,be=(1+1/(r3*tt))/2,(1-tt/r3)/2; sd=((al*Y+be*X)/2,((1-be)*X+(al-1)*Y)/2,(al*Y-be*X)/2,((1-be)*X-(al-1)*Y)/2)
u1=[0,pi-th0,pi-th0+pi/3,4*pi/3]
for f in (cos,sin): assert simplify(expand_trig(expand(sum(a*f(b) for a,b in zip(sd,u1)))).rewrite(tan))==0 or simplify(sum(a*f(b) for a,b in zip(sd,u1)).subs(th0,Rational(6,7)).evalf(50))<1e-40
assert simplify(sd[0]+sd[3]-(X+Y)/2)==0 and simplify(sd[1]-sd[2]-(X-Y)/2)==0 and simplify(expand(3*(sd[0]*sd[3]+sd[1]*sd[2])-X*Y).subs(th0,Rational(6,7)).evalf(50))<1e-40
sig=symbols('sigma'); pol=Poly(sig**3+9*sig**2-9*sig-9,sig); assert pol.is_irreducible and abs(N(pol.eval(r3*tan(40*deg)),50))<1e-40
for name,al0,t0 in (('90',(60,90,120,90),90),('30',(60,30,120,150),30),('150',(60,150,120,30),150)):
    s=[radsimp(simplify(e.subs(th0,t0*deg).subs({X:T+q,Y:T-q}))) for e in sd]; show('theta = '+name,al0,tuple(s),(T**2-q**2)/3,T-I*q if name=='90' else T+I*q)
    A0,B0=radsimp(simplify(al.subs(th0,t0*deg))),radsimp(simplify(be.subs(th0,t0*deg))); print('      alpha =',A0,' beta =',B0,' beta/(1-beta) =',radsimp(simplify(B0/(1-B0))),' (1-alpha)/(1-beta) =',radsimp(simplify((1-A0)/(1-B0))))
show('60,60,120,120',(60,60,120,120),(x+l,l,x,l),l*(2*x+l),3*l)
print('Section 9')
show('60,90,90,120',(60,90,90,120),(x+1,r3,x,2),4*x+2,3-I*r3); show('60,30,150,120',(60,30,150,120),(x+2,r3,x,1),2*x+2,3+I*r3)
show('30,90,120,120',(30,90,120,120),(r3*z,x,z-x,z+x),z**2+2*x*z-x**2,r3*z-3*I*x); show('30,120,90,120',(30,120,90,120),(x+r3*y,x,y,y+r3*x),x**2+y**2+2*r3*x*y,r3*(y-I*x))
D=lambda e,a,b:(lambda P:expand((P.coeff_monomial(a*b)/2)**2-P.coeff_monomial(a**2)*P.coeff_monomial(b**2)))(Poly(expand(e),a,b))
assert simplify(D((h*x+g*z/r3)**2-n*(z**2+2*x*z-x**2),x,z)-n*(2*n+h**2-g**2/3-2*g*h/r3))==0
assert simplify(D(3*n*(x**2+y**2+2*r3*x*y)-(g*y+h*x)**2,x,y)-3*n*(6*n+g**2+h**2-2*r3*g*h))==0
p=symbols('p'); assert simplify(expand(((g+h/r3)**2/(2*p)-2)/4-((3*g**2+h**2)/(24*p)-Rational(1,2)+r3*g*h/(12*p))))==0 and simplify(expand((g-h/r3)**2/(4*p)-1-((3*g**2+h**2)/(12*p)-1-r3*g*h/(6*p))))==0
print('   discriminants and the values of x: correct'); print('all checks passed')
