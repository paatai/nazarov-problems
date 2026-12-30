# Curated by Paata Ivanisvili
# sup over inner functions O for one junction at tau (pieces tau+c, c-tau; c = 1/2, area B): is 1 - lambda smaller than delta_0 by an exponential factor?
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
def setup(tau,B,c=.5,nt=26,ny=110):
    x,w=leggauss(nt); a1=tau+c;a2=c-tau
    t1=(-c+tau)/2+a1/2*x; t2=(tau+c)/2+a2/2*x
    y,v=leggauss(ny); y=B/2*y; v=B/2*v
    E1=np.exp(-2j*np.pi*np.outer(y,t1))*np.sqrt(v)[:,None]*np.sqrt(a1/2*w)[None,:]
    E2=np.exp(-2j*np.pi*np.outer(y,t2))*np.sqrt(v)[:,None]*np.sqrt(a2/2*w)[None,:]
    # reduce E1,E2 to orthonormal column spaces: work with the Gram matrix on the t-side
    return y,E1,E2
def delta(y,E1,E2,O):
    M=np.concatenate([E1,O[:,None]*E2],axis=1)
    G=np.eye(M.shape[1])-M.conj().T @ M
    return np.linalg.eigvalsh((G+G.conj().T)/2)[0]
if __name__=="__main__":
    rng=np.random.default_rng(3); t0=time.time()
    for tau in [-.25,-.4]:
        for B in [4.,6.,8.]:
            y,E1,E2=setup(tau,B); d0=delta(y,E1,E2,np.ones(len(y),complex)); best=(d0,None)
            for deg in [1,2,3,4]:
                for tr in range(10):
                    def O(p):
                        s=1.0*np.ones(len(y),complex)*np.exp(1j*p[-1])
                        for k in range(deg):
                            w=p[k]-1j*(.25+np.exp(min(p[deg+k],5))); s=s*(y-w)/(y-np.conj(w))
                        return s
                    p0=np.concatenate([rng.normal(0,B/3,deg),rng.normal(0,1,deg),[rng.uniform(0,6.28)]])
                    f=lambda p: np.log(max(delta(y,E1,E2,O(p)),1e-17))
                    r=minimize(f,p0,method="Nelder-Mead",options=dict(maxiter=600,xatol=1e-4,fatol=1e-6))
                    if np.exp(r.fun)<best[0]: best=(np.exp(r.fun),(deg,np.round(r.x,3).tolist()))
            print("tau",tau,"B",B,"delta0 %.3e"%d0,"best %.3e"%best[0],"ratio %.4f"%(best[0]/d0),best[1],round(time.time()-t0),"s",flush=True)
