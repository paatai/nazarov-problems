# Curated by Paata Ivanisvili
# Lemmas 13.1-13.3 for n = 3 with a curved metric h: phase and amplitudes degree by degree, exact arithmetic
import sympy as sp
X=sp.symbols('X1:4') # X1 along v, X2 along e, X3 along m3
b=sp.Rational(3,5); I=sp.I
P=[I,b,0]
Lx=5
t=sp.symbols('t')
def deg(p,m):
    p=sp.Poly(sp.expand(p),*X); return sum(c*sp.prod([x**k for x,k in zip(X,mon)]) for mon,c in p.terms() if sum(mon)==m)
def trunc(p,m):
    p=sp.Poly(sp.expand(p),*X); return sum(c*sp.prod([x**k for x,k in zip(X,mon)]) for mon,c in p.terms() if sum(mon)<=m)
def Rinv(q,m): # right inverse of P.d on degree m polynomials: P.d = i(d1 - i b d2)
    if q==0: return 0
    In=lambda f: sp.integrate(sp.expand(f),(X[0],0,X[0])); N=lambda f: sp.expand(-I*b*sp.diff(In(f),X[1]))
    s=0;c=sp.expand(-I*q)
    for j in range(m+1): s+=c; c=sp.expand(-N(c))
    assert c==0
    return sp.expand(In(s))
# metric h^{ij}=delta+quadratic, det h computed to needed order
q1=X[0]*X[1]/7+X[2]**2/5; q2=X[1]**2/3-X[0]*X[2]/4; q3=X[0]**2/6
hi=sp.Matrix([[1+q1,q3/2,0],[q3/2,1+q2,q1/3],[0,q1/3,1-q3]])
hdet=sp.series(sp.expand((1/hi.det()).subs({x:t*x for x in X},simultaneous=True)),t,0,Lx+2).removeO().subs(t,1)
sq=sp.series(sp.sqrt(hdet.subs({x:t*x for x in X},simultaneous=True)),t,0,Lx+2).removeO().subs(t,1)
isq=sp.series(1/sp.sqrt(hdet.subs({x:t*x for x in X},simultaneous=True)),t,0,Lx+2).removeO().subs(t,1)
grad=lambda f:[sp.diff(f,x) for x in X]
def lap(f): 
    g=grad(f); F=[sum(hi[i,j]*g[j] for j in range(3)) for i in range(3)]
    return trunc(isq*sum(sp.diff(sp.expand(sq*F[i]),X[i]) for i in range(3)),Lx)
dot=lambda f,g: sum(hi[i,j]*sp.diff(f,X[i])*sp.diff(g,X[j]) for i in range(3) for j in range(3))
# Lemma 13.1
Th=sp.Matrix([[sp.Rational(1,2),sp.Rational(1,3),-sp.Rational(1,4)],[sp.Rational(1,3),-sp.Rational(1,2),sp.Rational(1,5)],[-sp.Rational(1,4),sp.Rational(1,5),-1]])
mu=b**2*Th[1,1]+Th[0,0]; th=mu/(1+b**2); G=Th-th*sp.eye(3)
E=sp.zeros(3); Ev=b*G[:,1]; Ee=-G[:,0]/b
for i in range(3): E[i,0]=E[0,i]=Ev[i]; E[i,1]=E[1,i]=Ee[i]
E[0,1]=E[1,0]=Ev[1]
print('compatibility',sp.simplify(Ev[1]-Ee[0]),' mu',mu); Q=G+I*E
print('Q P =',list(sp.simplify(Q*sp.Matrix(P))))
S=sum(P[i]*X[i] for i in range(3))+sp.Rational(1,2)*sum(Q[i,j]*X[i]*X[j] for i in range(3) for j in range(3))
for m in range(2,Lx):
    K=trunc(dot(S,S)+1-b**2,m); S=sp.expand(S+Rinv(-deg(K,m)/2,m))
K=trunc(dot(S,S)+1-b**2,Lx-1); print('K vanishes to order L:',sp.simplify(K))
LS=lap(S)
def solve(rhs,a0,a1):
    a=a0+a1
    T=lambda a: 2*dot(S,a)+LS*a
    for m in range(0,Lx):
        d=deg(trunc(T(a)+rhs,m),m)
        a=sp.expand(a+Rinv(-d/2,m))
    return a,sp.simplify(trunc(T(a)+rhs,Lx-1))
for name,(a0,a1) in {'z1':(1,0),'z2':(0,X[1]+I*b*X[0]),'z3':(0,X[2])}.items():
    a,res=solve(0,a0,a1); a_1,res1=solve(lap(a),0,0)
    print(name,'residuals',res,res1,' value/grad at 0:',a.subs({x:0 for x in X}) if a!=1 else 1,[sp.nsimplify(sp.diff(a,x).subs({y:0 for y in X})) for x in X],' a_1(0)=',sp.expand(a_1).subs({x:0 for x in X}))
