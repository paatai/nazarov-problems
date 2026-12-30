# Curated by Paata Ivanisvili
# Decimal constants of the paper turan-constant-four-sets.
from math import *
ok=lambda name,cond,*v: print(('ok   ' if cond else 'FAIL ')+name,*['%.6g'%x for x in v])
G=0.9159655941772190                                        # Catalan's constant
ok('Section 1.6: 2e/pi = 1.73...',abs(2*e/pi-1.73)<.005,2*e/pi)
ok('Lemma 3.2: (1/pi) int log(1+|v|)/(1+v^2) dv = (log 2)/2 + 2G/pi <= 1',log(2)/2+2*G/pi<=1,log(2)/2+2*G/pi)
ok('Lemma 3.3: (log 4e)^2/2 + 1/2 < 4',log(4*e)**2/2+.5<4,log(4*e)**2/2+.5)
k=lambda x: 1+(1-x)*log(x/(1-x))
m=max((k(.5+i/2/10**5),.5+i/2/10**5) for i in range(1,10**5)); ok('Remark 4.1: maximum of k on (1/2,1) is 1.27...',1.27<=m[0]<1.28,*m)
ok('Theorem 1.4: 1+u+v+uv <= 1.91',1+sqrt(7/12)+1/(4*sqrt(3))<=1.91,1+sqrt(7/12)+1/(4*sqrt(3)))
ok('Theorem 1.4: 1.91^2 < 3.65',1.91**2<3.65,1.91**2)
n=2
while n*n*(3.65/4)**(n-1)>1 or n<5: n+=1
print('n^2 (3.65/4)^(n-1) <= 1 from n =',n,all(j*j*(3.65/4)**(j-1)<=1 for j in range(n,5000)))
# Theorem 1.4 by brute force: maximum over a = alpha and g of the product that is estimated by 3.65
m=0
N=400
for i in range(N+1):
    a=.25*i/N
    for j in range(N+1):
        g=(.25-a)*j/N; L=1-a      # L as large as possible for the given a (e = L-g >= 3/4)
        m=max(m,(sqrt(L+a)+sqrt(a))*(1+sqrt(g/L)))
print('largest value found: %.5f, its square: %.5f < 3.65'%(m,m*m))
