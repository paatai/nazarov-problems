# Curated by Paata Ivanisvili
# (3),(4): K_k = chord [-1,1] + catenary arcs + circular arc;  F_k = int_{bd K}(y-k) ds
from mpmath import mp, mpf, sin, cos, tan, log, pi, sqrt, findroot, diff, acosh, asin, acos, quad
mp.dps=30
def contact(k,tau=mpf(0)):
    # contact height yc=sin(alpha) in [k/2,k): cos tau - cos alpha = c [acosh((k+sin tau)/c) - acosh((k-yc)/c)], c=yc(k-yc)
    s=sin(tau)
    def f(yc):
        c=yc*(k-yc); return cos(tau)-sqrt(1-yc**2)-c*(acosh((k+s)/c)-acosh((k-yc)/c))
    lo,hi=k/2,k*(1-mpf(10)**-12)
    flo,fhi=f(lo),f(hi)
    for _ in range(110):
        m=(lo+hi)/2; fm=f(m)
        if (fm>0)==(flo>0): lo=m
        else: hi=m
    return (lo+hi)/2,flo,fhi
def Ck(k,tau=mpf(0)):
    yc,_,_=contact(k,tau); c=yc*(k-yc); s=sin(tau)
    # cost along catenary: int (k-y) ds = int (k-y)^2/sqrt((k-y)^2-c^2) dy
    P=lambda z:(z*sqrt(z*z-c*c)+c*c*acosh(z/c))/2
    cat=P(k+s)-P(k-yc)
    a0,a1=asin(yc),asin(k)
    arc=k*(a1-a0)-(cos(a0)-cos(a1))
    Lcat=sqrt((k+s)**2-c*c)-sqrt((k-yc)**2-c*c)
    return cat+arc,yc,c,Lcat
def m(k):
    C,yc,c,Lcat=Ck(k)
    A=2*sqrt(1-k*k)-2*k*acos(k)
    F=A-2*C-2*k
    L=2+2*Lcat+pi-2*asin(yc)
    return F,L,yc,c
# (4): m(k)=0
k4=findroot(lambda k:m(k)[0],(mpf('0.385'),mpf('0.392')),solver='anderson',tol=1e-24)
F,L,yc,c=m(k4)
print('(4) constant k4 =',mp.nstr(k4,20),'L',mp.nstr(L,12),'alpha',mp.nstr(asin(yc),12),'c',mp.nstr(c,12),'theta_e',mp.nstr(asin(c/k4),12))
print('(2) = half:',mp.nstr(k4/2,20))
g=lambda k:(lambda r:k*r[1]+2*r[0])(m(k))
k3=findroot(g,(mpf('0.75'),mpf('0.79')),solver='anderson',tol=1e-24)
F,L,yc,c=m(k3)
print('(3) k3 =',mp.nstr(k3,20),'constant',mp.nstr(pi*k3**2/(4*abs(F)),20),'check pi*I/L^2',mp.nstr(pi*(F+k3*L)/L**2,20),'L',mp.nstr(L,14),'alpha',mp.nstr(asin(yc),12),'c',mp.nstr(c,12),'theta_e',mp.nstr(asin(c/k3),12),'c(bdK)_y',mp.nstr(k3/2,12),'m',mp.nstr(F,12))
for k in ('0.2','0.3369','0.389','0.5','0.7776'):
    print(k,[mp.nstr(x,8) for x in contact(mpf(k))],[mp.nstr(x,10) for x in m(mpf(k))])
