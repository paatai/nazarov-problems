# Curated by Paata Ivanisvili
# threshold of the removal step at the scale invariant optimum, E=[1-dl,1], arcsine measure:
# maximise B(nu)=int_E log|Phi_+| d omega_E, Phi_+ = H + i(pi nu + s/2), over densities nu>=0 with D in [0,1] (Pick class), optional u'(0)=-1, C1.
import numpy as np, sys
from scipy.optimize import linprog
from dlp import F
def run(s,dl,R=5.,h0=.02,h1=.1,C1=True,opt=True,iters=25,seed=0,nE=60):
    e=np.unique(np.round(np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1-dl,h0),np.linspace(1-dl,1,int(max(24,dl/h0))+1),np.arange(1+h0,1.5,h0),np.arange(1.5,R+1+1e-9,h1)]),7)); a,b=e[:-1],e[1:]; w=b-a; n=len(a); lo,hi=e[0],e[-1]; mid=(a+b)/2
    inE=(mid>1-dl)&(mid<1)
    th=(np.arange(nE)+.5)*np.pi/nE; t=1-dl/2+dl/2*np.cos(th)
    # potential derivative u'(t)=int dnu/(t-x): cell mean of 1/(t-x)
    G=lambda x:(np.log(np.abs(x[:,None]-a)+1e-300)-np.log(np.abs(x[:,None]-b)+1e-300))/w
    c=(lo+hi)/2;H=(hi-lo)/2; Gf=lambda x:(s/2/np.pi)*np.log((H-(x-c))/(H+(x-c)))
    # density at t : interpolate by cell value (use small smoothing: density of the cell containing t)
    idx=np.searchsorted(b,t); Den=np.zeros((nE,n)); Den[np.arange(nE),idx]=1/w[idx]
    # use t at mid cells to avoid the log singularities
    t=mid[idx]; Gt=G(t); Gft=Gf(t)
    def phi(nu): return -(Gt @ nu+Gft)+1j*(np.pi*(Den @ nu)+s/2)
    U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
    Uf=lambda x:(s/2/np.pi)*(-(F(H-(x-c))+(H-(x-c)))-(F(H+(x-c))+(H+(x-c)))+2*H*np.log(H))
    A=[];B=[]
    k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
    A.append(np.hstack([Cum,np.ones((len(e),1))])); B.append(1+s*e/2/np.pi)
    A.append(np.hstack([-Cum,-np.ones((len(e),1))])); B.append(-s*e/2/np.pi)
    z0=np.array([1e-9]); u0=U(z0)[0]; uf0=Uf(z0)[0]
    if C1:
        x=mid[mid<1-dl-1e-9]; A.append(np.hstack([U(x)-u0,np.zeros((len(x),1))])); B.append(np.log(1-x)+1e-9-(Uf(x)-uf0))
        x=mid[mid>1]; A.append(np.hstack([U(x)-u0,np.zeros((len(x),1))])); B.append(np.log(x-1+dl)-(Uf(x)-uf0))
    Aeq=beq=None
    if opt: Aeq=np.hstack([G(z0),np.zeros((1,1))]); beq=np.array([-1.-Gf(z0)[0]])
    A=np.vstack(A);B=np.concatenate(B)
    rng=np.random.default_rng(seed); bd0=[(0,None)]*n+[(0,1)]
    r=linprog(np.concatenate([-(inE.astype(float))*(1+.3*rng.random(n)),[0]]),A_ub=A,b_ub=B,A_eq=Aeq,b_eq=beq,bounds=bd0,method='highs')
    if r.status!=0: return None
    x=r.x; val=np.mean(np.log(abs(phi(x[:n])))); tr=.5
    for it in range(iters):
        P=phi(x[:n]); g=((np.conj(P)/abs(P)**2)[:,None]*(-Gt+1j*np.pi*Den)).real.mean(0)
        lo_=np.maximum(0,x[:n]-tr*np.maximum(x[:n],.02*w/h0)); hi_=x[:n]+tr*np.maximum(x[:n],.02*w/h0)
        r=linprog(np.concatenate([-g,[0]]),A_ub=A,b_ub=B,A_eq=Aeq,b_eq=beq,bounds=list(zip(lo_,hi_))+[(0,1)],method='highs')
        if r.status!=0: tr/=2; continue
        v=np.mean(np.log(abs(phi(r.x[:n])))); 
        if v>val+1e-7: x=r.x; val=v
        else: tr/=2
        if tr<1e-3: break
    return val-np.log(4/dl)-.5*np.log(1+s*s/4), x[inE].sum() if False else x[:n][inE].sum(), x[n]
if __name__=="__main__":
    for dl in (.1,.3,.6,1-1e-3):
        for s in (.3,.6,1.,1.5,2.,3.,4.):
            out=[run(s,dl,C1=c,seed=sd) for c in (True,False) for sd in (0,)]
            print("delta=%.1f s=%.1f: b (C1+opt)=%s ; b (opt only)=%s"%(dl,s,*[None if o is None else np.round(o,3) for o in out]),flush=True)
