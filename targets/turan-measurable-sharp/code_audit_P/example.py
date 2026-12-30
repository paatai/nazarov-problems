# Curated by Paata Ivanisvili
# hostile audit of N129: the example against the log-mean form (30 digits), and Pólya's inequality with its sharp constant
from mpmath import mp,mpf,quad,log,sin,pi,catalan,linspace
mp.dps=30
lim=4*catalan/pi-log(pi); print('4G/pi - log pi =',lim)
for d in ('0.5','0.1','0.01','1e-4','1e-8'):
    d=mpf(d); f=lambda phi: log(sin(pi*d*sin(phi/2)**2))   # x=d sin^2(phi/2), arcsine law = dphi/pi on (0,pi); symmetric halves
    I=2/pi*quad(f,[0,mpf(1)/1000,mpf(1)/10,pi/4,pi/2]); print('delta',d,' log sup - int - log(4/delta) =',-I-log(4/d))
import numpy as np
rng=np.random.default_rng(0); w=0
for k in range(3000):
    m=int(rng.integers(1,8)); x=np.sort(rng.normal(size=m))*rng.choice([.01,.3,1,3]); 
    if k%5==0: x=np.cos(np.pi*(np.arange(m)+.5)/m)
    c=10**rng.uniform(-3,1.5); 
    if k%5==0: c=2*(1/2)**m
    R=np.abs(x).max()+c**(1/m)*2+1; t=np.linspace(-R,R,200001); q=np.ones_like(t)
    for z in x: q*=np.abs(t-z)
    w=max(w,(q<=c).mean()*2*R/(4*(c/2)**(1/m)))
print('Polya: max measured |{|q|<=c}| / (4 (c/2)^(1/m)) =',w)
