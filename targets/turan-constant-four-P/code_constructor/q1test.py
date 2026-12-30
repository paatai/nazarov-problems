# Curated by Paata Ivanisvili
# Test of (Q1): is the growth constant of H_Lambda on E (exponential scale) at most the constant of the
# potential theory with the even kernel k = (1/m) log|q_0|, q_0 = element of H_Lambda with a zero of order m at 0?
import sys, math, random
import numpy as np
from flint import arb, acb, acb_mat, ctx
from scipy.optimize import linprog
ctx.prec = 900

def gl(npts):
    x, w = np.polynomial.legendre.leggauss(npts)
    return x, w

def nodes(E, per):
    # Chebyshev-type nodes with equal weights on each interval, weight prop. to length
    S=[];W=[]
    tot=sum(b-a for a,b in E)
    for a,b in E:
        for j in range(per):
            S.append((a+b)/2-(b-a)/2*math.cos(math.pi*(j+.5)/per)); W.append((b-a)/tot/per)
    return S,W

def basis(L, t):
    # L: list of (lambda, mult)
    t=arb(t); out=[]
    for lam,mu in L:
        e=acb(0,arb(lam)*t).exp(); p=acb(1)
        for k in range(mu):
            out.append(e*p); p=p*t
    return out

def logK(L, E, xs, per=None):
    n=sum(mu for _,mu in L)
    if per is None: per=3*n
    S,W=nodes(E,per)
    N=len(S)
    F=acb_mat(N,n,[z for s,w in zip(S,W) for z in [b*arb(w).sqrt() for b in basis(L,s)]])
    G=F.transpose()  # n x N
    Fc=acb_mat(N,n,[F[i,j].conjugate() for i in range(N) for j in range(n)])
    Gm=G*Fc  # G_ab = sum f_a conj f_b
    B=acb_mat(n,len(xs),[z for z in np.array([basis(L,x) for x in xs],dtype=object).T.flatten().tolist()])
    X=Gm.solve(B)
    res=[]
    for j,x in enumerate(xs):
        v=sum((B[i,j].conjugate()*X[i,j] for i in range(n)),acb(0))
        res.append(float(v.real.log().mid()))
    return res

def q0_series(L, terms):
    # coefficients h_l(i Lambda) of 1/prod(1 - i lam z), l = 0..terms
    h=[acb(1)]+[acb(0)]*terms
    for lam,mu in L:
        for _ in range(mu):
            a=acb(0,arb(lam))
            for l in range(1,terms+1):
                h[l]=h[l]+a*h[l-1]
    return h

def kfun(L, ts):
    n=sum(mu for _,mu in L); m=n-1
    smax=max(abs(l) for l,_ in L); tmax=max(abs(t) for t in ts)
    terms=int(3*smax*tmax+6*n+80)
    h=q0_series(L,terms)
    # q0(t)= m! sum h_l t^{l+m}/(l+m)!
    c=[]; f=arb(1)
    for l in range(terms+1):
        c.append(h[l]/f); f=f*(l+1+m)
    out=[]
    for t in ts:
        t=arb(t); s=acb(0)
        for l in range(terms,-1,-1): s=s*t+c[l]
        a=abs(s)
        out.append(float((a.log()).mid())/m+math.log(abs(float(t.mid()))) if float(t.mid())!=0 else 0.0)
    return np.array(out)

def Mk(kern, E, x, ncell=160):
    # max_nu [ (k*nu)(x) - sup_E k*nu ], discretised with cell averages. kern: function on array of |t| (vectorised, smoothed)
    tot=sum(b-a for a,b in E); pts=[];hw=[]
    for a,b in E:
        N=max(12,int(round(ncell*(b-a)/tot)))
        th=np.linspace(0,math.pi,N+1); g=(a+b)/2-(b-a)/2*np.cos(th)
        for j in range(N): pts.append((g[j]+g[j+1])/2); hw.append((g[j+1]-g[j])/2)
    pts=np.array(pts);hw=np.array(hw);N=len(pts)
    A=np.zeros((N,N))
    # A[i,j] = mean over cell j of k(pts_i - y)
    sub=np.array([-.8,-.4,0,.4,.8])
    for j in range(N):
        for i in range(N):
            if abs(i-j)<=0:
                A[i,j]=math.log(hw[j])-1
            else: A[i,j]=np.nan
    I,J=np.where(np.isnan(A))
    T=np.abs(pts[I][:,None]-pts[J][:,None]-hw[J][:,None]*sub[None,:])
    A[I,J]=kern(T.flatten()).reshape(T.shape).mean(axis=1)
    kx=kern(np.abs(x-pts))
    # maximise sum kx nu - z, A nu <= z
    c=np.concatenate([-kx,[1.0]])
    Aub=np.hstack([A,-np.ones((N,1))]); bub=np.zeros(N)
    Aeq=np.concatenate([np.ones(N),[0]])[None,:]
    r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[1.0],bounds=[(0,None)]*N+[(None,None)],method='highs')
    return -r.fun, pts, r.x[:-1]

class Kern:
    def __init__(self,L,T=1.3,N=2600,smooth=0.0):
        self.g=np.linspace(0,T,N+1)[1:]
        self.v=kfun(L,self.g)-np.log(self.g)   # smooth part + spikes at extra zeros
        self.smooth=smooth
        if smooth>0:
            w=max(1,int(smooth/(self.g[1]-self.g[0])))
            ker=np.ones(2*w+1)/(2*w+1)
            vv=np.concatenate([np.full(w,self.v[0]),self.v,np.full(w,self.v[-1])])
            self.v=np.convolve(vv,ker,mode='valid')
    def __call__(self,t):
        return np.log(np.maximum(t,1e-300))+np.interp(t,self.g,self.v)

if __name__=="__main__":
    n=24
    E=[(0.1,0.3),(0.7,1.0)]
    xs=[0.0]
    for (nm,Lf) in [("two equal",lambda s:[(-s*n/2,n//2),(s*n/2,n//2)]),("6+18",lambda s:[(-s*n/2,6),(s*n/2,18)]),("three",lambda s:[(-s*n/2,8),(0,8),(s*n/2,8)])]:
        for s in [0.01,1,2,3,4.5,6,9]:
            L=Lf(s)
            lk=logK(L,E,xs)[0]/(2*(n-1)); lp=logK([(0,n)],E,xs)[0]/(2*(n-1))
            K=Kern(L,smooth=0.02); K0=lambda t: np.log(np.maximum(t,1e-300))
            m1,_,_=Mk(K,E,0.0); m0,_,_=Mk(K0,E,0.0)
            print(nm,"s=%.2f  excess true %.4f   excess k-potential %.4f   (poly: K %.4f, g %.4f)"%(s,lk-lp,m1-m0,lp,m0),flush=True)
