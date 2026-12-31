# Curated by Paata Ivanisvili : numerical test of Lemma lem:Yp (corner family)
import gmpy2, random, sys, bisect, time
from gmpy2 import mpfr as R, sqrt, log
Lam=int(sys.argv[1]); C9=float(sys.argv[2]); C1=float(sys.argv[3]); NT=int(sys.argv[4]); random.seed(int(sys.argv[5]))
gmpy2.get_context().precision=9*Lam; two=R(2); l2=log(R(2))
de=two**(-Lam); ka=de/Lam; ell=log(R(Lam)); b=(1+5*de)/l2; uf=ell**-3; r=ka*ell**-3; L=log(1/r); M1=2*L+ell; E=4*ka*b*L*r; d0=de*Lam
# grid
us=[d0]; q=R('1.02')
while us[-1]*q<1: us.append(us[-1]*q)
us.append(R(1)); n=len(us)-1
kf=lambda t:C9*t*(ell+log(2/t)/l2)*(1-t)
Sg=[Lam*u*(1-u)+kf(u) for u in us]; Sg[-1]=R(0)
sl=[(Sg[i+1]-Sg[i])/(us[i+1]-us[i]) for i in range(n)]
print('concave:',all(sl[i]<=sl[i-1] for i in range(1,n)),'nodes',n)
ph=[None]*(n+1); ph[n]=R(1)
for i in range(n-1,-1,-1): ph[i]=ph[i+1]-(us[i+1]-us[i])*sqrt(1+ka*sl[i])
ta=[us[i]+ka*Sg[i] for i in range(n+1)]; ue=us[0]-ph[0]**2/ta[0]; s0=(ta[0]**2/ph[0]**2-1)/ka; print('completion ok:',s0>=sl[0]); xc=-ue
print('x_c/delta^2 = %.6f, (x_c-delta^2/12)/(ka de) = %.4f'%(float(xc/de**2),float((xc-de**2/12)/(ka*de))))
Us=[ue]+us; PH=[R(0)]+ph; TA=[R(0)]+ta; DP=[sqrt(1+ka*s0)]+[sqrt(1+ka*x) for x in sl]; VB=[Us[i]-PH[i]/DP[i] for i in range(n+1)]
# int k and int k'^2/(4 Lam) for the comparison with eq:xc
I=sum((kf(us[i])+kf(us[i+1]))/2*(us[i+1]-us[i]) for i in range(n)); J=sum(((kf(us[i+1])-kf(us[i]))/(us[i+1]-us[i]))**2*(us[i+1]-us[i]) for i in range(n))/(4*Lam); print('int k + q_k(0) = %.4f'%float(I+J))
def at(x):
    i=min(max(bisect.bisect_right(Us,x)-1,0),n); return i,PH[i]+DP[i]*(x-Us[i]),TA[i]+DP[i]**2*(x-Us[i])
def F(u,v):
    if v>u: u,v=v,u
    if u>=ue:
        i,p_,t_=at(u)
        if v>=VB[i]: return p_*p_-(u-v)*t_
    if v>ue: raise ValueError
    lo,hi=0,n+1 # first i>=1 with VB[i]<=v (VB decreasing)
    lo=1; hi=n+1
    while lo<hi:
        m=(lo+hi)//2
        if m<=n and VB[m]<=v: hi=m
        elif m>n: hi=m
        else: lo=m+1
    if lo<=n: x=Us[lo]; Lx=PH[lo]**2-(x-v)*TA[lo]; return (u-v)*Lx/(x-v)
    return (u-v)*v/(1-v)
def ii(U): i,p_,t_=at(U-xc); return p_*p_-U*t_
phi=lambda x:x*log(x)-x+1
phs=lambda x:x-1-log(x)
def xi(p):
    if p<=0: return R(1)
    P=p/((1-C1*ka)*b*r**2); x=1+sqrt(2*P) if P<1 else P+1+log(P+1)
    for _ in range(300):
        d=(phs(x)-P)/(1-1/x); x2=x-d
        if x2<=1: x2=(x+1)/2
        if abs(x2-x)<=abs(x)*two**(-8*Lam): return x2
        x=x2
    return x
def Ph(w,x):
    y=w/r**2; return r**2*(phi(y) if y>=x else phi(x)+log(x)*(y-x))
def Y(U,V,x):
    if V>U: U,V=V,U
    if V>=0: return U*V+ii(U)+ii(V)+ka*b*(1-U)*(1-V)*(M1*U*V-Ph((U+r)*(V+r),x))-E*(U*U+V*V)
    if U>=0: return F(U-xc,V-xc)-ka*b*(1-U)*Ph(r*(U+r),x)-E*U*U
    return F(U-xc,V-xc)+ka*b*r*r*phs(x)
def f3(U):
    i,p_,t_=at(U-xc); return (t_-U)-ka*b*(1-U)*U*(M1-(1-r)*log(1+U/r))
def rnd():
    k=random.random()
    if k<.3: return 3*uf*R(random.random())
    if k<.7: return 3*uf*two**(-random.random()*2.5*Lam)
    if k<.85: return de*R(random.random()*3)
    return xc*R(random.random()*4)
def rs():
    x=rnd(); return -x if random.random()<.45 else x
bad=0; t0=time.time(); nj=0; one=R(1)
for t in range(NT):
    w=rnd(); d=f3(w)
    if d<0: bad+=1; print('f3',w.__format__('.3e'),(d/ka/w).__format__('.3e'))
    if ii(w)>two**(-8*Lam): bad+=1; print('i>0')
    p=min(one,rnd()*rnd()) if random.random()<.5 else de*R(random.random()*5); x=xi(p); w=rs()
    d=Y(w,w,x)-ka*p
    if d<0: bad+=1; print('diag',w.__format__('.3e'),d.__format__('.3e'))
    a,c,e=rs(),rs(),rs(); s=R(random.random()) if random.random()<.5 else R(.5); m=s*a+(1-s)*c; d=Y(m,e,x)-s*Y(a,e,x)-(1-s)*Y(c,e,x)
    if d<-two**(-8*Lam): bad+=1; print('conc',a.__format__('.3e'),c.__format__('.3e'),e.__format__('.3e'),'p',p.__format__('.2e'),d.__format__('.3e'))
    e,zp=abs(rnd()),abs(rnd()); zm=rs() if random.random()<.6 else zp*R(random.random()*1.2)
    zm=min(zm,3*uf); q_=Y(zp,e,one)
    if q_>0:
        nj+=1; d=Y((zp+zm)/2,e,one)-q_/2-Y(zm,e,xi(q_))/2
        if d<-two**(-7*Lam): bad+=1; print('jump',zp.__format__('.3e'),zm.__format__('.3e'),e.__format__('.3e'),d.__format__('.3e'))
    if bad>12: break
print('Lam',Lam,'tests',t+1,'jumps',nj,'bad',bad,'time',round(time.time()-t0,1))
