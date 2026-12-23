# Audit 2 of version 3: independent check of the potential of Section 9.4 (own implementation, long double; evidence only).
# For x = (1-vs) S(y0) the point y0 must maximize <x,y> - (1-vs) Phi(y) over K (this is T(x) = y0), and S(y0) must lie in the closure of K.
import numpy as np
LD=np.longdouble
rng=np.random.default_rng(12)
def V(X):
    r=(X+LD(1)/4)%1
    return np.where(r<.5,LD(7)/8+r/2,LD(11)/8-r/2)
def potential(N,P):
    eta=LD(1)/N; w=eta**3; s=1/(1+eta); b=2*(1+eta)*w/(3*eta); ell=LD(1)/(2*P)
    def L(u):
        u=np.abs(u); return np.where(u<=b,1.0,np.where(u<=2*b,1+eta*(u-b)/b,1+eta*V((u-2*b)/w)))
    e=[b,2*b]; k=0
    while 2*b+w*(.25+k/2)<1: e.append(2*b+w*(.25+k/2)); k+=1
    e=np.array(e,dtype=LD); node=np.concatenate([[LD(0)],e,[LD(1)]]); Ln=L(node); sl=np.diff(Ln)/np.diff(node)
    G=max(np.abs(sl/np.minimum(Ln[1:],Ln[:-1])**2)); J=G*ell**2
    q0=np.concatenate([[LD(0)],np.cumsum(s*np.diff(node)*(Ln[1:]+Ln[:-1])/2)])          # int s L
    Q1=q0[:-1]+J*np.arange(len(node)-1)                                              # Q'(node_i +)
    dx=np.diff(node); Qn=np.concatenate([[LD(0)],np.cumsum(Q1*dx+s*(Ln[:-1]*dx**2/2+sl*dx**3/6))])
    def parts(y1):
        v=np.abs(y1); i=np.clip(np.searchsorted(node,v,side='right')-1,0,len(dx)-1); d=v-node[i]
        return v,i,d,Ln[i]+sl[i]*d,sl[i]
    def Phi(y):
        v,i,d,l,a=parts(y[:,0]); q=Qn[i]+Q1[i]*d+s*(Ln[i]*d**2/2+a*d**3/6)
        m=(2*np.floor(y[:,1]/(2*ell))+1)*ell
        return q+y[:,1]**2/2-.5*(1-1/l)*(y[:,1]-m)**2
    def S(y):
        v,i,d,l,a=parts(y[:,0]); m=(2*np.floor(y[:,1]/(2*ell))+1)*ell
        return np.c_[np.sign(y[:,0])*(Q1[i]+s*(Ln[i]*d+a*d**2/2)-a/(2*l**2)*(y[:,1]-m)**2),m+(y[:,1]-m)/l]
    return Phi,S,(eta,w,s,b,ell)
for N,P in ((8,1000000),(8,20000)):
    Phi,S,(eta,w,s,b,ell)=potential(N,P); vs=eta**2/8
    for body in ('disc','square'):
        ok=-1e9; outside=-9
        for _ in range(400):
            y0=rng.uniform(-1,1,(1,2)).astype(LD)
            if body=='disc':
                if rng.random()<.4: a=rng.uniform(0,2*np.pi); y0=np.array([[np.cos(LD(a)),np.sin(LD(a))]])*(1-LD(10.0**rng.uniform(-9,-1)))
                if np.hypot(*y0[0])>1: continue
            x=(1-vs)*S(y0)
            outside=max(outside,(np.hypot(*x[0]) if body=='disc' else np.abs(x).max())/(1-vs))
            r=np.array([w/3,ell/3,ell*3,w*3,.05,2.])
            y=np.concatenate([y0+k*rng.uniform(-1,1,(400,2)) for k in r])
            y=y[(np.hypot(*y.T)<1) if body=='disc' else (np.abs(y).max(1)<1)]
            val=(y-y0)@x[0]-(1-vs)*(Phi(y)-Phi(y0))
            ok=max(ok,(val/np.maximum(((y-y0)**2).sum(1),1e-300)).max())
        print('N=%d, P=%d, %s: max over y of [<x,y>-Phi(y)]-[<x,y0>-Phi(y0)] divided by |y-y0|^2 = %.3f (claimed < 0); gauge of S in K = %.6f (claimed <= 1)'%(N,P,body,ok,outside),flush=True)
