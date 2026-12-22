# Curated by Paata Ivanisvili
# for each d and s: LP over B0 (coefficient fixed 1) + few polynomial families k; report max margin and coefficients
import numpy as np, sys
from scipy.optimize import linprog
from mult import b0
from lpgen import Family, build, logM
taus=np.concatenate([np.geomspace(1e-3,0.05,8),np.linspace(0.06,12,500),np.linspace(12.05,150,400),np.geomspace(151,1e5,150)])
Ls=list(range(0,70))+[80,100,130,170,250,400,1000,3000,10000]
def run(s,d,ks):
    fams=[Family(1.0)]+[Family(k) for k in ks]
    A=build(fams,s,d,Ls,taus)   # row-normalised
    # sign of B0 column: Q proportional to 1-w or w-1
    a=A[:,0]; 
    # orient so that B0 has positive l=1 entries
    l1=slice(len(taus),2*len(taus))
    if a[l1].sum()<0: A[:,0]*=-1
    cs=np.abs(A).max(axis=0); An=A/cs
    # maximise delta: A x >= delta*W, x0 = 1 (B0 normalised)
    Lr=np.repeat(np.array(Ls),len(taus)); tr=np.tile(taus,len(Ls))
    W=(1+tr)**-2.0/(1+Lr)
    n=An.shape[1]
    r=linprog(np.r_[np.zeros(n),-1],A_ub=np.hstack([-An,W[:,None]]),b_ub=np.zeros(len(An)),
              A_eq=np.r_[1.0,np.zeros(n)][None,:],b_eq=[1.0],bounds=[(None,None)]*n+[(None,None)],method='highs-ds')
    if r.x is None: return None
    return r.x[-1], r.x[:-1]/cs*cs[0]
if __name__=="__main__":
    d=float(sys.argv[1]); ks=[float(k) for k in sys.argv[2].split(',')]
    for s in np.arange(float(sys.argv[3]),float(sys.argv[4])+1e-9,float(sys.argv[5]) if len(sys.argv)>5 else 0.5):
        r=run(s,d,ks)
        print('d',d,'s',round(s,3),'margin',None if r is None else '%.4g'%r[0],'coef',None if r is None else np.round(r[1],6),flush=True)
