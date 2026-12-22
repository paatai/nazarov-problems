# G1[L](ty,y)/y for tiny y (a=log2(1/y) from 1 to 1000) and the reduced one-variable inequality at a=1
from mpmath import mp, mpf, sqrt, log
import random
mp.dps=40; random.seed(5); lg=lambda z: log(z)/log(2)
g=lambda t,a: sqrt(a+(1-t)**2)+t*sqrt(a+lg(1/t))-(1+t)*sqrt(a+lg(2/(1+t)))
m=min((g(mpf(random.random())**k,mpf(1)+mpf(10)**random.uniform(-6,3)),) for k in (1,2,8,30) for _ in range(5000))
print('min over 20000 random (t,a):',m[0])
m1=min(g(mpf(i)/20000,mpf(1)) for i in range(1,20000)); print('min over t=i/20000 at a=1:',mp.nstr(m1,5))
