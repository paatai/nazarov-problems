from sympy import symbols, Rational as R, binomial, expand, Poly, factorial, simplify, together
from itertools import product
x=symbols('x')
def g_def(d,k):
    # brute force from the definition with a Markov chain on |N|
    p=[0]*(k+1); p[0]=1
    for _ in range(d-1):
        q=[0]*(k+1)
        for m in range(k+1):
            q[m]+=p[m]*(x+(1-x)*R(m,k))
            if m<k: q[m+1]+=p[m]*(1-x)*R(k-m,k)
        p=[expand(t) for t in q]
    return expand(sum(p[:k-1]))
def g_enum(d,k):
    # completely naive enumeration
    s=0
    for c in product(range(k+1),repeat=d-1):   # 0 = none
        z=c.count(0); N=set(c)-{0}
        if len(N)<=k-2: s+=x**z*((1-x)/k)**(d-1-z)
    return expand(s)
def g_for(d,k):
    return expand(sum((-1)**j*(j-1)*binomial(k,j)*(1-R(j,k)*(1-x))**(d-1) for j in range(2,k+1)))
for d,k in ((3,3),(4,3),(5,3),(6,3),(3,4),(5,4),(6,4)):
    assert g_enum(d,k)==g_def(d,k)==g_for(d,k)
for d in range(3,14):
    for k in range(3,8): assert g_def(d,k)==g_for(d,k)
P=lambda d,k:(lambda g:expand(g-x*g.diff(x)))(g_def(d,k))
print('9g_43 =',expand(9*g_def(4,3)))
print('(3,3)',expand(3*P(3,3))); print('(4,3)',expand(9*P(4,3)), expand(9*P(4,3)-(R(9,25)+20*(x-R(2,5))**2*(x+R(1,5)))))
print('(5,4)',expand(32*P(5,4))); print('(6,4)',expand(128*P(6,4)), expand(128*P(6,4)-(660*x**4*(1-x)+60*(x-R(3,5))**2*(x+R(3,10))+195*(x**2-R(16,65))**2+R(1529,325))))
print('(9,5)',expand(78125*P(9,5))); print('(12,6)',expand(2519424*P(12,6)))
for d,k in ((4,3),(6,4),(9,5),(12,6),(5,4)):
    p=Poly(P(d,k),x); print((d,k),'real roots in [0,1]:',p.count_roots(0,1),' P(0)=',p.eval(0),' P(1)=',p.eval(1))
for d,k in ((5,3),(7,4),(10,5),(13,6)):
    p=Poly(P(d,k),x); print((d,k),'P(2/5)=',p.eval(R(2,5)),'roots in (0,1):',p.count_roots(0,1))
def bern(p,a,b):
    y=symbols('y'); q=Poly(expand(p.subs(x,a+(b-a)*y)),y); n=Poly(p,x).degree(); c=[q.coeff_monomial(y**i) for i in range(n+1)]
    return [sum(R(binomial(j,i),binomial(n,i))*c[i] for i in range(j+1)) for j in range(n+1)]
for d,k,m in ((9,5,2500000),(12,6,1)):
    for a,b in ((0,R(1,2)),(R(1,2),1)):
        c=bern(P(d,k),a,b); print((d,k),(a,b),[ (int(m*t) if m>1 else float(int(t*10**4))/10**4) for t in c], all(t>0 for t in c), all((m*t)==int(m*t) for t in c))
# derivative formula (2.2)
def Nlaw(m,k):
    p=[0]*(k+1); p[0]=1
    for _ in range(m):
        q=[0]*(k+1)
        for i in range(k+1):
            q[i]+=p[i]*(x+(1-x)*R(i,k))
            if i<k: q[i+1]+=p[i]*(1-x)*R(k-i,k)
        p=[expand(t) for t in q]
    return p
for d in range(3,12):
    for k in range(3,8):
        assert expand(g_def(d,k).diff(x)-(d-1)*R(2,k)*Nlaw(d-2,k)[k-2])==0
print('(2.2) and (3.1) ok')
