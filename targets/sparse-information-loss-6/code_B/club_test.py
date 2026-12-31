# Curated by Paata Ivanisvili
# n = 1, torus: minimize  sup_x (T(f)+c)/(c f^2) over f with Var f >= V0 (penalty), c > 0 ; one-sided and two-sided; kinds M, A
import numpy as np, sys
from scipy.optimize import minimize
from ratio_test import field,x,N
def mk(a,K): lf=sum(a[2*j]*np.cos((j+1)*x)+a[2*j+1]*np.sin((j+1)*x) for j in range(K)); f=np.exp(lf-lf.max()); return f/f.mean()
def val(par,kind,K,V0,two):
    f=mk(par[:2*K],K); c=np.exp(par[2*K]); w=field(f,kind)/(1. if kind=='M' else (1+2**-.5)/2)+c; r=((np.abs(w) if two else w)/(c*f*f)).max(); return r+20*max(0,V0-f.var())
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
if __name__=='__main__':
    for kind in ('M','A'):
        for V0 in (.05,.3,1.,3.):
            for two in (False,True):
                best=9
                for tr in range(10):
                    K=5; p0=np.concatenate([rng.normal(size=2*K)*rng.choice([.3,.8,1.5])/np.repeat(np.arange(1,K+1),2)**.5,[rng.normal()*1.2]]); r=minimize(val,p0,args=(kind,K,V0,two),method='Powell',options=dict(maxiter=12,maxfev=2500)); 
                    if r.fun<best: best=r.fun; bp=r.x
                f=mk(bp[:2*K],K); print(kind,'Var>=',V0,'two-sided' if two else 'one-sided','min sup ratio %.4f'%best,'c %.3f'%np.exp(bp[-1]),'var %.3f min f %.4f'%(f.var(),f.min()),flush=True)
