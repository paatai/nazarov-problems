# Curated by Paata Ivanisvili
# potential W of the M- and A-field, n = 1 (torus): maximize f(x_min) (mean f = 1), x_min = global minimum of W; also min over critical points of f
import numpy as np, sys
from scipy.optimize import minimize
N=256; x=2*np.pi*np.arange(N)/N; k=np.fft.fftfreq(N,1./N); s=np.geomspace(3e-6,40,160); ds=np.gradient(np.log(s))*s; E=np.exp(-np.outer(s,k*k))
def pot(f,kind):
    F=np.fft.fft(f); u=np.fft.ifft(F[None,:]*E,axis=1).real; f0=f.mean()
    h=u*u if kind=='M' else np.fft.ifft(np.fft.fft(f[None,:]*u,axis=1)*E,axis=1).real
    return ((h-f0*f0)*(s**-.5*ds)[:,None]).sum(0)/np.sqrt(np.pi)+2*np.sqrt(s[0]/np.pi)*((1. if kind=='M' else 1.)*f*f-f0*f0)
def mk(a,K): lf=sum(a[2*j]*np.cos((j+1)*x)+a[2*j+1]*np.sin((j+1)*x) for j in range(K)); f=np.exp(lf-lf.max()); return f/f.mean()
def val(a,kind,K,crit):
    f=mk(a,K); W=pot(f,kind)
    if not crit: return -f[W.argmin()]
    d=np.roll(W,-1)-W; i=np.where(d*np.roll(d,1)<=0)[0]; return -(f[i].min() if len(i) else 9)
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]))
    for kind in ('M','A'):
        for crit in (False,True):
            best=9
            for tr in range(14):
                K=6; a0=rng.normal(size=2*K)*rng.choice([.3,1.,2.])/np.repeat(np.arange(1,K+1),2)**.3; r=minimize(val,a0,args=(kind,K,crit),method='Nelder-Mead',options=dict(maxiter=1200,maxfev=1200)); 
                if r.fun<best: best=r.fun; bp=r.x
            f=mk(bp,K); print(kind,'max over f of min_{critical points} f' if crit else 'max over f of f(x_min)','= %.4f'%-best,'var %.3f'%f.var(),flush=True)
