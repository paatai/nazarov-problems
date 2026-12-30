# Curated by Paata Ivanisvili
# optional stronger form (Section 5 of the audit): check of the elementary steps with 50 digits
# (a) h|I| <= 2 pi/3: Lemma 1 with 1/2 in place of cos 1;  (b) h|I| > 2 pi/3: T_N(1/sin(e/4)) <= (1/2)(4L/delta)^N for every e in [h delta/m, 2 pi]
from mpmath import mp,mpf,pi,sin,cos,cot,ceil,sqrt
import random
mp.dps=50; random.seed(4)
def TN(N,y): r=sqrt(y*y-1); return ((y+r)**N+(y-r)**N)/2
w=mpf(0); arg=None
for k in range(60000):
    base=2*pi/3; hL=base*(1+mpf(10)**random.uniform(-12,1.5)) if k%3 else 2*pi*random.randint(1,6)*(1+random.choice([-1,1])*mpf(10)**random.uniform(-12,-1))
    if hL<=base: continue
    m=ceil(hL/(2*pi)); d=mpf(random.random()) if k%2 else 1-mpf(10)**random.uniform(-9,-1); N=random.randint(1,12); lo=hL*d/m; e=lo+(2*pi-lo)*(0 if k%5 else mpf(random.random())); q=TN(N,1/sin(e/4))/((4/d)**N/2)
    if q>w: w=q; arg=(N,float(hL),float(d),int(m))
print('(b) max of T_N(1/sin(e/4)) / ((1/2)(4L/delta)^N) =',mp.nstr(w,12),arg,' (must be <= 1; the border case is N=1, h|I|=2 pi/3, |E|=|I|)')
import numpy as np
rng=np.random.default_rng(2); mn=9
for k in range(150000):
    h=2*np.pi/3*rng.choice([1.0,rng.random()]); al=.5+rng.uniform(-1,1)*np.pi/h; al=al if k%2 else .5+np.sign(rng.random()-.5)*(np.pi/h-rng.random()**3); be=rng.choice([0,10**rng.uniform(-6,1)/h]); x=rng.choice([0,1,rng.random()]); t=np.linspace(0,1,401)
    S=np.sin(h*(t-al)/2)**2; b=np.sinh(h*be/2)**2; X=np.sin(h*(x-al)/2)**2
    if X+b<1e-200: continue
    R=np.sqrt((S+b)/(X+b)); mn=min(mn,max(min(1,np.min(t+R))-max(0,np.max(t-R)),R.min()-.5))
print('(a) smallest slack in Lemma 1 with 1/2 for h|I|<=2 pi/3:',mn)
