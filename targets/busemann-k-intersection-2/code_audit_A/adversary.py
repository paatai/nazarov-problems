"""Audit: adversarial search for violations of Theorem A' (signed f allowed), local ascent of A=l^2 g^{beta/n} from random starts.
(1) plane, n=2, all even f (Fourier series up to order 2*J); (2) zonal f in R^5, k=2 and R^7, k=3; f signed or positive.
Also the corollary of Beckner/Lieb (audit remark): gamma_{2j} m_j^2 < 1 for all 0<k<n/2, j>=1, which gives A3 for all 0<k<n/2."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln
from revolution_52 import Rev
rng=np.random.default_rng(7)
class Plane:
    def __init__(s,k,J=24,Q=256):
        n=2; s.n,s.k,s.beta=n,k,n-2*k; b=s.beta; p=2*np.pi*np.arange(Q)/Q; j=np.arange(J)
        s.m=(-1.)**j*np.exp(gammaln(j+k/2)+gammaln((n-k)/2)-gammaln(j+(n-k)/2)-gammaln(k/2))
        s.c=np.array([np.prod([(i-b/2)/(i+(n+b)/2) for i in range(jj)]) for jj in range(2*J)])*(-1.)**np.arange(2*J)
        s.C=np.array([np.cos(2*jj*p) for jj in j]); s.S=np.array([np.sin(2*jj*p) for jj in j]); s.p=p
    def A(s,x,pos):
        J=len(x)//2; a,b=np.r_[1.,x[:J]],np.r_[0.,x[J:]]; f=a@s.C[:J+1]+b@s.S[:J+1]
        if pos: f=np.exp(f*(s.n-s.k)-1)
        F=np.fft.rfft(f)/len(f); M=np.zeros(len(F)); M[0:2*len(s.m):2]=s.m; L=np.fft.irfft(F*M*len(f),len(f)); l2=np.mean(abs(L)**(s.n/s.k))**(2*s.k/s.n)
        H=np.fft.rfft(f*f)/len(f); M=np.zeros(len(H)); q=min(len(s.c),(len(H)+1)//2); M[0:2*q:2]=s.c[:q]; Gf=np.fft.irfft(H*M*len(f),len(f))
        if Gf.min()<=0: return 0.
        return l2*np.mean(Gf**(-s.n/s.beta))**(s.beta/s.n)
def ascend(fun,dim,starts,amp):
    best=[]
    for i in range(starts):
        r=minimize(lambda x:-fun(x),rng.normal(size=dim)*amp/np.r_[1:dim+1]**.5,method='BFGS',options=dict(maxiter=60)); best.append(-r.fun)
    return np.array(best)
if __name__=='__main__':
    for k in(.25,.5,.75):
        P=Plane(k)
        for pos in(True,False):
            b=ascend(lambda x:P.A(x,pos),10,12,.5); print(f"plane k={k} beta={P.beta} {'bodies' if pos else 'signed f'}: ascents end at max {b.max():.9f}, all {np.round(np.sort(b)[::-1][:6],6)}",flush=True)
    for n,k in((5,2),(7,3)):
        s=Rev(n,k,J=40,Q=240)
        for pos in(True,False):
            def fun(x):
                u=np.r_[1.,x]@s.Y[:len(x)+1]; f=np.exp(np.clip((n-k)*(u-1),-60,60)) if pos else u; return s.quant(f=f)['A']
            b=ascend(fun,6,8,.5); print(f"zonal ({n},{k}) {'bodies' if pos else 'signed f'}: ascents end at max {b.max():.9f}, all {np.round(np.sort(b)[::-1][:6],6)}",flush=True)
    worst=0
    for n in range(2,41):
        for k in np.linspace(1e-3,n/2-1e-3,60):
            N=n-1; q=n/k; j=np.arange(1,200); l=2*j
            lg=gammaln(N/q)+gammaln(l+N*(1-1/q))-gammaln(N*(1-1/q))-gammaln(l+N/q)+2*(gammaln(j+k/2)+gammaln((n-k)/2)-gammaln(j+(n-k)/2)-gammaln(k/2)) if N>0 else 0
            worst=max(worst,np.exp(lg).max())
    print(f"max over n=2..40, 0<k<n/2, 1<=j<200 of gamma_(2j) m_j^2 = {worst:.6f} (<1: A3 follows from the sharp Sobolev/HLS inequality on S^(n-1))")
