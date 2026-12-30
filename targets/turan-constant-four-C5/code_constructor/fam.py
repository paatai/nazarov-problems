# Curated by Paata Ivanisvili
# (UB) and the pointwise sum for structured families; hull(E) = [0,1], L = 1 (hardest normalisation: b = min E). Quotient LHS/RHS, must be <= 1.
import numpy as np, sys, time
from rkl import *
def lists(m,S,rng):
    n=m+1; e=1e-3*S/m; j=np.arange(n)-(n-1)/2; h=n//2
    yield "progression", S*j/(n-1)
    yield "two atoms", np.where(np.arange(n)<h,-S/2,S/2)+e*(np.arange(n)-n/2)
    a=max(1,n//5); yield "two atoms 1:4", np.where(np.arange(n)<a,-S/2,S/2)+e*(np.arange(n)-n/2)
    yield "central atom + 2", np.concatenate([[-S/2],e*(np.arange(n-2)-n/2),[S/2]])
    yield "atom + 1", np.concatenate([[-S/2],S/2-e*np.arange(n-1)[::-1]])
    q=n//3; yield "three atoms", np.concatenate([-S/2+e*np.arange(q),e*np.arange(n-2*q),S/2-e*np.arange(q)])
    yield "arcsine", S/2*np.cos(np.pi*(np.arange(n)+.5)/n)/np.cos(np.pi*.5/n)
    x=np.sort(rng.random(n)); yield "random", S*((x-x[0])/(x[-1]-x[0])-.5)
def zeros(m,rng):
    k=np.arange(m); e=1e-3
    yield "all at 1", 1-1e-4-e/ m*k*5
    yield "all at 0", 1e-4+e/m*k*5
    yield "all at 1/2", .5+e/m*(k-m/2)*5
    h=m//2; yield "0 and 1", np.where(k<h,2e-4+5*e/m*k,1-2e-4-5*e/m*(k-h))
    h=max(1,m//5); yield "0 and 1, 1:4", np.where(k<h,2e-4+5*e/m*k,1-2e-4-5*e/m*(k-h))
    yield "equilibrium", .5-.5*np.cos(np.pi*(k+.5)/m)
    yield "uniform", (k+.5)/m
    yield "random", np.sort(rng.random(m)*.998+.001)
    yield "0,1/2,1", np.concatenate([2e-4+5*e/m*np.arange(m//3),.5+5*e/m*np.arange(m-2*(m//3)),1-2e-4-5*e/m*np.arange(m//3)])
if __name__=="__main__":
    rng=np.random.default_rng(1); setprec(int(sys.argv[3])); E=eval(sys.argv[4]) if len(sys.argv)>4 else [(0,1)]
    for m in eval(sys.argv[1]):
        for s in eval(sys.argv[2]):
            rows=[]; t0=time.time()
            for nl,lam in lists(m,s*m,rng):
                for nz,T in zeros(m,rng):
                    for top in (True,False):
                        try: u,p,cap=ub(np.array(lam),np.array(T),E,top,N=40)
                        except Exception as ex: print("fail",nl,nz,ex); continue
                        rows.append((u,p,nl,nz,top))
            rows.sort(key=lambda r:-r[0]); pp=sorted(rows,key=lambda r:-r[1])
            print("m=%d s=%.2f: worst (UB) %.4f (%s; zeros %s) | 2nd %.4f (%s; %s) || worst pointwise %.4f (%s; zeros %s) [%.0fs]"%(m,s,rows[0][0],rows[0][2],rows[0][3],rows[2][0],rows[2][2],rows[2][3],pp[0][1],pp[0][2],pp[0][3],time.time()-t0),flush=True)
