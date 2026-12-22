# Curated by Paata Ivanisvili.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
from scipy.linalg import eigh
def herm(N,x):
    x=np.asarray(x,float); H=np.zeros((N+1,)+x.shape); H[0]=1
    if N>0: H[1]=x
    for n in range(1,N): H[n+1]=(x*H[n]-np.sqrt(n)*H[n-1])/np.sqrt(n+1)
    return H
def nodes(p,D,m=None):
    """nodes and weights (probability) for E|f|^p, deg f<=D"""
    if p%2==0 and m is None:
        k=int(p*D/2)+2; k=max(k,8)
        if k<=180:
            x,w=hermegauss(k); return x,w/w.sum()
    L=np.sqrt(2*max(D,1)*p/2)*1.0+9+np.sqrt(2*D); M=m or 6001
    # composite Gauss-Legendre
    xg,wg=np.polynomial.legendre.leggauss(8); K=M//8; e=np.linspace(-L,L,K+1); h=(e[1]-e[0])/2
    x=(e[:-1,None]+h+h*xg[None,:]).ravel(); w=np.tile(wg*h,K)*np.exp(-x*x/2)/np.sqrt(2*np.pi); return x,w
class OneD:
    def __init__(s,p,d,D,t,m=None):
        s.p,s.d,s.D,s.t=p,d,D,t; s.x,s.w=nodes(p,D,m); s.H=herm(D,s.x)
        s.V=s.H[d:]; s.lev=np.arange(d,D+1); s.S=np.exp(-t*(s.lev-d)) if np.isfinite(t) else (s.lev==d)*1.0
        s.sc=(s.w@np.abs(s.V.T)**p)**(1/p)      # L^p sizes
        s.VV=s.V/s.sc[:,None]
    def val(s,a,grad=True):
        p=s.p; f=a@s.VV; g=(a*s.S)@s.VV
        af=np.abs(f); ag=np.abs(g); F=s.w@af**p; G=s.w@ag**p
        v=(np.log(G)-np.log(F))/p
        if not grad: return v
        gr=(s.S*(s.VV@(s.w*ag**(p-1)*np.sign(g))))/G-(s.VV@(s.w*af**(p-1)*np.sign(f)))/F
        return v,gr
    def opt(s,starts=12,seed=0,ext=None):
        rng=np.random.default_rng(seed); best=(-np.inf,None); n=len(s.lev); vals=[]
        S0=[np.eye(n)[0]] + ([ext/ np.linalg.norm(ext)] if ext is not None else [])
        for k in range(starts):
            if k<len(S0): a=S0[k].copy()+1e-3*rng.standard_normal(n)
            else: a=rng.standard_normal(n)*np.exp(-rng.random()*2*np.arange(n)/n*3)
            r=minimize(lambda a:tuple(-z for z in s.val(a/np.linalg.norm(a))) if False else s._f(a),a,jac=True,method='L-BFGS-B',options=dict(maxiter=3000,ftol=1e-16,gtol=1e-11))
            vals.append(-r.fun)
            if -r.fun>best[0]: best=(-r.fun,r.x/np.linalg.norm(r.x))
        s.best=best; s.vals=np.sort(vals)[::-1]; return best
    def _f(s,a):
        v,g=s.val(a); return -v,-g
    def local(s,a,jmax=None):
        """top eigenvalue of the second variation pencil for perturbations kappa(x1) h_beta(x'), |beta|=j; normalised so that 1 = neutral"""
        p=s.p; f=a@s.VV; g=(a*s.S)@s.VV; F=s.w@np.abs(f)**p; G=s.w@np.abs(g)**p
        wf=s.w*np.abs(f)**(p-2)/F; wg=s.w*np.abs(g)**(p-2)/G; out=[]
        for j in range(1,(jmax or s.D)+1):
            lo=max(0,s.d-j); hi=s.D-j
            if hi<lo: break
            K=s.H[lo:hi+1]; lv=np.arange(lo,hi+1)+j-s.d
            q=np.exp(-s.t*lv) if np.isfinite(s.t) else (lv==0)*1.0
            sc=np.sqrt((K*K)@wf); K=K/sc[:,None]
            A=(K*q[:,None]*wg)@(K*q[:,None]).T; B=(K*wf)@K.T
            ev=eigh(A,B,eigvals_only=True); out.append((j,ev[-1],ev[-2] if len(ev)>1 else np.nan))
        return out
