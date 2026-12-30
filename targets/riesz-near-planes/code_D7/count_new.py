# Curated by Paata Ivanisvili
# Optimization in the style of constructor S1 for the profile prof3: one s-plane, density F(numbers of |x_i| in r intervals) in [0,1], on the pair of
# opposite orthants (mode "o") or on all orthants (mode "f"). Minimize own part of I(nu;X_W) + (M-1) cross part, M=mass/D(F), subject to: maximum of t->D(0,t) at t=1.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, time
from math import lgamma
from scipy.special import erf
from scipy.optimize import linprog
from prof3 import Prof
gx,gw=np.polynomial.legendre.leggauss(10)
def states(k,r):
    if r==1: return [(k,)]
    return [(i,)+q for i in range(k+1) for q in states(k-i,r-1)]
class S1:
    def __init__(o,s,edges,mode,ls,nt=64):
        r=len(edges)-1; o.s,o.r,o.mode=s,r,mode; lev=[states(k,r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]; o.full=np.array(lev[s]); o.ls=ls
        nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(r))] for a in range(r)] for n in lev[k]]) for k in range(s)]; o.lm=np.array([lgamma(s+1)-sum(lgamma(q+1) for q in n) for n in lev[s]])
        lt=np.linspace(-13,7,nt); ht=lt[1]-lt[0]; tau=np.exp(lt); N=len(lev[s]); o.Q=np.zeros((len(ls),N,N)); o.C1=[];o.C2=[]
        for q,l in enumerate(ls):
            t=np.exp(l); X=[];W=[]
            for a in range(r):
                lo,hi=edges[a],min(edges[a+1],9*np.sqrt(t)+edges[a]); g=lo+(hi-lo)*(1-np.cos(np.pi*np.linspace(0,1,17)))/2; x=np.concatenate([(g[i+1]-g[i])/2*gx+(g[i+1]+g[i])/2 for i in range(16)]); w=np.concatenate([(g[i+1]-g[i])/2*gw for i in range(16)])
                X.append(x); W.append(w*np.exp(-x*x/2/t)/np.sqrt(2*np.pi*t))
            c1=[];c2=[]
            for ta in tau:
                sg=np.sqrt(ta); P=lambda lo,hi,m:.5*(erf((hi-m)/sg/np.sqrt(2))-erf((lo-m)/sg/np.sqrt(2))); ph=lambda u:np.exp(-u*u/2/ta)/np.sqrt(2*np.pi*ta); big=lambda e:min(e,1e4)
                mats=[]
                for sign in (1,-1):
                    T=np.array([[W[a] @ P(edges[b],big(edges[b+1]),sign*X[a]) for b in range(r)] for a in range(r)])
                    # E x(x-y): y'=sign*y in I_b; x-y: int (x-y)p(x-y)dy = tau*(p(at far)...) computed with y'=sign y, m=sign x: sign*(m-y') -> x(x-y)=m(m-y')
                    E=np.array([[(W[a]*sign*X[a]) @ (ta*(ph(big(edges[b+1])-sign*X[a])-ph(edges[b]-sign*X[a]))) for b in range(r)] for a in range(r)]); mats.append((T,E))
                if mode=="f": mats=[(2*(mats[0][0]+mats[1][0]),2*(mats[0][1]+mats[1][1]))]; fac=1.
                else: fac=2.
                for T,E in mats:
                    if s*np.log(max(T.sum(),1e-300))<-60: continue
                    A=np.ones((1,1))
                    for k in range(s):
                        B=np.zeros((len(lev[k+1]),)*2); M_=T if k<s-1 else E
                        for a in range(r):
                            for b in range(r): B[np.ix_(nx[k][:,a],nx[k][:,b])]+=M_[a,b]*A
                        A=B
                    o.Q[q]+=fac*s*A*ta**(-.5)*ht/np.sqrt(t)
                m1=np.array([(W[a]*np.exp(-X[a]**2/2/ta)).sum() for a in range(r)]); m2=np.array([(W[a]*np.exp(-X[a]**2/2/ta)*X[a]**2).sum() for a in range(r)]); gt=np.array([P(edges[a],big(edges[a+1]),0.) for a in range(r)]); f2=2. if mode=="o" else 2.**s
                c1.append(f2*o.mul(m1)*(o.full*(m2/np.maximum(m1,1e-300))).sum(1)*ta**(-.5)*ht/np.sqrt(t)); c2.append(f2*o.mul(gt))
            o.C1.append(np.array(c1)); o.C2.append(np.array(c2))
        o.edges=edges
    def mul(o,p): return np.exp(o.lm+(o.full*np.log(np.maximum(p,1e-300))).sum(1))
    def E(o,l): t=np.exp(l); p=np.array([.5*(erf(o.edges[a+1]/np.sqrt(2*t))-erf(o.edges[a]/np.sqrt(2*t))) for a in range(o.r)]); return (2. if o.mode=="o" else 2.**o.s)*o.mul(p)
def run(o,pr,fracs,starts,seed=0):
    ls=o.ls; h=ls[1]-ls[0]; W=pr.W(ls)*h; Q=np.tensordot(W,o.Q,1); Q=(Q+Q.T)/2; C=sum(w*c1.T @ c2 for w,c1,c2 in zip(W,o.C1,o.C2)); C=(C+C.T)/2; yy=np.linspace(-9,4,521); EE=np.array([o.E(l) for l in yy]); dy=yy[1]-yy[0]; low=EE[0]*np.exp(pr.de*yy[0])/pr.de*0
    Dv=lambda x:(pr.r(yy-x)[:,None]*EE).sum(0)*dy/pr.mass; xs=np.r_[np.linspace(-2.5,-.2,9),-.1,-.05,.05,.1,np.linspace(.2,2.,8)]; Dx=np.array([Dv(x) for x in xs]); D0=Dv(0.); dD=(Dv(1e-3)-Dv(-1e-3))/2e-3; rng=np.random.default_rng(seed); out=[]
    for fr in fracs:
        e=fr*D0.sum(); H=Q/e+(1-e)*C/e**2; best=(9e9,None)
        for st in range(starts):
            c=rng.normal(size=len(D0))*D0; F=None
            for it in range(60):
                g=c if F is None else 2*H @ F; R=linprog(g/np.abs(g).max(),A_ub=Dx/e,b_ub=np.ones(len(xs)),A_eq=np.array([D0/e,dD/e]),b_eq=[1.,0.],bounds=(0,1),method='highs')
                if R.status!=0: break
                if F is None: F=R.x; continue
                d=R.x-F; a=d @ H @ d; b=g @ d
                if b>-1e-9: break
                F=F+(1. if a<=0 else min(1.,-b/2/a))*d
            if F is not None and F @ H @ F<best[0]: best=(F @ H @ F,F)
        if best[1] is not None: F=best[1]; out.append((fr,round(float(best[0]),4),round(float(F @ Q @ F/e),4),round(float((1-e)*(F @ C @ F)/e**2),4)))
    return out
if __name__=="__main__":
    s=int(sys.argv[1]); edges=[float(x) for x in sys.argv[2].split(',')]+[np.inf]; mode=sys.argv[3]; t0=time.time(); ls=np.arange(-3.,3.01,.2); o=S1(s,edges,mode,ls); print("s",s,"edges",edges,mode,"N",len(o.full),"setup %.0f s"%(time.time()-t0),flush=True)
    for q in ((.9,.3,2.),(.97,.3,2.)): print("  ",q,"(fraction, minimum of I/M, own, cross):",run(o,Prof(*q),(.05,.2,.4,.6,.8,.93),3),flush=True)
