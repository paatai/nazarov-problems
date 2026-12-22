import mpmath as mp, random
mp.mp.dps=40
exec(open('refute.py').read().split('# 1. exhaustive')[0].replace('mp.mp.dps=50','mp.mp.dps=40'))
random.seed(5)
def G(x,y):
    c=(x+y)/2; by=B(y); r=B(x)-2*B(c)
    return max(mp.sqrt((y-x)**2+by**2)+r,(y-x)+(s2-1)*by+r)
worst=mp.mpf(1); cnt=0; neg=0
def near(p): return p
for k in range(6000):
    m=k%6; e=mp.mpf(10)**(-random.uniform(0.3,9)); d=mp.mpf(10)**(-random.uniform(0.3,9))
    if m==0: y=mp.mpf(random.random()); x=y-e
    elif m==1: x=mp.mpf(1)/2-e; y=mp.mpf(1)/2+d
    elif m==2: x=e; y=mp.mpf(1)/2+d*random.choice([-1,1])
    elif m==3: x=e; y=1-d
    elif m==4: x=e; y=mp.mpf(random.random())
    else: x=mp.mpf(1)/2-e; y=mp.mpf(1)/2-d
    if not (0<=x<=y<=1): continue
    g=G(x,y); cnt+=1
    if g< -mp.mpf(10)**-35: neg+=1; print("NEG",m,x,y,g)
    n=g/min((y-x)**2 if y>x else 1,1); 
print("points",cnt,"negative values",neg)
# smallest w for which the two-point inequality holds in the J region and the QJ region (floating point)
import numpy as np
from scipy.special import ndtri
def minG(w):
    ph=lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi); I0=ph(ndtri(1/(2*w)))
    J=lambda x: np.where(x<1,ph(ndtri(np.clip((1-x)/w,1e-300,1)))/(2*I0),0)
    x=np.linspace(.5,.62,601)[:,None]; h=np.linspace(0.002,.38,1500)[None,:]; y=np.minimum(x+h,1)
    g=np.sqrt((y-x)**2+J(y)**2)+J(x)-2*J((x+y)/2); return g.min()
for w_ in (.893,.895,.896,.897,.898,.899,.90,.90625): print("w=",w_,"min over x>=1/2 of G_1:",minG(w_))
