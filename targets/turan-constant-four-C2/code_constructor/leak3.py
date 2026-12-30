# Curated by Paata Ivanisvili
# CORRECTED: two intervals, one-sided costs c = max_y min(g_{E_-}(y), g_{E_+}(y)); best of LS / discard
import numpy as np
from leak import data
from scipy.optimize import minimize, brentq
g1=lambda dist,L:np.arccosh(1+2*dist/L)
def ex(a,b,c,full=False):
    d=b-a+1-c; g0,w0,gm=data(a,b,c); L=np.log(4/d); A=b-a; B=1-c; g=c-b
    # crossing dist x/A=(g-x)/B
    x=g*A/(A+B); cost=g1(x,A)
    LS=g0+w0*cost; D1=np.arccosh(2*b/A-1); D2=np.arccosh(2/B-1); v=min(LS,D1,D2)-L
    return (v,LS-L,D1-L,D2-L,cost) if full else v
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
            if np.isfinite(R.fun) and -R.fun>best[0]: best=(-R.fun,par(R.x,d))
        a,b,c=best[1]; print("delta=%.3f max excess %.4f constant 4*%.4f ; r=%.4f gap/|E|=%.4f"%(d,best[0],np.exp(best[0]),(1-c)/d,(c-b)/d),np.round(ex(a,b,c,True),4),flush=True)
