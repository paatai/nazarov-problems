# Curated by Paata Ivanisvili
# Independent checks for the paper audit (evidence only; no proof in the paper depends on a computation).
import random, itertools, math
from fractions import Fraction as Q
import sympy as sp, numpy as np
random.seed(5)
dot=lambda a,b:sum(x*y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
def K(x,n):                                                   # exact only if |x|^{n+1} is rational: n odd
    r2=dot(x,x); return tuple(t/r2**((n+1)//2) for t in x)
# 1. (2.2): I_{E'}(phi)=I_E(phi)+int_{E'-E} g_phi, exact, discrete measures; (1.2) does not depend on N
ok=True
for d,n in ((2,1),(3,1),(4,3),(5,3)):
    P=[tuple(Q(random.randint(-9,9),random.randint(1,5)) for _ in range(d)) for _ in range(14)]; P=list(dict.fromkeys(P)); m=[Q(random.randint(1,9),4) for _ in P]
    S=range(4); E=range(8); E1=range(11); f=[Q(random.randint(-5,5)) if i in S else Q(0) for i in range(len(P))]
    f[0]-=sum(f[i]*m[i] for i in S)/m[0]                         # int f dmu = 0
    I=lambda A:[sum(K(sub(P[i],P[j]),n)[k]*(f[j]-f[i])*m[i]*m[j] for i in A for j in A if i!=j)/2 for k in range(d)]
    g=lambda i:[sum(K(sub(P[i],P[j]),n)[k]*f[j]*m[j] for j in S if j!=i) for k in range(d)]
    ok&=all(I(E1)[k]==I(E)[k]+sum(g(i)[k]*m[i] for i in E1 if i not in E) for k in range(d))
print('1. (2.2) exact:',ok)
# 2. algebra of Lemma 3.3 and of (3.6)
p=sp.symbols('p1:4'); q=sp.symbols('q1:4'); s,t=sp.symbols('s t'); D=lambda a,b:sum(x*y for x,y in zip(a,b))
print('2. Lemma 3.3:',sp.expand(D([a-b for a,b in zip(p,q)],[s**2*a-t**2*b for a,b in zip(p,q)])-(D([s*a-t*b for a,b in zip(p,q)],[s*a-t*b for a,b in zip(p,q)])-(s-t)**2*D(p,q)))==0)
# 3. div T[u]=2 Lap(u) grad u; the identity in the uniqueness proof; the trace identity in Section 7
x=sp.symbols('x1:4'); L=sp.symbols('l1:4'); u=sp.Function('u')(*x); g=[sp.diff(u,a) for a in x]; lap=sum(sp.diff(u,a,2) for a in x); n2=D(g,g)
T=[[2*g[i]*g[j]-(n2 if i==j else 0) for j in range(3)] for i in range(3)]
a=all(sp.simplify(sum(sp.diff(T[i][j],x[j]) for j in range(3))-2*lap*g[i])==0 for i in range(3))
b=all(sp.simplify(sum(sp.diff(g[i]*L[j]+L[i]*g[j]-(D(g,L) if i==j else 0),x[j]) for j in range(3))-lap*L[i])==0 for i in range(3))
e=sp.Function('e'); r=sp.sqrt(D(x,x)); X=[e(r)*a for a in x]; E1=sp.Derivative
TX=sum(T[i][j]*sp.diff(X[i],x[j]) for i in range(3) for j in range(3)); rad=D(g,x)/r; eta1=sp.diff(e(sp.Symbol('R',positive=True)),sp.Symbol('R',positive=True)).subs(sp.Symbol('R',positive=True),r)
num={**{x[i]:v for i,v in enumerate((.3,-.7,1.1))}}; test=lambda ex:sp.N(ex.subs(u,sp.sin(x[0]*x[1])+x[2]**3*x[0]).doit().subs(e,sp.Lambda(sp.Symbol('w'),sp.exp(-sp.Symbol('w')**2))).doit().subs(num))
print('3. div T:',a,' uniqueness identity:',b,' T:DX in Section 7:',abs(test(TX)-test((2-3)*e(r)*n2)-sp.N((r*sp.exp(-r**2)*(-2*r)).subs(num))*test(2*rad**2-n2))<1e-9)
# 4. Section 8.2: |Re z^{3/2}|: (u_1-i u_2)^2=(9/4)z; zero set at 120 degrees; |x1 x2|: holomorphic as well
z=sp.symbols('z'); f=lambda F:sp.simplify(sp.diff(F,z)**2)                        # u=Re F => u_1-i u_2=F'
print('4. squares of F\':',f(z**sp.Rational(3,2)),f(-sp.I*z**2/2),'  zero rays (degrees):',[round(math.degrees(math.pi/3+2*math.pi*k/3)) for k in range(3)])
# 5. Lemma 5.1(d),(g): constants; int (z.e)^+ Lap chi = int_{e^perp} chi for radial chi
al=max(abs(math.sin(v)/ (math.cos(v))) for v in np.linspace(0,2*math.asin(1/40),50)); print('5. |q\'-y|/t <=',round(math.sqrt(1+al*al),5),'(claimed 1.1);  |y\'|/delta_1 <=',round((math.sqrt(1+1/81)/20)+1.1/40+.01/40,4),'(claimed <0.1);  Lipschitz const of g <=',round(.1/math.sqrt(1-.01),4),'(claimed 1/9)')
for d in (2,3):
    R=np.linspace(0,1,200001)[1:-1]; h=R[1]-R[0]; c=lambda w:np.exp(-1/(1-w*w)); c1=np.gradient(c(R),h); c2=np.gradient(c1,h); sph={2:2.,3:math.pi}[d]
    print('   flux, d=%d: %.5f %.5f'%(d,np.sum((c2+(d-1)*c1/R)*R**d)*h*sph,np.sum(c(R)*R**(d-2))*h*{2:2.,3:2*math.pi}[d]))
# 6. dimension one (optional addition): curvature identity, the decomposition of J, total curvature of a line
A=sp.symbols('a1:4'); B=sp.symbols('b1:4'); Ks=lambda v:[w/D(v,v) for w in v]; AB=[a-b for a,b in zip(A,B)]; BA=[-w for w in AB]
lhs=D(Ks(A),Ks(B))+D(Ks(AB),Ks(A))+D(Ks(BA),Ks(B)); print('6. K(x).K(y)+K(x-y).K(x)+K(y-x).K(y) = c^2/2:',sp.simplify(lhs-2*(D(A,A)*D(B,B)-D(A,B)**2)/(D(A,A)*D(B,B)*D(AB,AB)))==0)
N=40.; pts=np.random.default_rng(1).normal(size=(300,3))*12; pts=pts[np.linalg.norm(pts,axis=1)>1]; pts=pts[np.linalg.norm(pts,axis=1)<N]; w=np.random.default_rng(2).random(len(pts))
rr=np.linalg.norm(pts,axis=1); eta=np.clip(2-4*rr/N,0,1); KK=pts/rr[:,None]**2; X=eta[:,None]*KK; df=pts[:,None]-pts[None]; d2=(df**2).sum(-1); np.fill_diagonal(d2,1); Kd=df/d2[...,None]; W=w[:,None]*w[None]; np.fill_diagonal(W,0)
c2=4*(rr[:,None]**2*rr[None]**2-(pts@pts.T)**2)/(rr[:,None]**2*rr[None]**2*d2); m=np.minimum(eta[:,None],eta[None])
J=.5*(W*(Kd*(X[:,None]-X[None])).sum(-1)).sum(); rhs=.25*(W*m*c2).sum()-.5*(W*m*(KK@KK.T)).sum()+(W*np.clip(eta[:,None]-eta[None],0,None)*(Kd*KK[:,None]).sum(-1)).sum(); print('   decomposition of J on a random discrete measure: %.10f %.10f'%(J,rhs))
for N in (50,200,800):
    h=.05; t_=np.arange(-N,N,h)+h/2; r2=t_**2+1; e_=np.clip(2-4*np.sqrt(r2)/N,0,1); X1=e_*t_/r2; J=0.; C=0.
    for i in range(0,len(t_),1):
        dt=t_[i]-t_; dt[i]=1.; v=(X1[i]-X1)/dt; v[i]=0.; J+=.5*v.sum()*h*h; C+=(np.minimum(e_[i],e_)*4/(r2[i]*r2)).sum()*h*h
    print('   line at distance 1 from 0 in R^3, N=%4d: J=%.4f (limit pi^2/2=%.4f),  int m c^2=%.4f (limit 4 pi^2=%.4f)'%(N,J,math.pi**2/2,C,4*math.pi**2))
