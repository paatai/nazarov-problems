# Curated by Paata Ivanisvili
# Outside of |w-1|<0.8: support function of the range of J in the directions pi, 0, pi/2 with longer chains (not a disc: widths differ)
import numpy as np
from scipy.optimize import minimize
exec(open('test_J.py').read().split('rng=')[0])
rng=np.random.default_rng(11); r=.8
def slack(th,n,tries,it=250):
    best=(-9,0)
    for tr in range(tries):
        x0=np.empty(2*n+2); a=rng.uniform(0,6.28); x0[0:2*n:2]=a+np.linspace(0,rng.uniform(-4,4),n); x0[1:2*n:2]=rng.exponential(.3,n); x0[2*n]=1.; x0[2*n+1]=rng.uniform(0,6.28)
        q=minimize(lambda x:-(np.exp(-1j*th)*J(x,r,n)).real,x0,method='BFGS',options={'maxiter':it})
        if -q.fun>best[0]: best=(-q.fun,J(q.x,r,n))
    return best
for th in (0,np.pi/2,np.pi):
    for n in (4,8,12):
        b=slack(th,n,10); print('direction %.3f slits %d support %.5f at J=%s'%(th,n,b[0],np.round(b[1],4)),flush=True)
