from mpmath import mp, mpf, quad, sin, sqrt, log, asin, pi, findroot, besseljzero
mp.dps=30
Phi=lambda x: quad(lambda t: sqrt(abs(1/(4*sin(t)**2)-1)),[x,0.2,0.4,pi/6])
ts=findroot(lambda x: Phi(x)-log(2),(mpf('0.0970'),mpf('0.0972')),solver='anderson',tol=1e-20)
print('theta_* =',ts,' arcsin(1/28) =',asin(mpf(1)/28))
def c(s):
    a=asin(mpf(1)/(4*s)); 
    return None if a>=ts else quad(lambda t: sqrt(abs(1-1/(16*s*s*sin(t)**2))),[a,(a+ts)/2,ts])/(2*pi*s)
for s in (1,3,5,7,9,11,13,15): print(s,c(s))
j=besseljzero(0,1); print('1/j =',1/j,' 4/j^2 =',4/j**2,' Phi(1/27) =',Phi(mpf(1)/27))
