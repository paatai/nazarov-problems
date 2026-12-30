# Curated by Paata Ivanisvili
# JOINT problem for E=[1-dl,1] (or two intervals, canonical measure): maximise L subject to D in [0,1], C1, mass>=1 in conv E, u'(0)=-1 (interior optimum), and removal inequality
#   int_E log|Phi_+| d omega_E - log|Phi(0)| >= log(4/|E|),  Phi_+ = -u' + i(pi nu + s/2),  |Phi(0)|^2 >= 1+s^2/4.
import numpy as np, sys
from scipy.optimize import linprog
from dlp import F
def canon(E,nE=80): # nodes/weights of canonical measure omega_E(t)=(1/(pi|E|))(prod sqrt|(b-t)/(t-a)|+inverse), via Chebyshev nodes on every component
    T=[];W=[];L=sum(q-p for p,q in E)
    for (p,q) in E:
        th=(np.arange(nE)+.5)*np.pi/nE; t=(p+q)/2+(q-p)/2*np.cos(th); P=np.ones(nE)
        for (a,b) in E: P=P*np.sqrt(np.abs((b-t)/(t-a)))
        dens=(P+1/P)/(np.pi*L); w=dens*np.pi/nE*np.sqrt((t-p)*(q-t)); T.append(t);W.append(w)
    return np.concatenate(T),np.concatenate(W)
