# Curated by Paata Ivanisvili
# sections {q: q^T Q(s)^-1 q<=1}, det Q=sigma(s)^2 fixed. Q_t(s) = geodesic in SPD(2) from Q_0(s) to Q_1(s). Is |Pi K_t| convex in t?  (|K_t| is constant)
import numpy as np, sys, time
from sph import Sph
S=Sph(36); X=S.vec.reshape(3,-1).T; rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2])
ns,nt=60,48; u,wu=np.polynomial.legendre.leggauss(ns); al=u*np.pi/2; s=np.sin(al); ws=wu*np.pi/2*np.cos(al); th=2*np.pi*(np.arange(nt)+.5)/nt; TH=np.stack([np.cos(th),np.sin(th)],1)
def fm(M,f): w,V=np.linalg.eigh(M); return np.einsum('ijk,ik,ilk->ijl',V,f(w),V)
def expE(E,l=1.): 
    M=np.zeros((len(E),2,2)); M[:,0,0]=E[:,0]; M[:,1,1]=-E[:,0]; M[:,0,1]=M[:,1,0]=E[:,1]; return fm(M,lambda w:np.exp(l*w))
def geo(P0,P1,t): r=fm(P0,np.sqrt); ri=fm(P0,lambda w:w**-.5); return r @ fm(ri @ P1 @ ri,lambda w:w**t) @ r
def volPi(sigf,P):   # Q=sig*P, det P=1
    h=1e-5; sg=sigf(s); Pm,P0,Pp=P(s-h),P(s),P(s+h); inv=np.linalg.inv; Qi=lambda sg,P: inv(P)/sg[:,None,None]
    dQi=(Qi(sigf(s+h),Pp)-Qi(sigf(s-h),Pm))/(2*h); r=fm(P0*sg[:,None,None],np.sqrt); ri=inv(r)
    B=r @ dQi @ r; X1=.5*np.einsum('lj,ijk,lk->il',TH,B,TH)*sg[:,None]; Xp=np.einsum('ijk,lk->ilj',ri,TH)*sg[:,None,None]
    V=np.concatenate([Xp,X1[...,None]],2).reshape(-1,3); w=np.repeat(ws,nt)*2*np.pi/nt
    hh=.5*np.abs(X @ V.T) @ w; a=S.ana(hh.reshape(S.Nt,S.Np)); H=S.hess(a); f=H[3]*H[5]-H[4]**2; return S.av(H[0]*f)*4*np.pi/3
def rnd(sc,odd=True):
    c=rng.normal(size=(2,5))*sc
    return lambda s: np.stack([sum(c[i,j]*s**j for j in range(5)) for i in range(2)],1)
t0=time.time(); k=0; bad=0; worst=9
while time.time()-t0<T:
    g=rng.normal(size=3)*.12; sigf=lambda s,g=g: (1-s*s)*(1+g[0]*s+g[1]*s**2+g[2]*s**4); 
    if sigf(s).min()<=0: continue
    sc=rng.choice([.1,.25,.4]); E0,E1=rnd(sc),rnd(sc); P0=lambda s:expE(E0(s)); P1=lambda s:expE(E1(s))
    v=[volPi(sigf,lambda s,t=t: geo(P0(s),P1(s),t)) for t in (0,.25,.5,.75,1)]; k+=1
    d=np.array([v[i-1]+v[i+1]-2*v[i] for i in (1,2,3)])/v[2]; m=d.min(); bad+=(m<-1e-5)
    if k<=6 or m<worst: worst=min(worst,m); print(k,'sc',sc,'values/v2',np.round(np.array(v)/v[2],6),'2nd diff',d.round(6),flush=True)
print('tests',k,'bad',bad,'worst',worst)
