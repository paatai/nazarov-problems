# Curated by Paata Ivanisvili
# Symbolic check of the formulas used in Sections 3 and 4 of constructor_A2.md (exact, sympy).
from sympy import *
x,y,z,l,n,a1,a4,T,q=symbols('x y z l n a1 a4 T q'); r3=sqrt(3)
def dirs(al):
    th=[0]
    for j in range(1,len(al)): th.append(th[-1]+180-al[j])
    return th
def tr(e): return simplify(expand(expand_trig(e)))
def closed(al,s):
    th=dirs(al); return [simplify(sum(a*cos(pi*t/180) for a,t in zip(s,th))),simplify(sum(a*sin(pi*t/180) for a,t in zip(s,th)))]
def area(al,s):                               # area / (sqrt3/4)
    th=dirs(al); return simplify(expand(2/r3*sum(s[i]*s[j]*sin(pi*Rational(th[j]-th[i],180)) for i in range(len(s)) for j in range(i+1,len(s)))))
C30={30:I,60:-1,90:-I,120:1,150:I}
def eta(al):
    e=[Integer(1)]
    for j in range(1,len(al)): e.append(simplify(-e[-1]/C30[al[j]]))
    return e
def ell(al,s): return simplify(expand(sum(a*b for a,b in zip(eta(al),s))))
def show(name,al,s,A=None,L=None):
    c=closed(al,s); assert c==[0,0],(name,c)
    if A is not None: assert simplify(expand(area(al,s)-A))==0,(name,area(al,s))
    if L is not None: assert simplify(expand(ell(al,s)-L))==0,(name,ell(al,s))
    print(name,al,'closed; eta',eta(al) if all(t in C30 for t in al) else '-','ell',L,'A',A)
show('trapezoid',[60,90,90,120],[x+l/2,r3*l/2,x,l],(2*x+l/2)*l,3*l/2-I*r3*l/2)
show('trapezoid',[60,30,150,120],[x+2*l,r3*l,x,l],2*(x+l)*l,3*l+I*r3*l)
show('trapezoid',[60,150,30,120],[x,r3,x+1,1],2*x+1,I*r3)
show('60,60,90,150',[60,60,90,150],[2*x-y,x,r3*(x-y),y])
show('30,90,120,120',[30,90,120,120],[r3*z,x,z-x,z+x],z**2+2*x*z-x**2,r3*z-3*I*x)
show('30,120,90,120',[30,120,90,120],[x+r3*y,x,y,y+r3*x],x**2+y**2+2*r3*x*y,r3*(y-I*x))
c90=[T/2-q/(2*r3),T/(2*r3)+q/2,T/(2*r3)-q/2,T/2+q/(2*r3)]
show('cyclic 90',[60,90,120,90],c90,(T**2-q**2)/3,T-I*q)
c30=[T-q/r3,T/r3,T/r3-q,q/r3]; show('cyclic 30',[60,30,120,150],c30,(T**2-q**2)/3,T+I*q)
c150=[-q/r3,T/r3+q,T/r3,T+q/r3]; show('cyclic 150',[60,150,120,30],c150,(T**2-q**2)/3,T+I*q)
for nm,s in (('90',c90),('30',c30),('150',c150)):      # T = q = X/2 : ratios a/b and d/b
    u=[simplify(e.subs({T:1,q:1})) for e in s]; print('cyclic',nm,'modulo Y: a/b =',radsimp(u[0]/u[1]),' d/b =',radsimp(u[3]/u[1]))
D=lambda e,u,w:(lambda P:simplify(expand((P.coeff_monomial(u*w)/2)**2-P.coeff_monomial(u**2)*P.coeff_monomial(w**2))))(Poly(expand(e),u,w))
e1=(a4*x+a1*z/r3)**2-n*(z**2+2*x*z-x**2); assert simplify(D(e1,x,z)-n*(2*n+a4**2-a1**2/3-2*a1*a4/r3))==0
e2=3*n*(x**2+y**2+2*r3*x*y)-(a1*y+a4*x)**2; assert simplify(D(e2,x,y)-3*n*(6*n+a1**2+a4**2-2*r3*a1*a4))==0
e3=(a1*T+a4*q)**2-3*n*(T**2-q**2); assert simplify(D(e3,q,T)-3*n*(3*n+a4**2-a1**2))==0
print('discriminants of 4.6 and 4.9: correct')
p,v,w,X,Y,A1,A4=symbols('p v w X Y A1 A4')
assert expand(((p-v)*T+(p+v)*q)-(p*(T+q)-v*(T-q)))==0
s7=((2*A1+2*A4/r3)**2/(4*2*p)-Rational(1,2)); assert simplify(expand(s7-((3*A1**2+A4**2)/(6*p)-Rational(1,2)+r3*A1*A4/(3*p))))==0
s8=((2*A1-2*A4/r3)**2/(2*2*p)-1); assert simplify(expand(s8-((3*A1**2+A4**2)/(3*p)-1-2*r3*A1*A4/(3*p))))==0
print('x in 4.7 and 4.8: correct')
# pentagons (Section 2): closing equations
s3,s4,s5,bd,be,de,ec,dc,cd,ce,ea=symbols('s3 s4 s5 bd be de ec dc cd ce ea',positive=True)
show('P2',[60,90,120,150,120],[s4+(r3*s3+s5)/2,(r3*s5-s3)/2,s3,s4,s5]); show('P3',[60,90,150,120,120],[s4+(s3+s5)/2,r3*(s5-s3)/2,s3,s4,s5])
S,Co=sin(pi/12),cos(pi/12)
ca=2*bd+sqrt(2)*de+ec; show('P4 abdec',[30,90,135,165,120],[sqrt(2)/2*de+r3/2*(ec+ca),bd,de,ec,ca])
ca=2*be+2*Co*de+dc; show('P4 abedc',[30,90,165,135,120],[S*de+r3/2*(dc+ca),be,de,dc,ca])
da=2*be+2*Co*ec+2*S*cd; show('P4 abecd',[30,90,165,120,135],[S*ec+Co*cd+r3/2*da,be,ec,cd,da])
show('P4 abdce',[30,90,135,120,165],[sqrt(2)/2*dc+Co*ce+r3/2*ea,S*ce+ea/2-sqrt(2)/2*dc,dc,ce,ea])
# remark in 4.1: eight triangles for which sqrt(n A) is not a sum of at most n sides
import mpmath as mp
mp.mp.dps=40; near=[]
for m,al in ((10,(12,72,96)),(10,(60,48,72)),(10,(120,24,36)),(10,(120,12,48)),(14,(120,Rational(60,7),Rational(360,7))),(14,(120,Rational(120,7),Rational(300,7))),(14,(120,Rational(180,7),Rational(240,7))),(22,(120,Rational(300,11),Rational(360,11)))):
    assert sum(al)==180; s=[2*mp.sin(mp.pi*mp.mpf(Rational(t).p)/Rational(t).q/180) for t in al]; Lm=mp.sqrt(m*s[0]*s[1]*s[2]/mp.sqrt(3))
    d=min(abs(i*s[0]+j*s[1]+k*s[2]-Lm) for i in range(m+1) for j in range(m+1-i) for k in range(m+1-i-j)); near.append(d); print('n',m,'angles',al,'distance of L from the sums of at most n sides',mp.nstr(d,5))
assert min(near)>mp.mpf(10)**-8
print('all checks passed')
