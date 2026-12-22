# Hostile audit A: numerical test (evidence only) of Lemma 1 and Lemma 2 of constructor_A2.md by direct quadrature on the cylinder.
# int_G f(t,2 cos th) dG = |S^{d-2}| int int f sin^{d-2}(th) dth dt; the integrands are even in t; tanh-sinh rule in polar coordinates near (0,e).
import numpy as np
from scipy.special import gammaln, loggamma
from math import pi, sqrt, gamma
def ts(n,h):                                                # nodes on (0,1): x, 1-x, weights
    k=np.arange(-n,n+1)*h; u=np.exp(-pi*np.sinh(np.abs(k))); small=u/(1+u); w=h*pi*np.cosh(k)*u/(1+u)**2
    x=np.where(k<0,small,1-small); return x,w,small,k
X,W,SM,KK=ts(60,0.065)
def integrate(f,d,Tmax=300.):
    """f(t,C,R), R=2cosh t-C; the region t>0, 0<th<pi split at rho=1 (quarter disc) and the rest"""
    A=2*pi**((d-1)/2)/gamma((d-1)/2); tot=0.
    # quarter disc: t=rho cos phi, th=rho sin phi
    rho=np.where(KK<0,SM,1-SM)[:,None]; ph=(pi/2)*X[None,:]; w=W[:,None]*W[None,:]*pi/2*rho
    t=rho*np.cos(ph); th=rho*np.sin(ph)
    def val(t,th,w): 
        R=4*np.sinh(t/2)**2+4*np.sin(th/2)**2; return np.sum(w*f(t,2*np.cos(th),R)*np.sin(th)**(d-2))
    tot+=val(t,th,w)
    # th in (0,pi), t from sqrt(1-th^2)+ to infinity: t=t0+v, v=y/(1-y)
    for lo,hi in ((0,1),(1,pi)):
        th=lo+(hi-lo)*X[:,None]; t0=np.sqrt(np.clip(1-th**2,0,None)) if hi==1 else 0*th
        y=X[None,:]; om=np.where(KK<0,1-SM,SM)[None,:]; v=np.minimum(y/om,2*Tmax); m=(v<Tmax)
        t=t0+np.where(m,v,1.0); w=W[:,None]*(hi-lo)*W[None,:]/om**2*m
        tot+=val(t,th,w)
    return 2*A*tot
def gegen(l,d,x):
    lam=(d-2)/2; p0=np.ones_like(x); p1=x
    if l==0: return p0
    for n in range(1,l): p0,p1=p1,((2*n+2*lam)*x*p1-n*p0)/(n+2*lam)
    return p1
def Gf(u,x,D,eta): return np.exp(loggamma(x+u+1j*eta)-loggamma(x+D-u-1j*eta))
def cc(n,D): return gamma(D-n)/gamma(n-1)
def lemma1(a,d,l,tau):
    de=sum(a); u=[(de+1)/2-z for z in a]; D=d/2+1; x=(l-1)/2; e=tau/2
    return pi**(d/2)*cc(u[0]+u[1],D)*(np.conj(Gf(u[0],x,D,e))*Gf(u[1],x,D,e)).real
print('--- Lemma 1: transform of P^-a1 Q^-a2 R^-a3 (real part), quadrature / formula - 1')
for d,a in ((9,(1.9,1.2,1.6)),(12,(2.1,1.4,3.0)),(7,(0.8,0.6,1.1))):
    for l,tau in ((0,0.),(1,0.),(1,1.3),(2,0.7),(4,2.5)):
        # Re of the transform: the even part in t
        g=lambda t,C,R: (np.cosh((a[1]-a[0])*t)*np.cos(tau*t))*R**(-a[2])*gegen(l,d,C/2)
        I=integrate(g,d); J=lemma1(a,d,l,tau); print(f'  d={d} a={a} l={l} tau={tau}: {I/J-1:+.1e}')
print('--- Lemma 2: int_G beta psi dG against c_B psi^_1(0), B the kernel of [I], c_B=2(s-1)')
from itertools import permutations
def BI(s):
    def f(P,Q,R):
        k=lambda A,Bb,Cc: 0.5*(A+Bb-Cc)*(A*Bb)**(-(s+1)/2)
        # y: sides P,R, opposite Q;  z: sides Q,R, opposite P
        return P**(-(s+1)/2)*(R**((1-s)/2)-Q**((1-s)/2))+Q**(-(s+1)/2)*(R**((1-s)/2)-P**((1-s)/2))+(s-1)*(k(P,R,Q)+k(Q,R,P))
    return f
