# Curated by Paata Ivanisvili
# paper audit 2, N121: constants of Theorem 1 and the hulls of Remark 3.7 from the definitions. (These two lines were added at the merge.)
from mpmath import mp, mpf, acosh, sqrt, asin, acos, quad, pi, findroot, cosh, sinh, diff
mp.dps=25
def eta0(k):
    f=lambda e:(lambda c: c*(acosh(k/c)-acosh(1/e))-(1-sqrt(1-e*e)))(e*(k-e))
    a,b=k/2,k*(1-mpf(10)**-15)
    for _ in range(90):
        m=(a+b)/2
        if f(m)>0: a=m
        else: b=m
    return (a+b)/2
def data(k):
    e=eta0(k);c=e*(k-e)
    # catenary part, height 0..eta: ds=(k-y)/sqrt((k-y)^2-c^2)dy
    F=lambda y: sqrt((k-y)**2-c*c)
    Lc=F(0)-F(e)                       # length
    # int (k-y) ds = int (k-y)^2/sqrt = 1/2[ v sqrt(v^2-c^2)+c^2 arcosh(v/c) ]
    G=lambda v:(v*sqrt(v*v-c*c)+c*c*acosh(v/c))/2
    Ik=G(k)-G(k-e)                     # int (k-y) ds on catenary
    th=asin(e); La=pi-2*th; Ia=2*sqrt(1-e*e)
    L=2+2*Lc+La; I=2*(k*Lc-Ik)+Ia      # int y ds
    return L,I,e
fR=lambda k:(lambda t:t[1]-k*t[0])(data(k)); fw=lambda k:(lambda t:t[1]-k*t[0]/2)(data(k))
kR=findroot(fR,(mpf('0.3885'),mpf('0.3895')),solver='anderson'); kw=findroot(fw,(mpf('0.77'),mpf('0.78')),solver='anderson')
L,I,e=data(kw); print('k_R',kR,' k_w',kw,' C_w',pi*kw/(2*L),pi*I/L**2,' eta_R',data(kR)[2],' k_R/2',kR/2)
U=lambda k:2*sqrt(1-k*k)-2*k*acos(k)
print('checks',float(U(mpf('.39'))),float(U(mpf('.3368'))),float(U(mpf('.3889'))),float(acos(mpf('.3368'))),float(sqrt(3)/2*mpf('.38898')))
# Remark 3.7: hulls of (+-1,0) and an arc y>=sin(a): segments from (1,0) to (cos a,sin a)
def hull(a):
    from mpmath import sin,cos
    l=2*sin(a/2); L=2+2*l+pi-2*a; I=2*l*sin(a)/2+2*cos(a); return I/L, pi*I/L**2
for j in (0,1):
    lo,hi=mpf(0),mpf(1.2)
    for _ in range(200):
        x=lo+(hi-lo)*mpf('0.382'); y=lo+(hi-lo)*mpf('0.618')
        if hull(x)[j]<hull(y)[j]: lo=x
        else: hi=y
    print('hull',j,hull(lo)[j])
