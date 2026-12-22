# N108, d=3: search for positive solutions f of c^2 f = Phi(Phi(f)), Phi(f)(w) = det( int_{v in w^perp, |v|=1} v v^T f(v) ds ) (S_K = f dsigma, S_{Pi K} = Phi(f) dsigma).
# Galerkin in even spherical harmonics up to degree N, restricted to a symmetry class; Newton from random starts. Evidence only.
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys, itertools
from scipy.special import lpmv, gammaln
rng=np.random.default_rng(5)
def Y(l,X):
    z=np.clip(X[:,2],-1,1); ph=np.arctan2(X[:,1],X[:,0]); out=[]
    for m in range(0,l+1):
        nrm=np.sqrt((2*l+1)/(4*np.pi)*np.exp(gammaln(l-m+1)-gammaln(l+m+1))); P=nrm*lpmv(m,l,z)
        if m==0: out.append(P)
        else: out+= [np.sqrt(2)*P*np.cos(m*ph), np.sqrt(2)*P*np.sin(m*ph)]
    return np.array(out).T
def group(name):
    I=np.eye(3)
    if name=='none': return [I]
    def gen(gs):
        G=[I]
        while True:
            new=[]
            for a in G:
                for g in gs:
                    b=a@g
                    if not any(np.allclose(b,c,atol=1e-8) for c in G+new): new.append(b)
            if not new: return G
            G+=new
    Rz=lambda n: np.array([[np.cos(2*np.pi/n),-np.sin(2*np.pi/n),0],[np.sin(2*np.pi/n),np.cos(2*np.pi/n),0],[0,0,1]])
    if name=='Oh': return gen([np.array([[0,0,1],[1,0,0],[0,1,0]]),Rz(4),np.diag([-1.,1,1])])
    if name=='Td': return gen([np.array([[0,0,1],[1,0,0],[0,1,0]]),np.diag([-1.,-1,1])])
    if name[0]=='D': n=int(name[1:]); return gen([Rz(n),np.diag([1.,-1,1]),np.diag([1.,1,-1])])
    if name=='Ih':
        t=(1+5**.5)/2; a=np.array([0,1,t])/np.sqrt(1+t*t); th=2*np.pi/5; K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
        return gen([I+np.sin(th)*K+(1-np.cos(th))*K@K,np.array([[0,0,1],[1,0,0],[0,1,0]]),np.diag([-1.,1,1])])
