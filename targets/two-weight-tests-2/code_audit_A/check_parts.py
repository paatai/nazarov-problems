# Curated by Paata Ivanisvili
# Exact and numerical checks of single steps of constructor_A.md (evidence only).
import random, math, itertools
from fractions import Fraction as F
random.seed(4)
# (1) Lemma 5: decomposition of 1_Q with half-open intervals, exact; every x in X_xi with |x|_inf <= h/4 lies in all cubes; support of E.
def ivs(xi,l,h):
    if xi==1: return [(1,-l/2,h-l/2),(-1,l/2,h+l/2)]
    if xi==-1: return [(1,l/2-h,l/2),(-1,-h-l/2,-l/2)]
    return [(1,-l/2,h-l/2),(1,l/2-h,l/2),(-1,-h/2,h/2)]
bad=0; cnt=0
for h in (F(4),F(5),F(8),F(64)):
    l=F(1); pts=[F(a,8) for a in range(-8*int(h)-16,8*int(h)+17)]
    for xi in (1,0,-1):
        I=ivs(xi,l,h)
        for t in pts:
            u=sum(s for s,a,b in I if a<t<=b); q=int(-l/2<t<=l/2); e=u-q; cnt+=1
            if e and not (h/2<=abs(t)<=h+l/2 and abs(e)<=1): bad+=1
            if abs(t)<=h/4 and ((xi==1 and t>l/2) or (xi==-1 and t<=-l/2) or (xi==0 and -l/2<t<=l/2)):
                if not all(a<t<=b for s,a,b in I): bad+=1
        if any(b-a!=h for s,a,b in I) or any(a<-2*h or b>2*h for s,a,b in I): bad+=1
print('(1) Lemma 5, one coordinate, exact:',cnt,'points, violations',bad)
# (2) Lemma 1, Step 4: generic h, all v (n <= 3, zero set Z), corners of the cubes, exact
bad=0; cnt=0
for n in (1,2,3):
    for _ in range(3000):
        Z=[i for i in range(n) if random.random()<0.3]
        W=[i for i in range(n) if i not in Z]
        if not W: continue
        v=[F(random.randint(1,40),40) if i in W else F(0) for i in range(n)]
        if random.random()<0.3: v[random.choice(W)]=F(1)
        vmax=max(v[i] for i in W); vmin=min(v[i] for i in W)
        h=vmax+(1+vmin-vmax)*F(random.randint(1,10**6-1),10**6)
        if any(h*len(I)==2*sum(v[i] for i in I) for r in range(1,len(W)+1) for I in itertools.combinations(W,r)): continue
        cnt+=1
        if not (all(-1<v[i]-h<0<v[i]<=1 for i in W) and h<2): bad+=1
        rho0=sum(x*x for x in v)
        for r in range(1,len(W)+1):
            for I in itertools.combinations(W,r):
                rho=sum((h-v[i])**2 if i in I else v[i]**2 for i in W)
                if rho-rho0!=h*(h*len(I)-2*sum(v[i] for i in I)) or rho==rho0: bad+=1
print('(2) Lemma 1, Step 4, exact:',cnt,'cases, violations',bad)
# (3) the remark after Lemma 1: f(u,v) has the integral 0 over every square that contains 0 (phi odd, here phi = 0 near 0)
def bump(t): return math.exp(-1/(1-t*t)) if abs(t)<1 else 0.0
def phi(t): return bump((t-1.2)/0.4)-bump((t+1.2)/0.4)
def f(u,v): return phi(u-v)*((u>0 and v>0)-(u<0 and v<0))+phi(u+v)*((u<0<v)-(v<0<u))
mx=0; mass=0
for _ in range(12):
    p,q=random.uniform(0.2,2.5),random.uniform(0.2,2.5); r=random.uniform(0,p+q); t=p+q-r; N=400; s=(p+q)/N; S=A=0
    for i in range(N):
        for j in range(N):
            z=f(-q+(i+.5)*s,-t+(j+.5)*s); S+=z; A+=abs(z)
    mx=max(mx,abs(S)*s*s); mass=max(mass,A*s*s)
print('(3) remark after Lemma 1: largest |int_R f| = %.1e, largest int_R |f| = %.2f'%(mx,mass))
# (4) Theorem 2: Omega = first Riesz kernel in the plane, theta_0 = e_2; balls replaced by 25 points each; Schur sums and A
def k(x,y): d=(x[0]-y[0],x[1]-y[1]); r=math.hypot(*d); return d[0]/r**3
J=14; ro=[2.0**(-j)*min(1/16,2.0**(-3*j)) for j in range(1,J+1)]
B=[[(2.0**(j+3)+ro[j-1]*a/2,ro[j-1]*b/2) for a in range(-2,3) for b in range(-2,3) if a*a+b*b<=4] for j in range(1,J+1)]
Bp=[[(x,y+2.0**(-j)) for x,y in B[j-1]] for j in range(1,J+1)]
S=[[max(abs(k(x,y)) for x in Bp[i] for y in B[j]) for j in range(J)] for i in range(J)]
print('(4) Theorem 2: largest row sum %.2f, largest column sum %.2f, lower bound for A at j=%d: %.0f'%(max(map(sum,S)),max(sum(S[i][j] for i in range(J)) for j in range(J)),J,(2*2.0**(-J))**-2))
# (5) one test is not enough in Theorem 1: sigma = delta_0 + eps*delta_e, w = delta_0
for eps in (1e-2,1e-4,1e-6):
    T=eps/math.sqrt(1+eps); Tt=math.sqrt(eps); A=math.sqrt(eps)
    print('(5) eps=%g: T=%.1e, T^t=%.1e, A>=c*%.1e'%(eps,T,Tt,A))
