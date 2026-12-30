# Curated by Paata Ivanisvili
# LP with real AND complex zeros: strip counts D^ in [0,1] for the vertical projection, real mass in conv E >= 1, C1, optional u'(0)=-1, optional T1 at y0
import numpy as np
from scipy.optimize import linprog
from dlp import F
Y=np.array([.02,.05,.1,.2,.4,.8,1.6,3.2])
def solve(E,s,R=6.,h0=.02,h1=.1,cplx=True,C1=True,mass=True,opt=False,T1=None,show=False):
    aE=min(p for p,q in E); dl=sum(q-p for p,q in E)
    e=np.unique(np.round(np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1.5,h0),np.arange(1.5,R+1+1e-9,h1)]+[np.array([p,q]) for p,q in E]),6)); a,b=e[:-1],e[1:]; w=b-a; n=len(a); lo,hi=e[0],e[-1]; mid=(a+b)/2
    c=(lo+hi)/2; H=(hi-lo)/2; Uf=lambda x:(s/2/np.pi)*(-(F(H-(x-c))+(H-(x-c)))-(F(H+(x-c))+(H+(x-c)))+2*H*np.log(H))
    ny=len(Y) if cplx else 0
    def U(x):
        L=[(F(x[:,None]-a)-F(x[:,None]-b))/w]
        for y in Y[:ny]:
            z=lambda q:(x[:,None]-q)+1j*y; P=lambda q:(z(q)*(np.log(z(q))-1)).real; L.append((P(a)-P(b))/w)
        return np.hstack(L)
    def G(x): # derivative u'
        L=[(np.log(np.abs(x[:,None]-a))-np.log(np.abs(x[:,None]-b)))/w]
        for y in Y[:ny]: L.append((np.log(np.abs(x[:,None]-a+1j*y))-np.log(np.abs(x[:,None]-b+1j*y)))/w)
        return np.hstack(L)
    N=n*(1+ny); zero=np.array([1e-9]); u0=U(zero)[0]; uf0=Uf(zero)[0]; A=[];B=[]
    def le(x,bound,t=0): A.append(np.hstack([U(x)-u0,np.zeros((len(x),1)),-t*np.ones((len(x),1))])); B.append(bound-(Uf(x)-uf0))
    xE=np.unique(np.concatenate([np.linspace(p,q,max(3,int((q-p)/h0)*2+1)) for p,q in E]))+1e-7; le(xE,np.zeros(len(xE)),1.)
    if C1:
        x=mid[mid<aE-1e-9]; le(x,np.log(1-x)+1e-9); x=mid[mid>1]; le(x,np.log(x-aE))
        for (p1,q1),(p2,q2) in zip(E[:-1],E[1:]):
            x=mid[(mid>q1)&(mid<p2)]
            if len(x): le(x,np.log(dl*np.minimum((x-p1)/(q1-p1),(q2-x)/(q2-p2))))
    k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=np.hstack([T-T[k0]]*(1+ny))
    A.append(np.hstack([Cum,np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(1+s*e/2/np.pi)
    A.append(np.hstack([-Cum,-np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(-s*e/2/np.pi)
    if mass: A.append(np.concatenate([-((mid>aE-1e-9)&(mid<1+1e-9)).astype(float),np.zeros(n*ny),[0,0]])[None]); B.append(np.array([-1.]))
    if T1 is not None: y=np.array([T1]); A.append(-np.hstack([U(y)-u0,np.zeros((1,2))])); B.append(np.log(4/(1-aE))+(Uf(y)-uf0))
    Aeq=beq=None
    if opt: Aeq=np.hstack([G(zero),np.zeros((1,2))]); beq=np.array([-1.-(s/2/np.pi)*np.log((H+c)/(H-c))])
    cost=np.zeros(N+2); cost[-1]=1.; bd=[(0,None)]*N+[(0,1),(None,None)]
    r=linprog(cost,A_ub=np.vstack(A),b_ub=np.concatenate(B),A_eq=Aeq,b_eq=beq,bounds=bd,method='highs')
    if r.status!=0: return None
    if show:
        X=r.x[:N].reshape(1+ny,n); print("   d=%.3f real:"%r.x[N],[(round(float(mid[i]),2),round(float(X[0,i]/w[i]),2)) for i in range(n) if X[0,i]/w[i]>1e-2 and -3<mid[i]<3.5]); print("   complex:",[(round(float(mid[i]),2),float(Y[j-1]),round(float(X[j,i]),3)) for j in range(1,1+ny) for i in range(n) if X[j,i]>1e-3])
    return -r.fun, r.x[N]
if __name__=="__main__":
    for dl,s in ((.1,.7),(.2,.9),(.3,1.1),(.45,1.6),(.6,2.2),(.8,2.7),(.98,3.1)):
        E=[(1-dl,1.)]; g=np.log(4/dl); r=[solve(E,s,cplx=c) for c in (False,True)]
        print("delta=%.2f s=%.1f: LP-log(4/delta): real zeros %s, with complex zeros %s"%(dl,s,*[None if v is None else np.round((v[0]-g,v[1]),3) for v in r]),flush=True)
    solve([(.7,1.)],1.1,show=True)