class Sys:
    def __init__(s,name,N):
        G=group(name); s.name=name; s.N=N; s.bas=[]; s.deg=[]
        for l in range(0,N+1,2):
            X=rng.normal(size=(6*(2*l+1),3)); X/=np.linalg.norm(X,axis=1)[:,None]; Yx=Y(l,X)
            A=sum(Y(l,X@g) for g in G)/len(G); P=np.linalg.lstsq(Yx,A,rcond=None)[0]; w,V=np.linalg.eigh((P+P.T)/2)
            for k in np.where(w>0.5)[0]: s.bas.append((l,V[:,k])); s.deg.append(l)
        s.deg=np.array(s.deg); s.d=len(s.bas)
        nt=2*((3*N)//4+2); t,wt=np.polynomial.legendre.leggauss(nt); keep=t>0; t=t[keep]; wt=2*wt[keep]; nph=3*N+2; ph=2*np.pi*np.arange(nph)/nph
        W=np.array([[np.sqrt(1-a*a)*np.cos(p),np.sqrt(1-a*a)*np.sin(p),a] for a in t for p in ph]); s.wq=np.repeat(wt,nph)*2*np.pi/nph; s.W=W
        s.F=s.ev(W); s.Q=(s.F*s.wq[:,None]).T
        M=N+4; an=np.pi*np.arange(M)/M; e1=np.cross(W,np.where(np.abs(W[:,2:3])<0.9,[[0,0,1.]],[[1.,0,0]])); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(W,e1)
        s.T=np.zeros((3,len(W),s.d))
        for a in an:
            B=s.ev(np.cos(a)*e1+np.sin(a)*e2)*(2*np.pi/M)
            s.T[0]+=np.cos(a)**2*B; s.T[1]+=np.cos(a)*np.sin(a)*B; s.T[2]+=np.sin(a)**2*B
    def ev(s,X):
        out=np.zeros((len(X),s.d)); cur=-1
        for i,(l,v) in enumerate(s.bas):
            if l!=cur: Yl=Y(l,X); cur=l
            out[:,i]=Yl@v
        return out
    def Phi(s,a):
        E=[T@a for T in s.T]; g=E[0]*E[2]-E[1]**2
        J=E[0][:,None]*s.T[2]+E[2][:,None]*s.T[0]-2*E[1][:,None]*s.T[1]
        return s.Q@g, s.Q@J
    def resid(s,a):
        b,J1=s.Phi(a); g,J2=s.Phi(b); r=g/g[0]-a/a[0]; J=J2@J1
        return r, J/g[0]-np.outer(g,J[0])/g[0]**2-np.eye(s.d)/a[0]+np.outer(a,np.eye(s.d)[0])/a[0]**2, g[0]/a[0]
    def P(s,a):   # |Pi K|/|K|^2 for the body with density f (via h_L, and K=Pi L/c for a solution)
        lam=np.array([2*np.pi*np.polynomial.legendre.Legendre.basis(l).integ()(0) if False else 2*np.pi*quadP(l) for l in s.deg])
        b,_=s.Phi(a); c2=s.Phi(b)[0][0]/a[0]; c=np.sqrt(c2); VL=np.dot(lam*a,b)/3; VK=np.dot(lam*b/c,a)/3; return VL/VK**2
from functools import lru_cache
@lru_cache(None)
def quadP(l):
    x,w=np.polynomial.legendre.leggauss(l+4); x=(x+1)/2; w=w/2; return float(np.sum(w*x*lpmv(0,l,x)))
def newton(s,a,it=60):
    a=a/a[0]*np.sqrt(4*np.pi); r,J,_=s.resid(a); nr=np.linalg.norm(r)
    for k in range(it):
        st=np.linalg.lstsq(J,-r,rcond=1e-9)[0]; t=1.0
        while t>1e-4:
            b=a+t*st; b=b/b[0]*np.sqrt(4*np.pi); r2,J2,_=s.resid(b); n2=np.linalg.norm(r2)
            if np.isfinite(n2) and n2<nr*(1-0.1*t): break
            t/=2
        else: return a,nr
        a,r,J,nr=b,r2,J2,n2
        if nr<1e-12: break
    return a,nr
if __name__=='__main__':
    name=sys.argv[1]; N=int(sys.argv[2]); trials=int(sys.argv[3]); s=Sys(name,N); print(name,'N',N,'dim',s.d,'grid',len(s.W)); found={}
    a0=np.zeros(s.d); a0[0]=np.sqrt(4*np.pi); r,J,_=s.resid(a0); print('ball residual',np.linalg.norm(r),'P',s.P(a0),'conj min',3*np.pi**2/4)
    for tr in range(trials):
        amp=rng.uniform(0.2,3); g=s.F@(rng.normal(size=s.d)*np.exp(-s.deg*rng.uniform(0.02,0.4)))*amp
        if rng.random()<0.5: g=g/np.abs(g).max()*rng.uniform(1,4)
        a=s.Q@np.exp(g); a,nr=newton(s,a); f=s.F@a; mn=f.min()
        if nr<1e-9:
            fl=s.F@s.Phi(a)[0]; key=(round(s.P(a),5),bool(mn>-1e-7 and fl.min()>-1e-7)); found.setdefault(key,[0,mn,f.max(),np.abs(a[s.deg>=N-4]).max()]); found[key][0]+=1
        else: found.setdefault('no convergence',[0]); found['no convergence'][0]+=1
    for k in sorted(found,key=str): print(k,found[k])
