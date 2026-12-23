# Curated by Paata Ivanisvili
import sys,time; sys.path.insert(0,'.')
from formulas import *
d,q=int(sys.argv[1]),int(sys.argv[2]); ts=[float(x) for x in sys.argv[3:]]
L=[int(x) for l in open(f'../code/thresholds_{d}.txt') if l[0]!='#' for x in l.split()]; th=[c/1000 for c in L[1:]]; M=Model(d,q,th)
x=np.ones(4*M.J+1); x[~M.live]=0; t0=time.time()
for t in ts:
    n=0; old=None
    for it in range(20000):
        z=M.G(x,t); dx=z-x; s=np.max(np.abs(dx)); x=z; n+=1
        if s<1e-10: break
        if it%20==19 and old is not None:
            r=min(0.985,s/old) if old>0 else 0
            if 0<r<1 and s>1e-9: x=np.clip(x+r/(1-r)*dx,0,1)
        old=s
    # check the residual and that x is the largest solution is not decided here (floating point only)
    print('t=%.5f iterations %d residual %.1e component e %.5f spectral radius %.4f  (%.0f s)'%(t,n,np.max(np.abs(M.G(x,t)-x)),x[-1],radius(M,x,t),time.time()-t0),flush=True)
