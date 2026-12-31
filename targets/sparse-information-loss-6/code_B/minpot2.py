# Curated by Paata Ivanisvili
# maximize f(x_min) under Var f >= V0 (n = 1), general positive f given by values on a grid of bumps (more flexible than few Fourier modes)
import numpy as np, sys, time
from scipy.optimize import minimize
import minpot as mp_
from minpot import pot,x,N
def mk2(a):   # sum of von Mises bumps with free positions, widths, heights + constant
    a=a.reshape(-1,3); f=np.full(N,1e-3); 
    for h,c,w in a: f=f+np.exp(h)*np.exp((np.cos(x-c)-1)*np.exp(w))
    return f/f.mean()
def val2(a,kind,V0): f=mk2(a); W=pot(f,kind); return -f[W.argmin()]+20*max(0,V0-f.var())
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); t0=time.time()
    for kind in ('M','A'):
        for V0 in (.02,.2,1.):
            best=9
            for tr in range(8):
                J=5; a0=np.stack([rng.normal(size=J)*1.,rng.uniform(0,2*np.pi,J),rng.uniform(-1,4,J)],1).ravel(); r=minimize(val2,a0,args=(kind,V0),method='Nelder-Mead',options=dict(maxiter=900,maxfev=900,adaptive=True)); 
                if r.fun<best: best=r.fun; bp=r.x
            f=mk2(bp); print(kind,'Var >=',V0,'max f(x_min) = %.4f'%-best,'var %.3f, max f %.2f'%(f.var(),f.max()),'%.0fs'%(time.time()-t0),flush=True)
