# Is the printed lower bound of (3.12) really a lower bound on cells with (x_+y^)/2>q* ?  (floating point search, then certified example)
import numpy as np, re
from fractions import Fraction as F
from scipy.stats import norm
w=29/32; I0=norm.pdf(norm.ppf(16/29))
J=lambda x: 0.5/I0*norm.pdf(norm.ppf(np.clip((1-x)/w,0,1)))
Q=lambda x: 2/3*x*(1-x)*(2**2.5-3+4*(3-2**1.5)*x)
E=lambda x,y:(y-x)**2+J(y)**2-(2*Q((x+y)/2)-Q(x))**2
def lit(a,b,c,d): return (c-b)**2+min(J(c),J(d))**2-(2*Q((a+d)/2)-Q(a))**2
def tmin(a,b,c,d,N=41):
    X,Y=np.meshgrid(np.linspace(a,b,N),np.linspace(c,d,N)); return E(X,Y).min()
ns={}; exec(open('t2602/partitions.py').read(),ns)
cells=[tuple(float(F(z)) for s in c for z in s) for c in ns['h_QJQ_2']]
big=[c for c in cells if (c[0]+c[3])/2>0.52832026]
print('cells past q*:',len(big),' literal bound exceeds sampled minimum on',sum(lit(*c)>tmin(*c)+1e-12 for c in big))
rng=np.random.default_rng(1); worst=(0,None)
for _ in range(200000):
    a,b=np.sort(rng.uniform(.25,.5,2)); c,d=np.sort(rng.uniform(33/64,.75,2))
    if (a+d)/2<=0.52832: continue
    g=lit(a,b,c,d)-tmin(a,b,c,d,9)
    if g>worst[0]: worst=(g,(a,b,c,d),lit(a,b,c,d),tmin(a,b,c,d,201))
print('worst excess of the printed formula over the true minimum in random cells:',worst)
