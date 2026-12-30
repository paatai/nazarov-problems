# Curated by Paata Ivanisvili
# Paper audit 1 of centres-two-distances: the numbers of Sections 1, 2 and 4 again, with own code (quadrature, 30 digits).
from mpmath import mp, quad, sin, cos, pi, sqrt, findroot, mpf, gamma
mp.dps=30
def q(m): return gamma(mpf(m)/2)/(sqrt(pi)*gamma(mpf(m-1)/2))
def mu(m,a,b): return q(m)*quad(lambda t: sin(t)**(m-2),[a,(a+b)/2,b])
def E(m,a): b=(pi+a)/2; return 1+q(m)*sin(a)**(m-1)/(m-1)+cos(a)*mu(m,a,b)-mu(m,b,pi)
def E1(m,a): return q(m)*sin(a)**(m-1)/(m-1)+cos(a)*mu(m,a,a+pi/2)
def dE(m,a): return cos(a/2)**m-sin(a)*quad(lambda t: sin(t)**(m-2),[a,(pi+3*a)/4,(pi+a)/2])
def dE1(m,a): return cos(a)**(m-1)-sin(a)*quad(lambda t: sin(t)**(m-2),[a,a+pi/4,a+pi/2])
def bis(f,a,b):
    for _ in range(90):
        c=(a+b)/2
        if f(c)>0: a=c
        else: b=c
    return a
print('m, alpha_m/pi, E_m, alpha_m\'/pi, E_m\'')
for m in range(2,13):
    a=bis(lambda t:dE(m,t),mpf(0),pi/2); a1=bis(lambda t:dE1(m,t),mpf(0),pi/2); a1=min(a1,pi/6)
    print(m,mp.nstr(a/pi,8),mp.nstr(E(m,a),10),mp.nstr(a1/pi,8),mp.nstr(E1(m,a1),10))
J=lambda p: quad(lambda t:(sin(t)/cos(pi/8))**p,[pi/4,pi/2,5*pi/8])
print('J(5),J(6)',mp.nstr(J(5),8),mp.nstr(J(6),8),' need',mp.nstr((1+sqrt(2))/2,8)); print('E_7(pi/4), E_9(pi/4)',mp.nstr(E(7,pi/4),9),mp.nstr(E(9,pi/4),9))
def c(n):
    f=lambda g:(lambda e: quad(lambda t:(t-g)*t**(n-2)*sqrt(1-t*t),[e,(1+e)/2,1])-e**n/((n-1)*n*(n+1)))(g*(n+1)/n)
    return findroot(f,(mpf('0.99')*(1-mpf(1.2)/n),mpf(1)-mpf(1)/n),solver='secant')
print('c_n',[(n,mp.nstr(c(n),7)) for n in (2,3,4,5,6,10)])
def wedge(n,eta,eps):
    qq=sqrt(1-eta**2); f=lambda t: 1-(1-qq)*t/eta if t<=eta else sqrt(1-t*t); s0=sqrt(1+((1-qq)/eta)**2)
    I=lambda k:(quad(lambda t:t**k*f(t),[0,eta]) + quad(lambda t:t**k*f(t),[eta,(1+eta)/2,1])); a=mp.asin(eta)
    L=lambda k: s0*eta**(k+1)/(k+1)+quad(lambda u:sin(u)**k,[a,(a+pi/2)/2,pi/2])
    P=lambda j: quad(lambda p:sin(p)**(n-2)*cos(p)**j,[0,eps])
    num=sin(eps)**(n-2)*cos(eps)*I(n-1)+P(1)*L(n); den=sin(eps)**(n-2)*I(n-2)+P(0)*L(n-1); return num/den
for n,e,ep in ((2,'.72','.51'),(3,'.82','.32'),(4,'.87','.23'),(5,'.90','.19')): print('beta_%d >'%(n+1),mp.nstr(wedge(n,mpf(e),mpf(ep)),8))
