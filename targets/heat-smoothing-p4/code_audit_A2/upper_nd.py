# Curated by Paata Ivanisvili.
# Audit A2: upper bounds for the best constant in dimension m (p=4): local minimization of E f^3 Lf/E f^4 over all f on R^m with degrees in [d,D] (exact Gauss-Hermite quadrature, floating point).
# usage: upper_nd.py d D m starts
import sys,itertools,time
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
def herm(N,x):
    H=np.zeros((N+1,len(x))); H[0]=1; H[1]=x
    for n in range(1,N): H[n+1]=(x*H[n]-np.sqrt(n)*H[n-1])/np.sqrt(n+1)
    return H
def run(d,D,m,starts,seed=0,parity=True):
    q=2*D+1; x,w=hermegauss(q); w=w/w.sum(); H=herm(D,x)
    idx=[a for a in itertools.product(range(D+1),repeat=m) if d<=sum(a)<=D and (not parity or (sum(a)-d)%2==0)]
    # symmetry x->-x of the grid: with fixed parity of f all even products need half of the grid only
    g=np.array(list(itertools.product(range(q),repeat=m))); half=g[:,0]>=(q-1)//2 if parity else np.ones(len(g),bool); g=g[half]; W=np.prod(w[g],axis=1); W=np.where(g[:,0]==(q-1)//2,W,2*W) if parity else W; W/=W.sum()
    V=np.ones((len(idx),len(g)))
    for r in range(m): V*=H[[a[r] for a in idx]][:,g[:,r]]
    lev=np.array([sum(a) for a in idx],float); rng=np.random.default_rng(seed)
    def fun(c):
        f=c@V; h=(c*lev)@V; f3=W*f**3; F=f3@f; N=f3@h; r=N/F
        return r,(3*(V@(W*f*f*h))+lev*(V@f3)-4*r*(V@f3))/F
    vals=[]
    for s in range(starts):
        c=rng.standard_normal(len(idx))*3.0**(-(lev-d)/2); z=minimize(fun,c/np.linalg.norm(c),jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxcor=30,ftol=1e-15,gtol=1e-9)); vals.append((z.fun,s,z.x))
    vals.sort(key=lambda z:z[0]); c=vals[0][2]; c=c/np.abs(c).max(); top=sorted(((abs(v),i,round(float(v),3)) for i,v in zip(idx,c)),reverse=True)[:8]
    return vals[0][0],[round(v[0],5) for v in vals[:5]],[(i,v) for _,i,v in top],len(idx)
if __name__=="__main__":
    d,D,m,st=map(int,sys.argv[1:5]); T=time.time(); v,five,top,n=run(d,D,m,st); print("degrees [%d,%d], m=%d (%d unknowns): smallest ratio %.6f, /d = %.5f; best five %s; largest coefficients %s (%.0f s)"%(d,D,m,n,v,v/d,five,top,time.time()-T),flush=True)