class Prob:
    def __init__(S,E,s,R=5.,h0=.02,h1=.1,C1=True,mass=True,opt=True,nE=60):
        S.E=E;S.s=s; aE=min(p for p,q in E); dl=sum(q-p for p,q in E); S.dl=dl
        loc=[np.linspace(p,q,int(max(16,np.ceil((q-p)/h0)))+1) for p,q in E]
        out=[x for x in np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1.5,h0),np.arange(1.5,R+1+1e-9,h1)]) if not any(p-1e-9<x<q+1e-9 for p,q in E)]
        e=np.unique(np.round(np.concatenate([np.array(out)]+loc+[np.array([0.])]),7)); e=e[np.concatenate([[True],np.diff(e)>1e-6])]
        a,b=e[:-1],e[1:]; w=b-a; n=len(a); lo,hi=e[0],e[-1]; mid=(a+b)/2; S.n=n;S.mid=mid;S.w=w
        c=(lo+hi)/2;H=(hi-lo)/2
        U=lambda x:(F(x[:,None]-a)-F(x[:,None]-b))/w
        Uf=lambda x:(s/2/np.pi)*(-(F(H-(x-c))+(H-(x-c)))-(F(H+(x-c))+(H+(x-c)))+2*H*np.log(H))
        G=lambda x:(np.log(np.abs(x[:,None]-a)+1e-300)-np.log(np.abs(x[:,None]-b)+1e-300))/w; Gf=lambda x:(s/2/np.pi)*np.log((H-(x-c))/(H+(x-c)))
        t,wt=canon(E,nE); idx=np.searchsorted(b,t); S.wt=wt/wt.sum(); S.mass_err=wt.sum()-1; tm=mid[idx]; S.Gt=G(tm);S.Gft=Gf(tm); S.Den=np.zeros((len(t),n)); S.Den[np.arange(len(t)),idx]=1/w[idx]
        A=[];B=[]; z0=np.array([1e-9]);u0=U(z0)[0];uf0=Uf(z0)[0]
        def le(x,bound,tc=0): A.append(np.hstack([U(x)-u0,np.zeros((len(x),1)),-tc*np.ones((len(x),1))])); B.append(bound-(Uf(x)-uf0))
        inE=np.zeros(n,bool)
        for p,q in E: inE|=(mid>p)&(mid<q)
        S.inE=inE; le(mid[inE],np.zeros(inE.sum()),1.)
        if C1:
            x=mid[mid<aE-1e-9]; le(x,np.log(1-x)+1e-9); x=mid[mid>1]; le(x,np.log(x-aE))
            for (p1,q1),(p2,q2) in zip(E[:-1],E[1:]):
                x=mid[(mid>q1)&(mid<p2)]
                if len(x): le(x,np.log(dl*np.minimum((x-p1)/(q1-p1),(q2-x)/(q2-p2))))
        k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
        A.append(np.hstack([Cum,np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(1+s*e/2/np.pi)
        A.append(np.hstack([-Cum,-np.ones((len(e),1)),np.zeros((len(e),1))])); B.append(-s*e/2/np.pi)
        if mass: A.append(np.concatenate([-((mid>aE-1e-9)&(mid<1+1e-9)).astype(float),[0,0]])[None]); B.append(np.array([-1.]))
        S.A=np.vstack(A);S.B=np.concatenate(B);S.Aeq=S.beq=None
        if opt: S.Aeq=np.hstack([G(z0),np.zeros((1,2))]); S.beq=np.array([-1.-Gf(z0)[0]])
        S.rhs=np.log(4/dl)+.5*np.log(1+s*s/4)
    def phi(S,nu): return -(S.Gt @ nu+S.Gft)+1j*(np.pi*(S.Den @ nu)+S.s/2)
    def b(S,nu): return (S.wt*np.log(abs(S.phi(nu)))).sum()-S.rhs
    def grad(S,nu): P=S.phi(nu); return (((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real*S.wt[:,None]).sum(0)
    def lp(S,cost,extra=None,bounds=None):
        A,B=S.A,S.B
        if extra is not None: A=np.vstack([A,extra[0]]);B=np.concatenate([B,[extra[1]]])
        return linprog(cost,A_ub=A,b_ub=B,A_eq=S.Aeq,b_eq=S.beq,bounds=bounds or [(0,None)]*S.n+[(0,1),(None,None)],method='highs')
    def maxb(S,iters=25):
        n=S.n; r=S.lp(np.concatenate([-S.inE.astype(float),[0,1e-3]])); 
        if r.status!=0: return None
        x=r.x;v=S.b(x[:n]);tr=.5;fl=.02*S.w/.02
        for it in range(iters):
            g=S.grad(x[:n]); d=tr*np.maximum(x[:n],fl); r=S.lp(np.concatenate([-g,[0,1e-6]]),bounds=list(zip(np.maximum(0,x[:n]-d),x[:n]+d))+[(0,1),(None,None)])
            if r.status!=0: tr/=2;continue
            v2=S.b(r.x[:n])
            if v2>v+1e-7: x=r.x;v=v2
            else: tr/=2
            if tr<1e-3: break
        return x,v
    def maxL(S,iters=40):
        r=S.maxb()
        if r is None: return None
        x,v=r; n=S.n
        if v<0: return ('b<0',v)
        tr=.4;fl=.02*S.w/.02; best=-x[-1]
        for it in range(iters):
            g=S.grad(x[:n]);b0=S.b(x[:n]); d=tr*np.maximum(x[:n],fl); c=np.zeros(n+2);c[-1]=1.
            r=S.lp(c,extra=(np.concatenate([-g,[0,0]])[None],b0-g @ x[:n]),bounds=list(zip(np.maximum(0,x[:n]-d),x[:n]+d))+[(0,1),(None,None)])
            if r.status!=0: tr/=2; continue
            nb=S.b(r.x[:n])
            if nb>-2e-3 and -r.fun>best+1e-6: x=r.x;best=-r.fun
            else: tr/=2
            if tr<2e-3: break
        r0=S.lp(np.concatenate([np.zeros(n+1),[1.]])); 
        return best-np.log(4/S.dl), v, None if r0.status else -r0.fun-np.log(4/S.dl), x[n]
if __name__=="__main__":
    for dl in (.05,.1,.15,.2,.3,.4,.5,.7):
        for s in (.3,.5,.7,.9,1.1,1.4,1.8):
            o=Prob([(1-dl,1.)],s).maxL(); print("delta=%.2f s=%.1f: joint L-log(4/delta), max b, LP only, d:"%(dl,s),o if o is None or o[0]=='b<0' else np.round(o,3),flush=True)
            if o is not None and o[0]=='b<0': break
