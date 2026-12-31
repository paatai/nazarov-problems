# Curated by Paata Ivanisvili : Theorem J* with N nonempty and partners T' of 1 and 2 components: true exponents at x in N and at covered x in K versus u_{T_0}(x1)+E_{x1} l (discretised exit problem, h=1/200)
import numpy as np,time
from contents import expo
U=200; h=1./U; M=3*U; idx=np.arange(-M,M); n=2*M; y=(idx+.5)*h
D=np.subtract.outer(idx,idx).astype(float); G=-1./(np.pi*h*(D*D-.25))
def bounds(N,FR,FL,NRmax,NLmax):                                        # all schemes on a grid: list of (value, x1, A, A1)
    inN=np.zeros(n,bool)
    for a,b in N: inN|=(y>a)&(y<b)
    T0=(np.abs(y)<.5)|inN; iS=np.where(T0)[0]; iC=np.where(~T0)[0]; inv=np.linalg.inv(G[np.ix_(iS,iS)]); u=inv.sum(1); H=-inv @ G[np.ix_(iS,iC)]; out=[]
    b=lambda F,s,e:max([w for p,q,w in F if p<=e and q>=s],default=0.); B=lambda F,s:max([w for p,q,w in F if q>=s],default=0.)
    for sg in (1,-1):
        R,L,nr,nl=(FR,FL,NRmax,NLmax) if sg==1 else (FL,FR,NLmax,NRmax); free=min([p for p,q,w in R]+[(a-.5 if sg==1 else -.5-b_) for a,b_ in N if (a>0)==(sg==1)],default=9.)
        for x1 in np.arange(.0025,.5,.02):
            a=.5+x1; a1=.5-x1
            for s0 in {0.,min(2*x1,free)}:
                for A in np.linspace(max(nr,.05),a,5) if nr<=a else []:
                    A1=min(a1,2*a1+s0-A)
                    if A1<nl or A1<=0: continue
                    r=lambda s:max(b(R,s,s),b(L,s+A1,max(s,s0)+1),B(R,s+A+A1),B(L,s+A+2*A1)); lam=lambda v:max(b(L,v,v),b(R,v+A,v+1+s0),B(L,v+A+A1),B(R,v+2*A+A1))
                    l=np.array([r(sg*z-.5) if sg*z>.5 else lam(-sg*z-.5) for z in y[iC]]); i=np.argmin(np.abs(y[iS]-sg*x1)); out.append((u[i]+H[i] @ l,sg,x1,A,A1))
    return out
for name,T,Tp,N,t1,t2 in (("K, N=[.6,.7], F=[1.2,1.5]; T' interval",[(-.5,.5),(.6,.7),(1.2,1.5)],[(0,1.)],[(.6,.7)],8,16),("same T; T' = .6+.4 gap .2",[(-.5,.5),(.6,.7),(1.2,1.5)],[(0,.6),(.8,1.2)],[(.6,.7)],8,16),("K, N=[-.75,-.6], F=[1.3,1.5]; T' = .5+.5 gap .1",[(-.75,-.6),(-.5,.5),(1.3,1.5)],[(0,.5),(.6,1.1)],[(-.75,-.6)],8,16)):
    t0=time.time(); F=[c for c in T if c!=(-.5,.5) and c not in N]; xsK=[-.4,-.2,0.,.2,.4]; xsN=[a+f*(b-a) for a,b in N for f in (.2,.5,.8)]; pf=[a+f*(b-a) for a,b in F for f in (.1,.3,.5,.7,.9)]
    e1=expo(T,Tp,t1,xsK+xsN+pf); e2=expo(T,Tp,t2,xsK+xsN+pf); s=(t2*e2-t1*e1)/(t2-t1); up=np.maximum(s,e2); be=float(up[len(xsK)+len(xsN):].max())
    FR=[(a-.5,b-.5,be) for a,b in F if a>0]; FL=[(-.5-b,-.5-a,be) for a,b in F if a<0]
    o=bounds(N,FR,FL,max([b-.5 for a,b in N if a>0],default=0.),max([-.5-a for a,b in N if a<0],default=0.)); low=min(q[0] for q in o)
    kb=[]
    for x in xsK:
        c=[q for q in o if abs(q[1]*x-q[2])<.012 or q[1]*x>=max(q[2],q[3]-q[2]) or q[1]*x<=-q[2]-q[4]]; kb.append(min(c)[0] if c else 9.)
    print(name,' beta=%.3f'%be); print('   A_x on K ',np.round(s[:5],3),' bounds ',[round(float(v),3) for v in kb]); print('   A_x on N ',np.round(s[5:5+len(xsN)],3),' smallest bound over all schemes %.3f'%low,'  (%.0fs)'%(time.time()-t0),flush=True)
