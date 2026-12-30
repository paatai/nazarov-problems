# Curated by Paata Ivanisvili
# Numerical test of Remark 16.3(b): maximum of (right side)-(left side) of (12.3) over discretized data, for several m.
# Unknowns: weights w >= 0 of elementary measures; element 0 is 3r^2dr on (0,amin) (there p is constant), the others are
# uniform in log r on small cells, and there is a point mass at 1 that counts as outer mass.
import numpy as np
from scipy.optimize import linprog, minimize, LinearConstraint, Bounds
phi=lambda t:t**4*(3-2*t)/(2*(1-t)**2)
k=lambda t:t**2*(3-2*t)/(1-t)**2+t**3*(2-t)/(2*(1-t)**3)
def S(a,b):
    t=a/b; t0=a/(1+a)
    return a**-6*np.where(b>=1+a,phi(np.minimum(t,t0)),phi(t0)+k(t0)*(t*t-t0*t0))
def setup(m,amin=.1,nin=40,nout=60,B=60.):
    ea=np.exp(np.linspace(np.log(amin),0,nin+1)); eb=np.exp(np.linspace(0,np.log(B),nout+1))
    A=np.sqrt(ea[1:]*ea[:-1]); Bp=np.sqrt(eb[1:]*eb[:-1])
    n1=4000; h=-np.log(amin)/n1; n2=int(np.log(B*40)/h)+1
    lr=np.arange(-n1,n2+1)*h; r=np.exp(lr); one=n1
    N=[np.full_like(r,amin**3)]; P0=[amin]
    for e in (ea,eb):
        for i in range(len(e)-1):
            N.append(np.clip((lr-np.log(e[i]))/np.log(e[i+1]/e[i]),0,1)); P0.append(0.)
    N.append((np.arange(len(r))>=one)*1.0); P0.append(0.)
    N=np.array(N); P0=np.array(P0); n=len(N)
    F=N*r**-2; P=P0[:,None]+np.concatenate([np.zeros((n,1)),np.cumsum((F[:,1:]+F[:,:-1])/2*h,axis=1)],axis=1)
    dp=N*r**-4-P*r**-2; wt=np.full_like(r,h); wt[0]=wt[-1]=h/2
    L=4*(dp*(r*r*wt)) @ dp.T; Lin=4*(dp[:,:one+1]*(r*r*wt)[:one+1]) @ dp[:,:one+1].T
    iin=np.arange(1,nin+1); io=np.arange(nin+1,nin+1+nout); i1=n-1
    out=np.append(io,i1); bo=np.append(Bp,1.)
    Pb=np.array([[np.interp(np.log(b),lr,P[j]) for j in range(n)] for b in bo])
    lin=np.zeros(n); lin[out]=bo**(m-4)
    C=np.zeros((n,n)); C[out,:]=-(bo**-4)[:,None]*Pb
    C[np.ix_(iin,out)]+=S(A[:,None],bo[None,:])
    qa=(np.arange(200)+.5)/200*amin
    C[0,out]+=(3*qa[:,None]**2*S(qa[:,None],bo[None,:])).mean(0)*amin
    a=np.minimum.outer(bo,bo); b=np.maximum.outer(bo,bo)
    C[np.ix_(out,out)]+=.5*a**-6*S(np.ones_like(a),b/a); C[i1,i1]+=.5
    H=-L+.5*(C+C.T)
    idx=np.unique(np.concatenate([[one+1,one+2,one+5,one+10,one+20],one+np.round(np.linspace(0,np.log(B*20),300)/h).astype(int)[1:]]))
    G=(P[:,idx]/r[idx]**m).T
    sc=np.concatenate([[1.],3*A**3*np.log(1/amin)/nin,m*(2+m)*Bp**(2+m)*np.log(B)/nout,[.1]])
    return dict(H=sc[:,None]*H*sc[None,:],lin=lin*sc,A=G*sc[None,:],e=P[:,one]*sc,Lin=sc[:,None]*Lin*sc[None,:],sc=sc,iin=iin,i1=i1,amin=amin,n=n)
def solve(m,seed=0,tries=3,**kw):
    d=setup(m,**kw); H,l,A,e,n=d['H'],d['lin'],d['A'],d['e'],d['n']; rng=np.random.default_rng(seed); best=None
    LP=lambda c:linprog(-c,A_ub=A,b_ub=np.ones(len(A)),A_eq=e[None,:],b_eq=[1.],bounds=(0,None),method='highs')
    for t in range(tries):
        q=LP(l+(rng.random(n) if t else 0)); assert q.status==0,q.message
        z=q.x
        cons=[LinearConstraint(A,-np.inf,1),LinearConstraint(e[None,:],1,1)]
        s=minimize(lambda y:-(l @ y+y @ H @ y),z,jac=lambda y:-(l+2*H @ y),bounds=Bounds(0,np.inf),constraints=cons,method='SLSQP',options=dict(maxiter=500,ftol=1e-10))
        z1=np.maximum(s.x,0)
        if max((A @ z1).max()-1,abs(e @ z1-1))<1e-6: z=z1
        for it in range(3000):
            g=l+2*H @ z; y=LP(g).x; dd=y-z; gap=g @ dd
            if gap<1e-4: break
            c=dd @ H @ dd; th=1. if c>=0 else min(1.,-gap/(2*c)); z=z+th*dd
        v=l @ z+z @ H @ z
        if best is None or v>best[0]: best=(v,gap,z)
    v,gap,z=best; w=z*d['sc']
    return v,gap,w[0]*d['amin']**3+w[d['iin']].sum(),w[d['i1']],z @ d['Lin'] @ z
if __name__=='__main__':
    for m in (.2,.22,.24,.25,.26,.265,.27,.275,.28,.30):
        print('m=%.3f max(RHS-LHS)=%.4f (first-order gap %.1e) n=%.4f outer mass at 1=%.4f E_in=%.4f'%((m,)+solve(m)),flush=True)
