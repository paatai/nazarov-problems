# Curated by Paata Ivanisvili
# LP: B0 + sum_j eps_j B^{(k_j)}, k_j in (2,3), Q normalised by Re Q(k-i tau)=tau^2/2, eps_j>=0.  absolute normalisation.
import numpy as np, sys
from scipy.optimize import linprog
from mult import b0, mult, Qk23, Mk
taus=np.concatenate([np.geomspace(1e-4,0.05,10),np.linspace(0.06,15,700),np.linspace(15.05,250,500),np.geomspace(251,1e5,120)])
Ls=list(range(0,90))+[100,130,170,250,400,1000,3000,10000]
def run(s,d,ks):
    rows=[];rhs=[]
    for l in Ls:
        nrm=np.abs(Mk(l,taus,1.0,s,d))*np.minimum(taus,1.0)*2   # scale ~ |M1| tau near 0, |M1| at large tau
        a=b0(l,taus,s,d)/nrm
        cols=np.array([mult(l,taus,k,Qk23(k),s,d)/nrm for k in ks]).T
        w=np.minimum(1.0,1.0/taus)  # demanded margin profile (relative)
        rows.append(np.hstack([-cols,w[:,None]])); rhs.append(a)
    A=np.vstack(rows); b=np.concatenate(rhs)
    n=len(ks)
    r=linprog(np.r_[np.zeros(n),-1],A_ub=A,b_ub=b,bounds=[(0,None)]*n+[(None,None)],method='highs-ds')
    if r.x is None: return None
    return r.x[-1], r.x[:-1]
if __name__=="__main__":
    d=float(sys.argv[1]); ks=[float(k) for k in sys.argv[2].split(',')]
    for s in [float(x) for x in sys.argv[3].split(',')]:
        r=run(s,d,ks); print('d',d,'s',s,'margin','%.3g'%r[0],'eps',np.round(r[1],5),flush=True)
