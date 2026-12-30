# Curated by Paata Ivanisvili
# direct test of the exponent: L(S,Sigma) = log(1/delta(S,Sigma)) against the interval pair with the same T = |S||Sigma|.
# part 1: double precision, T = 8, adversarial search;  part 2: ball arithmetic linear algebra (python-flint) for larger T
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
def nnodes(om,L):
    """number of Gauss nodes for exp(i om s), |s|<=1, with error about e^-L"""
    n=int(om/2)+6
    while 2*n*np.log(4*n/(np.e*om))<L: n+=2
    return n
GL={}
def gl(n):
    if n not in GL: GL[n]=leggauss(n)
    return GL[n]
def nodes(G,om):
    X=[];W=[]
    for a,b in G:
        n=nnodes(np.pi*(b-a)*om,40.); x,w=gl(n); X.append((a+b)/2+(b-a)/2*x); W.append(w*(b-a)/2)
    return np.concatenate(X),np.concatenate(W)
def L(S,Sig):
    hs=S[-1][1]-S[0][0]; hg=Sig[-1][1]-Sig[0][0]; x,w=nodes(S,hg); y,v=nodes(Sig,hs)
    K=np.sqrt(w)[:,None]*np.exp(-2j*np.pi*np.outer(x-x.mean(),y-y.mean()))*np.sqrt(v)[None,:]
    s=np.linalg.svd(K,compute_uv=False)[0]; return -np.log(max(1-s*s,1e-16))
def build(l,g,tot):
    l=np.array(l)/np.sum(l)*tot; p=0;G=[]
    for i in range(len(l)): G.append((p,p+l[i])); p+=l[i]+(g[i] if i<len(g) else 0)
    return G
if __name__=='__main__':
    rng=np.random.default_rng(3); t0=time.time(); T=8.; L0=L([(0,1)],[(0,T)]); print('interval, T=8: log(1/delta) = %.5f, pi T = %.5f'%(L0,np.pi*T)); res=[]
    for J in (1,2,3,4,5):
        best=(-99,)
        for tr in range(14):
            z=np.concatenate([rng.uniform(-3,0,J),rng.uniform(-4,0,J-1),[rng.uniform(-3,0),rng.uniform(-4,0)]])
            def f(z):
                z=np.clip(z,-9,1.2); S=build(np.exp(z[:J]),np.exp(z[J:2*J-1]),1.); Sig=build([1,np.exp(min(z[-2],0))],[T*np.exp(z[-1])],T)
                return -(L(S,Sig)-L0)
            r=minimize(f,z,method='Nelder-Mead',options=dict(maxiter=160)); 
            z=np.clip(r.x,-9,1.2); gaps=(np.exp(z[J:2*J-1]).sum(),np.exp(z[-1]))
            if -r.fun>best[0]: best=(-r.fun,gaps)
            a0=-f(np.concatenate([rng.uniform(-3,0,J),rng.uniform(-4,0,J-1),[rng.uniform(-3,0),rng.uniform(-4,0)]])); res.append(a0)
        print('J=%d: largest L - L_interval after the search %.6f (total gaps of S, gap of Sigma/T: %s)'%(J,best[0],best[1]),flush=True)
    print('random pairs: largest L - L_interval %.4f, median %.3f; time %.0f s'%(max(res),np.median(res),time.time()-t0))
