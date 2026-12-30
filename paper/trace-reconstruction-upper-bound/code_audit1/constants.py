# Curated by Paata Ivanisvili
# N203, paper audit 1: all numerical constants of Lemmas 3.2, 4.1, Section 5 and Section 6, computed again with 40 digits.
from mpmath import mp, mpf, atan, exp, log, pi, sqrt
mp.dps=40
f=lambda s: mpf(s)
def show(n,v,op,b): print('%-58s %s %s %s'%(n,mp.nstr(v,12),op,b), 'OK' if (v>f(b) if op=='>' else v<f(b)) else '*** FAILS')
show('3.2(i) 2*int m_r at r=2.12',1-4/pi*atan(exp(-pi/f('2.12'))),'>','0.7155')
th=f('2.0023'); show('3.2(i) tail',(1/(250-th)+1/(250+th))/pi,'<','0.0026')
show('3.2 R max',f('2.004')/f('0.71'),'<','2.895')
show('3.2(ii) mass of J at |theta|=2.0023',(atan(f('2.12')-th)+atan(f('2.12')+th))/pi,'>','0.46')
c=f('2.895'); a=f('0.71')/c; b=2*f('0.46')+2*f('0.355')-f('0.355'); show('3.2(ii) coefficient 1.275 (exact)',b-f('1.275')+1,'>','0.9999999')
show('3.2(ii) minimum of the quadratic',2*c*f('0.46')-b*b/(4*a),'>','1.006')
# best possible: sharp constants without rounding, for information
rho=1/f('2.002'); d0=1-4*rho**2; c1=d0/2; C4=3+(4+rho)**2*(1+8*rho**2/d0)
show('5: delta_0',d0,'>','0'); K=sqrt(30*1024/c1); be=min(f('0.25'),sqrt(f('0.002')/C4)/K); et=min(f('0.5'),be*K/50000)
print('   c1=%s C4=%s K=%s beta=%s eta0=%s'%tuple(mp.nstr(z,6) for z in (c1,C4,K,be,et)))
show('5.2: exponent delta^2 s^2 sigma^2/8 per E',f('1e-8')*f('2.5e9')/8,'>','3'); show('5.2: 2.002/0.9999',f('2.002')/f('0.9999'),'<','2.0023')
show('5.3: 2.2*4.0004 (coefficient of 1/b)',f('2.2')*f('4.0004'),'<','9'); show('5.3: 250*1.0001',250*f('1.0001'),'<','251')
show('5.4(c): 3*(251+1/16)',3*(251+1/f(16)),'<','754')
show('6: log2(5.84)+0.001',log(f('5.84'))/log(2)+f('0.001'),'<','2.547'); show('6: 4^(-3005/3000)',f(4)**(-f(3005)/3000),'<','0.25')
show('6.3: 1-e^-2',1-exp(-2),'>','0.86'); show('6.3: 0.86/9',f('0.86')/9,'>','0.09'); show('2.1: log 32',log(32),'<','3.5')