def S(a):
    per=sorted(set(permutations(a)))
    return lambda P,Q,R: sum(P**-x*Q**-y*R**-z for x,y,z in per)
for s,d,a in ((3.,6,(1.2,0.8,1.0)),(3.,7,(1.7,0.9,1.4)),(2.5,6,(1.6,0.7,1.2)),(5.,9,(1.7,0.9,1.4)),(5.,12,(3.0,1.6,2.4)),(4.3,9,(1.1,1.7,1.9))):
    B=BI(s); F=S(a); assert abs(sum(a)-(d-s))<1e-12
    f=lambda t,C,R: B(np.exp(t),np.exp(-t),R)*F(np.exp(t),np.exp(-t),R)
    g=lambda t,C,R: C/2*F(np.exp(t),np.exp(-t),R)
    I=integrate(f,d,22.); J=integrate(g,d,60.); print(f'  (s,d)=({s},{d}) a={a}: int beta psi = {I:.10g}, 2(s-1) psi^_1(0) = {2*(s-1)*J:.10g}, ratio-1 = {I/(2*(s-1)*J)-1:+.1e}; psi^_1(0) from Lemma 1: {sum(2*lemma1(p,d,1,0.) for p in ((a[0],a[1],a[2]),(a[1],a[2],a[0]),(a[2],a[0],a[1])))/J-1:+.1e}')
print('--- Table 3 directly from the definition: psi^_l(tau) of the three certificates by quadrature on the cylinder, divided by the sum of the absolute values of its terms; second number: from (4.3)/(2.1)')
import json
from fractions import Fraction as Fr
from numpy.polynomial.legendre import leggauss
C=json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../code_A2/certificates_dual.json'))
xg,wg=leggauss(40)
def grid(ed): ed=np.array(ed); return ((ed[:-1,None]+ed[1:,None])/2+(ed[1:,None]-ed[:-1,None])/2*xg[None,:]).ravel(),((ed[1:,None]-ed[:-1,None])/2*wg[None,:]).ravel()
def lgG(u,x,D,e): return loggamma(x+u+1j*e)-loggamma(x+D-u-1j*e)
for c in C:
    s,d=c['s'],c['d']; de=d-s; u0=(Fr(de+3,2)-c['sh'])/3; D=d/2+1
    t,wt=grid([0,.1,.2,.35,.5,.75,1,1.4,2,2.8,4,6,9,14,20,30]); th,wh=grid(np.linspace(0,np.pi,33)); T,H=np.meshgrid(t,th,indexing='ij'); W=wt[:,None]*wh[None,:]
    R=4*np.sinh(T/2)**2+4*np.sin(H/2)**2; lR=np.log(R); ls=(d-2)*np.log(np.sin(H)); x=np.cos(H); lam=(d-2)/2
    lc=np.log(4)+(d-1)/2*np.log(np.pi)-gammaln((d-1)/2)          # 2*|S^{d-2}|
    res=[]
    for l,tau in ((0,0.),(1,0.),(1,1.),(2,.5),(3,2.),(6,0.)):
        P=gegen(l,d,x)*np.cos(tau*T); S=A=0.; F=0.; xl=(l-1)/2; e=tau/2
        for k,v in c['kappa'].items():
            idx=tuple(map(int,k.split(','))); a=[float(Fr(de+1,2)-u0-i) for i in idx]; n=len(set(idx)); eps=.5 if n==3 else 1.; K=float(Fr(v))*eps
            per=sorted(set(permutations(a))); q=0.
            for y in per: q=q+np.exp((y[1]-y[0])*T-y[2]*lR+ls+lc-60.)
            I=np.sum(W*q*P); S+=K*I; A+=abs(K)*np.sum(W*q*np.abs(P))
            u=[float(u0)+i for i in idx]; z=0.
            for i,j in ((0,1),(1,2),(2,0)):
                w=u[i]+u[j]; z+=np.exp(np.conj(lgG(u[i],xl,D,e))+lgG(u[j],xl,D,e)+gammaln(D-w)-gammaln(w-1)+d/2*np.log(np.pi)-60.).real
            F+=K*2*z/{3:1,2:2,1:6}[n]
        res.append(f'(l,tau)=({l},{tau:g}): {S/A:+.6e} / {F/A:+.6e}')
    print(f'  (s,d)=({s},{d}): '+'; '.join(res),flush=True)
