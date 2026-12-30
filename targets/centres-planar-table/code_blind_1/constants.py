# Curated by Paata Ivanisvili
# Explicit constants of Theorems I and II (mpmath, 30 digits).
from mpmath import mp, mpf, sqrt, acos, asin, acosh, quad, findroot, pi, sin, cos, log
mp.dps=30
def eta(k):
    # tau=0: 1-sqrt(1-e^2)=c[arccosh(k/c)-arccosh(1/e)], c=e(k-e)
    f=lambda e: 1-sqrt(1-e*e)-e*(k-e)*(acosh(1/(1-e/k)/ (e/k) /k*1) if False else acosh(k/(e*(k-e)))-acosh(1/e)) 
    # bracket in (k/2,k)
    a,b=k/2+mpf(10)**-12,k-mpf(10)**-12
    return findroot(f,(a,b),solver='anderson',tol=1e-25)
def A(k): return 2*sqrt(1-k*k)-2*k*acos(k)
def catint(k,e,y0):
    # int_{y0}^{e} (k-y) ds along the catenary k-y=c cosh: ds=(k-y)dy/sqrt((k-y)^2-c^2)
    c=e*(k-e); F=lambda v: (v*sqrt(v*v-c*c)+c*c*acosh(v/c))/2   # int v^2/sqrt(v^2-c^2)
    return F(k-y0)-F(k-e)
def catlen(k,e,y0):
    c=e*(k-e); return sqrt((k-y0)**2-c*c)-sqrt((k-e)**2-c*c)
def circint(k,e):
    # int_{e}^{k} (k-y) ds on the circle: phi from asin e to asin k
    a,b=asin(e),asin(k); return k*(b-a)+cos(b)-cos(a)
def m(k):
    e=eta(k); return A(k)-2*k-2*catint(k,e,mpf(0))-2*circint(k,e)
def L(k):
    e=eta(k); return 2*acos(k)+2+2*catlen(k,e,mpf(0))+2*(asin(k)-asin(e))
if __name__=="__main__":
    k4=findroot(m,(mpf('0.38'),mpf('0.40')),solver='anderson',tol=1e-25)
    print("k4=",k4," k4/2=",k4/2," eta=",eta(k4))
    f=lambda k: m(k)+L(k)*k/2       # b_y = k/2  <=> m(k)=L(b-k)=-Lk/2
    k3=findroot(f,(mpf('0.77'),mpf('0.78')),solver='anderson',tol=1e-25)
    print("k3=",k3," C3=",pi*k3/(2*L(k3)), " pi k^2/(4|m|)=",pi*k3**2/(4*abs(m(k3))))
    for k in [mpf(5)/100*i for i in range(1,16)]+[mpf('0.78')]:
        print(k,mp.nstr(eta(k),12),mp.nstr(m(k),12),mp.nstr(L(k),12),mp.nstr(k+m(k)/L(k),12))
    G=lambda p: log((1+sin(p))/cos(p))
    p6=findroot(lambda p:p+2*sin(p)+cos(p)*G(p)-pi,(mpf('0.8'),mpf('1.0')),solver='anderson',tol=1e-25)
    print("phi6=",p6,"C6=",((2-cos(p6))*(pi-p6)-3*sin(p6))/(4*pi),"a6=",2*(pi-p6-sin(p6)))
