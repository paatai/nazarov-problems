# Curated by Paata Ivanisvili
# own check of Table 1 (E_m, E'_m), hat E_d, and constants of the introduction
from mpmath import mp, mpf, quad, sin, cos, pi, sqrt, gamma, findroot, linspace
mp.dps=25
def mu(m):
    c=quad(lambda t:sin(t)**(m-2),[0,pi/2,pi]); return lambda a,b:quad(lambda t:sin(t)**(m-2),[a,b])/c, lambda a:quad(lambda t:cos(t)*sin(t)**(m-2),[0,a])/c
def E(m):
    M,C=mu(m); return lambda a:1+C(a)+cos(a)*M(a,(pi+a)/2)-M((pi+a)/2,pi)
def Ep(m):
    M,C=mu(m); return lambda a:C(a)+cos(a)*M(a,a+pi/2)
def mx(f,a,b,n=120):
    xs=[a+(b-a)*mpf(i)/n for i in range(n+1)]; v=[f(x) for x in xs]; i=max(range(n+1),key=lambda i:v[i])
    lo,hi=xs[max(0,i-1)],xs[min(n,i+1)]
    for _ in range(60):
        p=lo+(hi-lo)*mpf('0.382'); q=lo+(hi-lo)*mpf('0.618')
        if f(p)<f(q): lo=p
        else: hi=q
    return (lo+hi)/2,f((lo+hi)/2)
for m in range(2,8):
    a,e=mx(E(m),mpf(0),pi/2); b,ep=mx(Ep(m),mpf(0),pi/6); c,eh=mx(Ep(m),mpf(0),pi/2)
    print(m,'E',mp.nstr(e,12),'at',mp.nstr(a/pi*180,6),"deg; E'",mp.nstr(ep,12),'at',mp.nstr(b/pi*180,6),'; hatE',mp.nstr(eh,12),'at',mp.nstr(c/pi*180,6))
print((405+51*sqrt(17))/512, sqrt(3)/4+1/(2*pi),(7+2*sqrt(3))/16,sqrt(3)/4+5/(6*pi),(111+44*sqrt(3))/256,(3+sqrt(5))/8)
g=lambda d:gamma(mpf(d)/2)/(sqrt(pi)*gamma(mpf(d+1)/2))
print([mp.nstr((d-2)/(2*d*g(d)),8) for d in (3,4,5)],3*pi/16)
