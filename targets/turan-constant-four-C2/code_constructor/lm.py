# Curated by Paata Ivanisvili
# uniform log-mean constant C* on intervals: LP for given spread s (Pick class): maximise C=u(0)-int_0^1 u, D in [0,1], u'(0)=-C, u(1)-u(0)=-C, and
# u(x)-mean_[x,x+r] u <= C, u(x)-mean_[x-r,x] u <= C on a grid of (x,r). Removal functional evaluated / used jointly (SLP).
import numpy as np, sys
from scipy.optimize import linprog
def F(z):
    with np.errstate(all='ignore'): r=z*(np.log(np.abs(z))-1)
    return np.where(z==0,0,r)
def F2(z): # antiderivative of F
    with np.errstate(all='ignore'): r=z*z/2*np.log(np.abs(z))-.75*z*z
    return np.where(z==0,0,r)
class LM:
    def __init__(S,s,R=None,h0=.02,h1=.12,opt=True,C1=True,cplx=False):
        S.s=s; R=R or max(4.,2*np.pi/s*1.2) if s>.8 else 7.
        e=np.unique(np.round(np.concatenate([np.arange(-R,-.6,h1),np.arange(-.6,1.6,h0),np.arange(1.6,R+1+1e-9,h1)]),6)); a,b=e[:-1],e[1:]; w=b-a; n=len(a); S.n=n;S.w=w;S.e=e;S.mid=(a+b)/2; lo,hi=e[0],e[-1]; c=(lo+hi)/2;H=(hi-lo)/2
        U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
        IU=lambda x:(F2(x[:,None]-a)-F2(x[:,None]-b))/w  # integral of U
        Uf=lambda x:(s/2/np.pi)*(-(F(H-(x-c))+(H-(x-c)))-(F(H+(x-c))+(H+(x-c)))+2*H*np.log(H))
        IUf=lambda x:(s/2/np.pi)*(-(-F2(H-(x-c))+H*(x-c)-(x-c)**2/2)-(F2(H+(x-c))+H*(x-c)+(x-c)**2/2)+2*H*np.log(H)*(x-c))
        G=lambda x:(np.log(np.abs(x[:,None]-a)+1e-300)-np.log(np.abs(x[:,None]-b)+1e-300))/w; Gf=lambda x:(s/2/np.pi)*np.log((H-(x-c))/(H+(x-c)))
        z=lambda v:np.array([v]); o=1e-7
        S.k=(U(z(o))-(IU(z(1.))-IU(z(0.))))[0]; S.k0=(Uf(z(o))-(IUf(z(1.))-IUf(z(0.))))[0]  # C = k.nu+k0
        A=[];B=[]; E=np.eye(1)
        k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
        A.append(np.hstack([Cum,np.ones((len(e),1))])); B.append(1+s*e/2/np.pi); A.append(np.hstack([-Cum,-np.ones((len(e),1))])); B.append(-s*e/2/np.pi)
        if C1:
            X=np.concatenate([np.arange(-3,-.4,.3),np.arange(-.4,1.41,.1),np.arange(1.5,4,.3)])+.0037; rs=np.array([.15,.3,.6,1.,1.6,2.5,4.])
            for r in rs:
                for sg in (1,-1):
                    x=X[(X+sg*r<hi-.5)&(X+sg*r>lo+.5)]; m=sg*(IU(x+sg*r)-IU(x))/r; m0=sg*(IUf(x+sg*r)-IUf(x))/r
                    A.append(np.hstack([U(x)-m-S.k,np.zeros((len(x),1))])); B.append(S.k0-(Uf(x)-m0))
        S.A=np.vstack(A);S.B=np.concatenate(B);S.Aeq=S.beq=None
        if opt:
            S.Aeq=np.vstack([np.concatenate([G(z(o))[0]+S.k,[0]]),np.concatenate([(U(z(1.-o))-U(z(o)))[0]+S.k,[0]])]); S.beq=np.array([-S.k0-Gf(z(o))[0],-S.k0-(Uf(z(1.))-Uf(z(0.)))[0]])
        S.inn=np.where((S.mid>0)&(S.mid<1))[0]; t=S.mid[S.inn]; S.Gt=G(t);S.Gft=Gf(t); S.Den=np.zeros((len(t),n)); S.Den[np.arange(len(t)),S.inn]=1/w[S.inn]; S.wt=w[S.inn]
    def val(S,x): return S.k @ x[:S.n]+S.k0
    def rem(S,x,C): P=-(S.Gt @ x+S.Gft)+1j*(np.pi*(S.Den @ x)+S.s/2); return (S.wt*np.log(abs(P))).sum()-.5*np.log(C*C+S.s**2/4)-C, P
    def lp(S,c,extra=None,bounds=None):
        A,B=S.A,S.B
        if extra: A=np.vstack([A,extra[0]]);B=np.concatenate([B,[extra[1]]])
        return linprog(np.concatenate([c,[0]]),A_ub=A,b_ub=B,A_eq=S.Aeq,b_eq=S.beq,bounds=bounds or [(0,None)]*S.n+[(0,1)],method='highs')
    def joint(S,iters=40):
        r=S.lp(-S.k); 
        if r.status!=0: return None
        x=r.x[:S.n];C=S.val(x);lpv=C;b,P=S.rem(x,C); out=[lpv,b,r.x[S.n]]
        # restore b>=0 : maximise b first
        tr=.5
        for it in range(iters):
            if b>=0: break
            g=((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real.T @ S.wt-(1+C/(C*C+S.s**2/4))*S.k; d=tr*np.maximum(x,.05*S.w)
            r=S.lp(-g,bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)])
            if r.status!=0: tr/=2;continue
            x2=r.x[:S.n];C2=S.val(x2);b2,P2=S.rem(x2,C2)
            if b2>b+1e-7: x,C,b,P=x2,C2,b2,P2
            else: tr/=2
            if tr<1e-3: break
        if b<0: return out+['max b<0',b,C]
        tr=.4
        for it in range(iters):
            g=((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real.T @ S.wt-(1+C/(C*C+S.s**2/4))*S.k; d=tr*np.maximum(x,.05*S.w)
            r=S.lp(-S.k,extra=(np.concatenate([-g,[0]])[None],b-g @ x),bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)])
            if r.status!=0: tr/=2;continue
            x2=r.x[:S.n];C2=S.val(x2);b2,P2=S.rem(x2,C2)
            if b2>-1e-3 and C2>C+1e-6: x,C,b,P=x2,C2,b2,P2
            else: tr/=2
            if tr<1e-3: break
        return out+['joint C',C,b]
if __name__=="__main__":
    for s in (.2,.5,.8,1.2,1.7,2.3,3.,4.,5.,7.):
        o=LM(s).joint(); print("s=%.1f: LP max C=%s (removal b there %s, D(0)=%s) ->"%(s,*[None if o is None else round(float(v),4) for v in (o or [0]*3)[:3]]),None if o is None else [o[3]]+[round(float(v),4) for v in o[4:]],flush=True)
