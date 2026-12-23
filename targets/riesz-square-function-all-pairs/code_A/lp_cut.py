# Curated by Paata Ivanisvili
# LP with cutting planes: violated points of a fine validation grid are added until the solution is nonnegative there.
import numpy as np, sys, time, json
from lpgen import Family, build
from lp_run import config
from scipy.optimize import linprog

def fine_grid(s,d):
    D=d if np.isfinite(d) else 4*s+8
    tmax=4*D+40
    taus=np.concatenate([np.geomspace(1e-4,0.05,12),np.linspace(0.06,6,300),np.linspace(6.05,tmax,int(12*D)+200),np.geomspace(tmax*1.01,1e5,60)])
    Ls=list(range(0,int(3*D)+20))+[int(x) for x in np.geomspace(3*D+25,1e5,25)]
    return taus,sorted(set(Ls))

def solve_cut(s,d,name,maxit=40,eps_other=1e-3,verbose=True,fams=None):
    if fams is None:
        ks,lams=config(name,s); fams=[Family(1.0)]+[Family(k,lams=lams) for k in ks]
        fams=[f for f in fams if f.ns.shape[1]>0]
    tf,Lf=fine_grid(s,d)
    AF=build(fams,s,d,Lf,tf)            # rows normalised by the row maximum
    cs=np.abs(AF).max(axis=0)+1e-300; AF=AF/cs
    Lr=np.repeat(np.array(Lf),len(tf)); tr=np.tile(tf,len(Lf))
    WF=np.where(Lr==1,1.0,eps_other/(1.0+Lr)**2)*(1+tr)**-6.0
    n=AF.shape[1]
    # initial active set: coarse subset
    act=np.zeros(len(AF),bool)
    ti=np.searchsorted(tf,np.concatenate([[1e-3,0.03],np.linspace(0.1,tf[tf<300].max(),60),np.geomspace(300,9e4,15)]))
    ti=np.unique(np.clip(ti,0,len(tf)-1))
    for a in range(len(Lf)):
        if Lf[a]<=int(1.5*(d if np.isfinite(d) else 4*s+8))+10 or a%3==0: act[a*len(tf)+ti]=True
    t0=time.time()
    for it in range(maxit):
        idx=np.where(act)[0]
        r=linprog(np.r_[np.zeros(n),-1],A_ub=np.hstack([-AF[idx],WF[idx][:,None]]),b_ub=np.zeros(len(idx)),
                  bounds=[(-1,1)]*n+[(None,None)],method='highs-ds',options=dict(time_limit=600))
        if r.x is None: print(json.dumps(dict(s=s,d=float(d),config=name,it=it,status=int(r.status)))); return None
        x=r.x[:-1]; b=AF@x; viol=b< -1e-12
        if verbose: print(json.dumps(dict(s=s,d=float(d),config=name,ncol=n,it=it,nact=len(idx),delta=float(r.x[-1]),
                         min=float(b.min()),nviol=int(viol.sum()),t=round(time.time()-t0,1))),flush=True)
        if r.x[-1]<=1e-9: return None
        if viol.sum()==0: break
        # add violated local minima
        bb=b.reshape(len(Lf),len(tf)); new=np.zeros_like(act)
        for a in range(len(Lf)):
            row=bb[a]; loc=np.where((row<0)&(row<=np.r_[row[1:],np.inf])&(row<=np.r_[np.inf,row[:-1]]))[0]
            new[a*len(tf)+loc]=True
        act|=new
    # report the smallest ratio b/W at l=1 and positivity
    res=dict(s=s,d=float(d),config=name,ok=bool(viol.sum()==0),delta=float(r.x[-1]),min=float(b.min()))
    print('RESULT',json.dumps(res),flush=True)
    return fams,x/cs,res

if __name__=="__main__":
    s=float(sys.argv[1]); d=float(sys.argv[2]) if sys.argv[2]!='inf' else np.inf
    for name in sys.argv[3].split(','): solve_cut(s,d,name)
