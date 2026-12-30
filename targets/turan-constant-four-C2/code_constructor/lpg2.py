# Curated by Paata Ivanisvili
# LP with growth constraints only (no zero count), with growth constraints also outside of the window
import numpy as np, sys
from crit import build
from crit2 import umat
from scipy.optimize import linprog
def solve(a,s,nE=40,no=50,W=None,cnt=False,rho=None):
    P=build(a,s,nE=nE,no=no,**({} if W is None else dict(L=W))); t=P['t'];n=P['n'];d=P['d'];bg=s/2/np.pi;mid=(t[:-1]+t[1:])/2
    X=max(abs(t[0]),t[-1]); far=np.geomspace(1.02*X,50*X,40)
    U0=umat(P,np.array([0.0]))[0]; f=lambda x:umat(P,x)-U0[None,:]; inE=(mid>a)&(mid<1); xl=np.concatenate([mid[mid<a],-far]); xr=np.concatenate([mid[mid>1],far])
    z=lambda k:np.zeros((k,1))
    A=[np.hstack([-np.eye(n),z(n)]),np.hstack([f(xl),z(len(xl))]),np.hstack([f(xr),z(len(xr))]),np.hstack([f(mid[inE]),np.ones((inE.sum(),1))]),np.hstack([np.ones((1,n)),z(1)])]
    h=[bg*d,np.log(1-xl),np.log(xr-a),np.zeros(inE.sum()),[1.0]]
    if cnt:   # S in [c,c+1]: all interval sums between -1 and 1 -> use extra variable
        pass
    Aeq=beq=None
    if rho is not None: Aeq=np.hstack([P['A0'][None,:],z(1)]); beq=[-rho]
    o=np.zeros(n+1); o[-1]=-1
    r=linprog(o,A_ub=np.vstack(A),b_ub=np.concatenate(h),A_eq=Aeq,b_eq=beq,bounds=[(None,None)]*(n+1),method='highs')
    if r.status!=0: return None,None,None
    e=r.x[:n]; c=np.concatenate([[0],np.cumsum(e)]); return -r.fun,e[(mid>0)&(mid<1)].sum()+0*bg,(c.max()-c.min())
if __name__=="__main__":
    for dl in [float(x) for x in sys.argv[1].split(',')]:
        l4=np.log(4/dl); a=1-dl; g=np.log((1+np.sqrt(a))/(1-np.sqrt(a))); out=[]
        for s in [float(x) for x in sys.argv[2].split(',')]:
            L,m1,osc=solve(a,s); out.append("s=%.2g: %s"%(s,"fail" if L is None else "%+.3f (osc %.2f)"%(L-l4,osc)))
        print("delta=%.2f log(4/d)=%.4f g-log(4/d)=%.4f |"%(dl,l4,g-l4)," ".join(out),flush=True)
