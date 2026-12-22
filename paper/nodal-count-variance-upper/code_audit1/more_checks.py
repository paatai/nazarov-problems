import numpy as np, itertools
from math import pi,lgamma,log,factorial
from scipy.special import jv,j0,j1
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(1)

print("== Lemma 6.1: integral formula for E_k^(n) and rate of convergence of the modes")
import sys; sys.path.insert(0,'.')
from two_point import lam,tmat
def lhs(n,k,r):
    nb=np.sqrt(n*(n+1)); return lam(n,k,np.array([np.cos(r/nb)]))[k,0]
def rhs(n,k,r,M=4096):
    nb=np.sqrt(n*(n+1)); al=2*pi*np.arange(M)/M
    W=(np.cos(r/nb)+1j*np.sin(r/nb)*np.cos(al))**n         # y=(r,0)
    c=np.exp(.5*(lgamma(n+k+1)+lgamma(n-k+1))-lgamma(n+1))
    return c*(1j)**(-k)*np.mean(W*np.exp(1j*k*al))
m=0
for n in (5,20,100):
    for k in range(0,min(n,8)+1):
        for r in (0.7,3.0,6.5):
            m=max(m,abs(lhs(n,k,r)-rhs(n,k,r)))
print("max |difference of the two sides| = %.1e"%m)
for n in (50,200,800):
    s=sum(abs(lhs(n,abs(k),6.0)-jv(abs(k),6.0)) for k in range(-12,13)); print("n=%d  sum_k |lambda_k(6)-J_k(6)| = %.2e   times n: %.2f"%(n,s,s*n))

print("== Lemma 2.3 for random isotropic tensors, q=2,3,4, finite n")
def corr(q,K,T):
    d=2*K+1; idx=[k for k in itertools.product(range(-K,K+1),repeat=q) if sum(k)==0]
    def rand():
        P=np.zeros((d,)*q,complex)
        for k in idx: P[tuple(a+K for a in k)]=rng.normal()+1j*rng.normal()
        S=np.zeros_like(P)
        for p in itertools.permutations(range(q)): S+=np.transpose(P,p)
        return S/np.sqrt((abs(S)**2).sum())
    A,B=rand(),rand(); C=A
    for s in range(q): C=np.moveaxis(np.tensordot(T.T,C,axes=(1,s)),0,s)
    return abs((C*np.conj(B)).sum())
def best(q,K,T,it=60):
    # power iteration for the largest correlation between isotropic symmetric tensors
    d=2*K+1; g=np.indices((d,)*q).sum(0)-q*K; mask=(g==0)
    def sym(P): return sum(np.transpose(P,p) for p in itertools.permutations(range(q)))/factorial(q)*mask
    A=sym(rng.normal(size=(d,)*q)+0j); A/=np.sqrt((abs(A)**2).sum())
    for _ in range(it):
        C=A
        for s in range(q): C=np.moveaxis(np.tensordot(T.T,C,axes=(1,s)),0,s)
        C=sym(C); v=np.sqrt((abs(C)**2).sum()); B=C/v; C=B
        for s in range(q): C=np.moveaxis(np.tensordot(np.conj(T),C,axes=(1,s)),0,s)
        A=sym(C); A/=np.sqrt((abs(A)**2).sum())
    return v
worst={}
for n,K,th in ((30,2,.15),(30,2,.4),(30,2,1.2),(60,3,.1),(60,3,.3),(60,3,.9),(60,4,.2),(60,4,.5)):
    T=tmat(n,K,th).real; kap=np.linalg.norm(T,2); tau=max((T**2).sum(0).max(),(T**2).sum(1).max())
    out=[]
    for q in (2,3,4):
        if (2*K+1)**q>7000: continue
        v=best(q,K,T); b=kap**(q-2)*tau; out.append("q=%d: max corr %.4f <= %.4f"%(q,v,b)); worst[q]=max(worst.get(q,0),v/b)
    print("n=%d K=%d D=%.1f kappa=%.3f tau=%.3f | "%(n,K,np.sqrt(n*(n+1))*np.sin(th),kap,tau)+"; ".join(out))
print("largest quotient correlation/bound:",{q:round(v,3) for q,v in worst.items()})

print("== ||h_n||^2 = 576 n^2 log n + O(n^2)")
for n in (25,100,400,1600):
    x,w=leggauss(2*n+2); p0,p1=np.ones_like(x),x.copy()
    for k in range(1,n): p0,p1=p1,((2*k+1)*x*p1-k*p0)/(k+1)
    v=24*(4*pi*n*(n+1))*(2*pi*n*(n+1))*(w*p1**4).sum()/n**2
    print("n=%d  ||h_n||^2/n^2 - 576 log n = %.1f"%(n,v-576*log(n)))

print("== Lemma 5.2: mean square of the Fourier transform of a square over directions, chord formula and size")
def M_direct(R,r,N=20000):
    t=2*pi*(np.arange(N)+.5)/N; a,b=r*np.cos(t),r*np.sin(t)
    f=lambda c:np.where(abs(c)<1e-12,R,2*np.sin(c*R/2)/np.where(abs(c)<1e-12,1,c))
    return np.mean((f(a)*f(b))**2)
def M_chord(R,r,Nf=1500,Np=1500):
    ph=(np.arange(Nf)+.5)/Nf*(pi/4); tot=0
    vv=np.linspace(0,r*R*np.sqrt(2)+1e-9,200001); F=np.concatenate([[0],np.cumsum(.5*(vv[1:]*j1(vv[1:])+vv[:-1]*j1(vv[:-1]))*np.diff(vv))])
    for f in ph:
        c,s=np.cos(f),np.sin(f); h=(c+s)/2*R; p=(np.arange(Np)+.5)/Np*h
        flat=(c-s)/2*R; Lam=np.where(p<flat,R/c,(h-p)/(s*c))
        tot+=np.sum(np.interp(r*Lam,vv,F))*h/Np*2
    return 2/r**3*tot*(pi/4)/Nf*4
for R,r in ((10,.5),(10,1.5),(40,.3),(40,1.)): 
    a,b=M_direct(R,r),M_chord(R,r); print("R=%g r=%g direct %.5g chord %.5g   M r^2.5/R^1.5 = %.3f"%(R,r,a,b,a*r**2.5/R**1.5))
