# Curated by Paata Ivanisvili
# best of: LS(E), discard E_+ (interval E_-), discard E_- ; excess over log(4/|E|), as function of delta (maximised over two-interval sets)
import numpy as np
from leak import data
from scipy.optimize import minimize
def ex(a,b,c,full=False):
    d=b-a+1-c; g0,w0,gm=data(a,b,c); L=np.log(4/d)
    LS=g0+w0*gm; r1=(b-a)/b; D1=np.arccosh(2/r1-1); D2=np.arccosh(2/(1-c)-1)
    v=min(LS,D1,D2)-L
    return (v,LS-L,D1-L,D2-L) if full else v
def par(z,d):
    r=1/(1+np.exp(-z[0])); g=(1-d)*1/(1+np.exp(-z[1])); c=1-d*r; b=c-g; a=b-d*(1-r); return a,b,c
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for d in (.001,.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95):
        best=(-9,)
        for it in range(40):
            z0=np.array([rng.uniform(-5,2),rng.uniform(-8,1)+np.log(d)*rng.random()])
            f=lambda z:-ex(*par(z,d)) if abs(z).max()<16 else 9.
            try: R=minimize(f,z0,method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-8,maxiter=400))
            except Exception: continue
            if -R.fun>best[0]: best=(-R.fun,par(R.x,d))
        a,b,c=best[1]; print("delta=%.3f max excess %.4f  constant 4*%.4f ; r=E_+/E=%.4f gap/|E|=%.4f"%(d,best[0],np.exp(best[0]),(1-c)/d,(c-b)/d),np.round(ex(a,b,c,True),4),flush=True)
