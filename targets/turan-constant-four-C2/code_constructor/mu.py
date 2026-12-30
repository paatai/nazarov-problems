# Curated by Paata Ivanisvili
# A_mu(s) (LP, D in [0,1], D'>=-s/2pi, real zeros) and B_mu(s) = sup int log|Phi| dmu - log(s/2), mu = mixture of uniform laws on [0,rho_j]
import numpy as np, sys
from scipy.optimize import linprog
def F(z):
    with np.errstate(all='ignore'): r=z*(np.log(np.abs(z))-1)
    return np.where(z==0,0,r)
class MU:
    def __init__(S,rho,eta,s,k=1.):
        S.s=s; X=25/s+4; r=np.geomspace(2e-3*min(1,min(rho)*4),X,int(110*k)); mid_=np.concatenate([np.linspace(.0,1.3,int(60*k)+1)])
        e=np.unique(np.concatenate([-r,[0],r,mid_,np.array(rho)])); e=e[np.concatenate([[True],np.diff(e)>1e-9])]; a,b=e[:-1],e[1:]; w=b-a; n=len(a); S.n=n;S.w=w;S.e=e;S.mid=(a+b)/2; lo,hi=e[0],e[-1]
        U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
        c=(lo+hi)/2;H=(hi-lo)/2; Uf=lambda x:(s/2/np.pi)*(-(F(H-(x-c))+(H-(x-c)))-(F(H+(x-c))+(H+(x-c)))+2*H*np.log(H)); Gf=lambda x:(s/2/np.pi)*np.log((H-(x-c))/(H+(x-c)))
        gx=np.array([-.8611363116,-.3399810436,.3399810436,.8611363116]);gw=np.array([.3478548451,.6521451549,.6521451549,.3478548451])/2
        inn=np.where((S.mid>0)&(S.mid<max(rho)))[0]; dens=np.array([sum(et/rh for et,rh in zip(eta,rho) if S.mid[i]<rh) for i in inn]); t=np.concatenate([S.mid[i]+w[i]/2*gx for i in inn]); W=np.concatenate([w[i]*gw*d for i,d in zip(inn,dens)]); C=np.repeat(inn,4); S.W=W/W.sum()
        z=np.array([1e-9]); S.k=(U(z)-S.W @ U(t))[0]; S.k0=(Uf(z)-S.W @ Uf(t))[0]
        S.Gt=(np.log(np.abs(t[:,None]-a)+1e-300)-np.log(np.abs(t[:,None]-b)+1e-300))/w; S.Gft=Gf(t); S.Den=np.zeros((len(t),n)); S.Den[np.arange(len(t)),C]=1/w[C]
        k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
        S.A=np.vstack([np.hstack([Cum,np.ones((len(e),1))]),np.hstack([-Cum,-np.ones((len(e),1))])]); S.B=np.concatenate([1+s*e/2/np.pi,-s*e/2/np.pi])
    def Aval(S):
        r=linprog(np.concatenate([-S.k,[0]]),A_ub=S.A,b_ub=S.B,bounds=[(0,None)]*S.n+[(0,1)],method='highs'); return -r.fun+S.k0
    def R(S,x): P=-(S.Gt @ x+S.Gft)+1j*(np.pi*(S.Den @ x)+S.s/2); return (S.W*np.log(abs(P))).sum(),P
    def Bval(S,starts=(.3,.5,.8),iters=35):
        best=-9
        for z in starts:
            j=np.argmin(abs(S.mid-z*S.e[S.e<=1.0001].max())); x=S.s*S.w/2/np.pi; x[j]+=1.; r0=linprog(np.concatenate([np.zeros(S.n),[1]]),A_ub=S.A,b_ub=S.B,bounds=[(0,None)]*S.n+[(0,1)],method='highs')
            # feasible start: arrival LP maximising mass near z
            c=np.zeros(S.n+1); c[max(0,j-1):j+2]=-1; r=linprog(c,A_ub=S.A,b_ub=S.B,bounds=[(0,None)]*S.n+[(0,1)],method='highs'); x=r.x[:S.n]; v,P=S.R(x); tr=.5
            for it in range(iters):
                g=((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real.T @ S.W; d=tr*np.maximum(x,.1*np.minimum(S.w,.05)*max(S.s,1)/2/np.pi)
                r=linprog(np.concatenate([-g,[0]]),A_ub=S.A,b_ub=S.B,bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)],method='highs')
                if r.status!=0: tr/=2;continue
                v2,P2=S.R(r.x[:S.n])
                if v2>v+1e-6: x,v,P=r.x[:S.n],v2,P2;tr=min(.6,tr*1.3)
                else: tr/=2
                if tr<2e-3: break
            best=max(best,v)
        return best-np.log(S.s/2)
if __name__=="__main__":
    fam={'uniform':([1.],[1.]),'2 scales 1,1/4':([1.,.25],[.5,.5]),'3 scales 1,1/3,1/9':([1.,1/3,1/9],[1/3]*3),'3 scales .5w':([1.,1/3,1/9],[.45,.33,.22]),'4 scales 1..1/27':([1.,1/3,1/9,1/27],[.25]*4)}
    for nm,(rho,eta) in fam.items():
        out=[]
        for s in (.5,1.,2.,3.,4.,6.,9.,14.):
            S=MU(rho,eta,s); out.append((s,round(S.Aval(),3),round(S.Bval(),3)))
        print(nm,"(s,A,B):",out,flush=True)
