# Curated by Paata Ivanisvili
# n = 2 (periodic): sup_bottom |T(f)+v|/(c f^2) against sup_interior |V+v|/(c p^2), V = harmonic extension; also one-sided (component e1) and V = T(p_t f)
import numpy as np, sys, time
from scipy.optimize import minimize
N=24; x=2*np.pi*np.arange(N)/N; X,Y=np.meshgrid(x,x,indexing='ij'); k=np.fft.fftfreq(N,1./N); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2; K1=np.sqrt(K2); s=np.geomspace(2e-4,30,70); ds=np.gradient(np.log(s))*s; cst=(1+2**-.5)/2; E=np.exp(-s[:,None,None]*K2[None])
def field(f,kind):
    F=np.fft.fft2(f); u=np.fft.ifft2(F[None]*E).real; f0=f.mean()
    h=u*u if kind=='M' else np.fft.ifft2(np.fft.fft2(f[None]*u)*E).real
    W=((h-f0*f0)*(s**-.5*ds)[:,None,None]).sum(0)/np.sqrt(np.pi); G=np.fft.fft2(W); return np.stack([np.fft.ifft2(1j*KX*G).real,np.fft.ifft2(1j*KY*G).real])
ext=lambda g,t: np.fft.ifft2(np.fft.fft2(g)*np.exp(-t*K1)).real
MD=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)]
def make(a): lf=sum(a[2*j]*np.cos(m[0]*X+m[1]*Y)+a[2*j+1]*np.sin(m[0]*X+m[1]*Y) for j,m in enumerate(MD)); f=np.exp(lf-lf.max()); return f/f.mean()
def obj(par,kind,mode,ts):
    f=make(par[:12]); v=par[12:14]; c=1. if kind=='M' else cst; w=field(f,kind)+v[:,None,None]; nrm=(lambda z:np.sqrt((z**2).sum(0))) if mode!='one' else (lambda z:np.maximum(z[0],1e-9)); bot=(nrm(w)/(c*f*f)).max()
    if mode=='flow': inn=max((nrm(field(ext(f,t),kind)+v[:,None,None])/(c*ext(f,t)**2)).max() for t in ts)
    else: inn=max((nrm(np.stack([ext(w[0],t),ext(w[1],t)]))/(c*ext(f,t)**2)).max() for t in ts)
    return bot/inn
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time()
for kind in ('A','M'):
    for mode in ('abs','one','flow'):
        best=9; ts=(.4,1.,2.)
        for tr in range(3):
            p0=np.concatenate([rng.normal(size=12)*.4,rng.normal(size=2)*1.2]); r=minimize(obj,p0,args=(kind,mode,ts),method='Powell',options=dict(maxiter=3,maxfev=700)); 
            if r.fun<best: best=r.fun; bp=r.x
        print(kind,mode,'min bottom/inner = %.4f'%best,np.round(bp,2),'%.0fs'%(time.time()-t0),flush=True)
