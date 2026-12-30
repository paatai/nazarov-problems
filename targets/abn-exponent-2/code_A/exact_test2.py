# Curated by Paata Ivanisvili
# Unequal two-component S, |S||Sigma| = a = 4: search for delta(S,Sigma) < delta_0(a).  Robust quadrature.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
LG={}
def lg(n):
    if n not in LG: LG[n]=leggauss(n)
    return LG[n]
def delta(S,Sig):
    hs=S[-1][1]-S[0][0]
    ys=[];vs=[]
    for a,b in Sig:
        l=b-a
        if l<1e-9: continue
        n=int(12+2.2*l*hs); t,w=lg(n); ys.append((a+b)/2+l/2*t); vs.append(l/2*w)
    y=np.concatenate(ys); v=np.sqrt(np.concatenate(vs)); d=y[:,None]-y[None,:]
    K=np.zeros_like(d,dtype=complex)
    for a,b in S: K+=np.exp(-1j*np.pi*d*(a+b))*(b-a)*np.sinc((b-a)*d)
    G=np.eye(len(y))-v[:,None]*K*v[None,:]
    return np.linalg.eigvalsh((G+G.conj().T)/2)[0]
def build(l,g):
    p=0;o=[]
    for i in range(len(l)):
        o.append((p,p+l[i])); p+=l[i]+(g[i] if i<len(g) else 0)
    return o
if __name__=="__main__":
    a=float(sys.argv[1]) if len(sys.argv)>1 else 4.
    rng=np.random.default_rng(1); d0=delta([(0,1.)],[(0,a)]); print("a",a,"delta_0",d0,flush=True)
    t0=time.time(); res=[]
    for N in [2,3,4]:
        for tr in range(10):
            f=lambda p:(lambda q,h,c,g: np.log(max(delta(build([q,1-q],[h]),build(c,g)),1e-16)))(1/(1+np.exp(-p[0])),np.exp(min(p[1],1.2)),(lambda e:a*e/e.sum())(np.exp(p[2:2+N]-p[2:2+N].max())),np.exp(np.clip(p[2+N:],-9,1.2)))
            p0=np.concatenate([[rng.uniform(-3.5,-1)],[rng.uniform(-3,.5)],rng.normal(0,2,N),rng.uniform(-3,.5,N-1)])
            r=minimize(f,p0,method="Nelder-Mead",options=dict(maxiter=500,xatol=1e-3,fatol=1e-6))
            res.append((np.exp(r.fun)/d0,N,np.round(r.x,3).tolist()))
            if time.time()-t0>900: break
    res.sort(key=lambda z:z[0]); 
    for z in res[:6]: print(z)
