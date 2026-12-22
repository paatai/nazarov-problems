# Curated by Paata Ivanisvili
r"""Bodies of revolution in R^5, k=2, in logarithmic chart coordinates: G(s)=s^{-6/5} phi(log s), V(sigma)=sigma^{-1/5} psi(log sigma),
psi = K*phi,  K(w)=e^{w/5} (w<0),  K(w)=e^{w/5}(1-(1-e^{-w})^{-1/2}) (w>0).  Conjecture (signed form): ||psi||_{5/2}<=C||phi||_{5/3},
equality for phi0(u)=e^{6u/5}(1+e^u)^{-3/2} and translates.  We maximize the ratio over phi>=0 on a grid (piecewise constant cells),
from many random starting points with L-BFGS, and report the best ratio relative to the ellipsoids and the sign of psi (=\hat F) at the end."""
import numpy as np, time
from scipy.optimize import minimize
from scipy.signal import fftconvolve
h=0.05; L=16.0; u=np.arange(-L,L+h/2,h); n=len(u)
def cellint():
    # kappa_m=int_{(m-1/2)h}^{(m+1/2)h} K(w)dw, singular w^{-1/2} at 0+: substitute w=x^2 near 0
    x,w=np.polynomial.legendre.leggauss(40)
    def q(f,a,b): t=.5*(b-a)*x+.5*(b+a); return .5*(b-a)*np.sum(w*f(t))
    K=lambda t:np.where(t<0,np.exp(t/5),np.exp(t/5)*(1-1/np.sqrt(-np.expm1(-np.maximum(t,1e-300)))))
    ms=np.arange(-n+1,n); out=np.zeros(len(ms))
    for i,m in enumerate(ms):
        a,b=(m-.5)*h,(m+.5)*h
        if b<=0: out[i]=q(K,a,b)
        elif a>=0:
            sa,sb=np.sqrt(a),np.sqrt(b); out[i]=q(lambda y:2*y*K(y*y),sa,sb)
        else: out[i]=q(K,a,0)+q(lambda y:2*y*K(y*y),0,np.sqrt(b))
    return out
kap=cellint(); p,q=5/3,5/2
conv=lambda f:fftconvolve(f,kap)[n-1:2*n-1]; convT=lambda f:fftconvolve(f,kap[::-1])[n-1:2*n-1]
def logR(H,grad=True):
    f=np.exp(H); s=conv(f); A=h*np.sum(np.abs(s)**q); B=h*np.sum(f**p); val=np.log(A)/q-np.log(B)/p
    if not grad: return val,s
    g=(convT(np.abs(s)**(q-1)*np.sign(s))*h/A-h*f**(p-1)/B)*f
    return -val,-g
phi0=np.exp(1.2*u)*(1+np.exp(u))**-1.5; R0=logR(np.log(phi0),False)[0]
print('discretized ratio of the ellipsoid: exp(%.8f)'%R0)
rng=np.random.default_rng(2024); t0=time.time(); res=[]
def start(kind):
    if kind==0: return phi0*np.exp(rng.normal(size=n)*rng.uniform(.2,1.5))
    f=np.zeros(n)
    for _ in range(rng.integers(1,6)):
        c=rng.uniform(-8,8); w=10**rng.uniform(-1,.6); a=rng.uniform(.2,2)*(rng.choice([-1,1]) if kind==2 else 1); f+=a*np.exp(-np.abs((u-c)/w)**rng.uniform(.7,3))
    return f
def nlp(f,iters):
    # Boyd's nonlinear power method for ||K||_{p->q}: the ratio does not decrease
    r=-9
    for it in range(iters):
        s=conv(f); nq=(h*np.sum(np.abs(s)**q))**(1/q); chi=np.abs(s)**(q-1)*np.sign(s)/nq**(q-1)
        y=convT(chi); f=np.abs(y)**(1/(p-1))*np.sign(y); f=f/(h*np.sum(np.abs(f)**p))**(1/p)
        r2=np.log((h*np.sum(np.abs(conv(f))**q))**(1/q))
        if r2-r<1e-13 and it>50: break
        r=r2
    return f,r2,it
for i in range(60):
    kind=i%3; f0=start(kind); r0=np.log((h*np.sum(np.abs(conv(f0))**q))**(1/q)/(h*np.sum(np.abs(f0)**p))**(1/p))
    f,val,it=nlp(f0,3000); f*=np.sign(f[np.argmax(np.abs(f))]); s=conv(f)
    c=np.sum(u*np.abs(f)**p)/np.sum(np.abs(f)**p)-np.sum(u*phi0**p)/np.sum(phi0**p)
    ref=np.exp(1.2*(u-c))*(1+np.exp(u-c))**-1.5; ref/=(h*np.sum(ref**p))**(1/p)
    d=(h*np.sum(np.abs(f-ref)**p))**(1/p); res.append(val-R0)
    if i<12 or val-R0>-1e-6: print('start %2d kind %d (0 near ellipsoid, 1 random >=0, 2 random signed): start %.2e, end log(R/R_ell)=%+.3e after %4d steps, L^p dist to ellipsoid=%.1e, min f/max f=%.1e [%ds]'%(i,kind,r0-R0,val-R0,it,d,f.min()/f.max(),time.time()-t0),flush=True)
print('largest log(R/R_ellipsoid) = %+.3e'%max(res))
