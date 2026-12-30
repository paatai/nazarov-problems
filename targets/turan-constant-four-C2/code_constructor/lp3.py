# Curated by Paata Ivanisvili
# LP3: unconditional growth-only bound: u(0)=0, u<=0 on [0,1], u<=-L on E, u<=g_[0,1](x) outside (exact interval theorem), type s/2.  maximise L.
import numpy as np, sys
from crit import build
from crit2 import umat
from scipy.optimize import linprog
g01=lambda x:np.arccosh(np.abs(2*x-1))
def solve3(E,s,nE=40,no=50,a0=None):
    a=E[0][0]; P=build(a if a>0 else 1e-3,s,nE=nE,no=no); t=P['t'];n=P['n'];d=P['d'];bg=s/2/np.pi;mid=(t[:-1]+t[1:])/2
    X=max(abs(t[0]),t[-1]); far=np.geomspace(1.02*X,50*X,40)
    U0=umat(P,np.array([0.0]))[0]; f=lambda x:umat(P,x)-U0[None,:]
    inE=np.zeros(n,bool)
    for p,q in E: inE|=(mid>p)&(mid<q)
    inO=(mid>0)&(mid<1)&~inE; xo=np.concatenate([mid[mid<0],-far,mid[mid>1],far]); z=lambda k:np.zeros((k,1))
    A=[np.hstack([-np.eye(n),z(n)]),np.hstack([f(xo),z(len(xo))]),np.hstack([f(mid[inO]),z(inO.sum())]),np.hstack([f(mid[inE]),np.ones((inE.sum(),1))]),np.hstack([np.ones((1,n)),z(1)])]
    h=[bg*d,g01(xo),np.zeros(inO.sum()),np.zeros(inE.sum()),[1.0]]
    o=np.zeros(n+1); o[-1]=-1
    r=linprog(o,A_ub=np.vstack(A),b_ub=np.concatenate(h),bounds=[(None,None)]*(n+1),method='highs')
    return None if r.status!=0 else -r.fun
if __name__=="__main__":
    for dl in (.3,.5,.7,.8,.9,.95,.99):
        l4=np.log(4/dl); a=1-dl; g=np.log((1+np.sqrt(a))/(1-np.sqrt(a))); r=l4/g
        print("delta=%.2f  fill range s<=%.2f |"%(dl,2.19*(r-1))," ".join("s=%g:%+.3f"%(s,(solve3([(a,1.)],s) or 9)-l4) for s in (.1,.5,1,2,3,5,8)),flush=True)
