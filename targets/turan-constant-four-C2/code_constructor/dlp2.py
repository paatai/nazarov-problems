# Curated by Paata Ivanisvili
# as dlp.py, with the additional constraint nu(conv E) >= 1 (extremal functions have m zeros in conv E); optional removal condition
import numpy as np
from scipy.optimize import linprog
from dlp import F
def solve(E,s,R=8.,h0=.02,h1=.1,C1=True,mass=True,T1=None,show=False,d=None):
    e=np.unique(np.round(np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1.5,h0),np.arange(1.5,R+1+1e-9,h1)]),6)); a,b=e[:-1],e[1:]; w=b-a; n=len(a); lo,hi=e[0],e[-1]
    U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
    c=(lo+hi)/2; H=(hi-lo)/2
    def Uf(x): x=x-c; return (s/2/np.pi)*(-(F(H-x)+(H-x))-(F(H+x)+(H+x))+2*H*np.log(H))
    zero=np.array([1e-9]); u0=U(zero)[0]; uf0=Uf(zero)[0]; A=[];B=[]
    def le(x,bound,tcoef=0): A.append(np.hstack([U(x)-u0,np.zeros((len(x),1)),-tcoef*np.ones((len(x),1))])); B.append(bound-(Uf(x)-uf0))
    aE=min(p for p,q in E); dl=sum(q-p for p,q in E); mid=(a+b)/2
    xE=np.unique(np.concatenate([np.linspace(p,q,max(3,int((q-p)/h0)*2+1)) for p,q in E]))+1e-7
    le(xE,np.zeros(len(xE)),1.)
    if C1:
        x=mid[mid<aE-1e-9]; le(x,np.log(1-x)+1e-9); x=mid[mid>1]; le(x,np.log(x-aE))
        if len(E)==2:
            (p1,q1),(p2,q2)=E; x=mid[(mid>q1)&(mid<p2)]; le(x,np.log(dl*np.minimum((x-p1)/(q1-p1),(1-x)/(q2-p2))))
    k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
    A.append(np.hstack([Cum,np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(1+s*e/2/np.pi)
    A.append(np.hstack([-Cum,-np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(-s*e/2/np.pi)
    if mass: A.append(np.concatenate([-((mid>aE-1e-9)&(mid<1+1e-9)).astype(float),[0,0]])[None]); B.append(np.array([-1.]))
    if T1 is not None: # u(y0)-u(0) >= -log(4/(1-aE))
        y=np.array([T1]); A.append(-np.hstack([U(y)-u0,np.zeros((1,2))])); B.append(np.log(4/(1-aE))+(Uf(y)-uf0))
    cost=np.zeros(n+2); cost[-1]=1.; bd=[(0,None)]*n+[(0,1) if d is None else (d,d)]+[(None,None)]
    r=linprog(cost,A_ub=np.vstack(A),b_ub=np.concatenate(B),bounds=bd,method='highs')
    if r.status!=0: return None
    if show: print("   d=%.3f; density:"%r.x[n],[(round(float(mid[i]),2),round(float(r.x[i]/w[i]),2)) for i in range(n) if r.x[i]/w[i]>1e-2 and -3<mid[i]<3.5])
    return -r.fun, r.x[n]
if __name__=="__main__":
    for s in (.5,1.,2.,3.):
        for dl in (.1,.3,.6,.9):
            E=[(1-dl,1.)]; g=np.log(4/dl); r1=solve(E,s); r0=solve(E,s,C1=False)
            print("s=%.1f delta=%.1f interval: with C1+mass: L-log(4/delta)=%s, mass only: %s"%(s,dl,None if r1 is None else np.round((r1[0]-g,r1[1]),3),None if r0 is None else np.round((r0[0]-g,r0[1]),3)),flush=True)
