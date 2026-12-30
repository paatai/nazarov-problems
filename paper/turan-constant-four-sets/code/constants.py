# Curated by Paata Ivanisvili
# Decimal constants of the paper turan-constant-four-sets.
from math import *
ok=lambda name,cond,*v: print(('ok   ' if cond else 'FAIL ')+name,*['%.6g'%x for x in v])
ok('C_3 <= 4: (log 4e)^2/2 + 1/2',log(4*e)**2/2+.5<=4,log(4*e)**2/2+.5)
ok('4 sqrt2 <= 6',4*sqrt(2)<=6,4*sqrt(2))
ok('two intervals: 1+u+v+uv<=1.91',1+sqrt(7/12)+1/(4*sqrt(3))<=1.91,1+sqrt(7/12)+1/(4*sqrt(3)))
ok('1.91^2<=3.65',1.91**2<=3.65,1.91**2); ok('(3/2)^2<=3.65',2.25<=3.65)
f=lambda d: log(4/d)-log(2)/d
ok('f(1/4)=0, f(1)=log 2',abs(f(.25))<1e-15 and abs(f(1)-log(2))<1e-15); ok('f>0 on (1/4,1]',min(f(.25+.75*i/10**5) for i in range(1,10**5+1))>0)
n=2
while n*n*(3.65/4)**(n-1)>1 or n<5: n+=1
print('n^2 (3.65/4)^(n-1) <= 1 from n =',n, all(k*k*(3.65/4)**(k-1)<=1 for k in range(n,5000)))
# brute force for the two intervals claim: max over a,g of (1+sqrt a)(1+sqrt(g/L)) sqrt(...)
m=0
N=400
for i in range(N+1):
    a=.25*i/N
    for j in range(N+1):
        g=(.25-a)*j/N; L=1-a      # L as large as possible for the given a (e = L-g >= 3/4)
        m=max(m,(sqrt(L+a)+sqrt(a))*(1+sqrt(g/L)))
print('largest value of the product found: %.5f'%m)
