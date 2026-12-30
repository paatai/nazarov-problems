# Curated by Paata Ivanisvili
# LP in the "Pick class": real zeros only, D(x)=d+nu(0,x)-s x/2pi in [0,1], u(0)=0, scale invariant extremality (C1): u<=log(1-x) x<0 ; u<=log(x-a) x>1 ; gap bound.
# maximise L=-sup_E u ; compare with log(4/|E|)
import numpy as np, sys
from scipy.optimize import linprog
def F(z):
    with np.errstate(all='ignore'):
        r=z*(np.log(np.abs(z))-1)
    return np.where(z==0,0,r)
def solve(E,s,d=None,R=8.,h0=.02,h1=.1,C1=True,gapb=True,show=False,left=True):
    e=np.unique(np.round(np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1.5,h0),np.arange(1.5,R+1+1e-9,h1)]),6)); a,b=e[:-1],e[1:]; w=b-a; n=len(a); lo,hi=e[0],e[-1]
    U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
    c=(lo+hi)/2; H=(hi-lo)/2
    def Uf(x): x=x-c; return (s/2/np.pi)*(-(F(H-x)+(H-x))-(F(H+x)+(H+x))+2*H*np.log(H))
    # variables: masses, d, t, const k (normalisation u(0)=0 by difference)
    zero=np.array([1e-9]); u0=U(zero)[0]; uf0=Uf(zero)[0]
    A=[];B=[]
    def le(x,bound,tcoef=0): # u(x)-u(0)<=bound + tcoef*t
        M=U(x)-u0; A.append(np.hstack([M,np.zeros((len(x),1)),-tcoef*np.ones((len(x),1))])); B.append(bound-(Uf(x)-uf0))
    aE=min(p for p,q in E); dl=sum(q-p for p,q in E)
    xE=np.unique(np.concatenate([np.linspace(p,q,max(3,int((q-p)/h0)*2+1)) for p,q in E]))+1e-7
    le(xE,np.zeros(len(xE)),1.)
    mid=(a+b)/2
    if C1:
        if left: x=mid[mid<aE-1e-9]; le(x,np.log(1-x)+1e-9)
        x=mid[mid>1]; le(x,np.log(x-aE))
        if gapb and len(E)==2:
            (p1,q1),(p2,q2)=E; x=mid[(mid>q1)&(mid<p2)]; le(x,np.log(dl*np.minimum((x-p1)/(q1-p1),(1-x)/(q2-p2))))
    # D constraints at nodes e: D(x)=d + nu(0,x) - s x/2pi
    k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
    A.append(np.hstack([Cum,np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(1+s*e/2/np.pi)
    A.append(np.hstack([-Cum,-np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(-s*e/2/np.pi)
    cost=np.zeros(n+2); cost[-1]=1.
    bd=[(0,None)]*n+[(0,1) if d is None else (d,d)]+[(None,None)]
    r=linprog(cost,A_ub=np.vstack(A),b_ub=np.concatenate(B),bounds=bd,method='highs')
    if r.status!=0: return None
    if show:
        print("   d=%.3f; density:"%r.x[n],[(round(float(mid[i]),2),round(float(r.x[i]/w[i]),2)) for i in range(n) if r.x[i]/w[i]>1e-2 and -2.5<mid[i]<3.5])
    return -r.fun, r.x[n]
if __name__=="__main__":
    for s in (1.,2.,3.):
        for dl in (.1,.3,.6):
            E=[(1-dl,1.)]; g=np.log(4/dl)
            out=[solve(E,s,d) for d in (0.,.1,.25,.5,.75)]; best=solve(E,s)
            print("s=%.0f delta=%.1f: L-log(4/delta) for d=0,.1,.25,.5,.75:"%(s,dl),[None if o is None else round(o[0]-g,3) for o in out]," best",round(best[0]-g,3),"at d=%.3f"%best[1],flush=True)
