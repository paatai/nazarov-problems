# (1) Lemma 5.2 on stationary cones: T = S^p(1) x S^p(1) in R^{2p+2}, n=2p, the cone over T is a minimal (n+1)-dimensional cone with boundary T.
#     u(r) = potential of H^n|_T at the points r*x, x in T.  Claim: u(r) <= u(1) for 0<=r<=1.
# (2) flat measure: the kernel b(t) = int over S^{n-1} of B; int b = 0 and its Fourier transform is >= 0 (so Q_y >= 0, = O(1/L) for slow cut-offs).
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(200)
def graded(a,b,m=16):   # graded towards a
    e=np.concatenate([[0],2.0**-np.arange(m,-1,-1)]); X=[];W=[]
    for l,r in zip(e[:-1],e[1:]): X.append(a+(b-a)*(l+(r-l)*(gx+1)/2)); W.append((b-a)*(r-l)/2*gw)
    return np.concatenate(X),np.concatenate(W)
gx,gw=leggauss(24)
print('(1) u(r)-u(1) on the cone over S^p x S^p, r = 0,.2,.4,.6,.8,.9,.99')
for p in (1,2,3):
    n=2*p; a,wa=graded(0,np.pi); A1,B1=np.meshgrid(a,a,indexing='ij'); W=np.outer(wa,wa)*np.sin(A1)**(p-1)*np.sin(B1)**(p-1)
    def u(r):
        d2=2*(r*r+1)-2*r*(np.cos(A1)+np.cos(B1))
        d2=np.where(np.abs(r-1)<1e-12,4*np.sin(A1/2)**2+4*np.sin(B1/2)**2,d2)
        return -np.sum(W*d2**((1-n)/2))/(n-1)
    print('   p=%d n=%d:'%(p,n),np.array([u(r)-u(1.) for r in (0,.2,.4,.6,.8,.9,.99)]))
print('(2) flat measures: int b(t) dt and min of the Fourier transform on [0,30]')
for n in (2,3,4,6):
    from math import gamma,pi
    th,wt=graded(0,np.pi); sph=2*pi**((n-1)/2)/gamma((n-1)/2) if n>2 else 2.0
    t,wtt=graded(0,1.0,22); t2=np.concatenate([1+j+(gx+1)/2 for j in range(40)]); t=np.concatenate([t,t2]); wtt=np.concatenate([wtt,np.tile(gw/2,40)])
    def BB(t,m1):   # B(x,z)(|x||z|)^n for |x|=1, |z|=h=e^{-t}, t>0; m1=1-cos; no loss for large t
        h=np.exp(-t); c=1-m1; D2=np.expm1(-t)**2+2*h*m1; D=np.sqrt(D2); L=np.where(t>.5,np.log1p(-2*h*c+h*h),np.log(D2))
        return h**n*D**(1-n)-h+(n-1)*h**n*(1-h*c)*D**(-n-1)+np.expm1((1-n)/2*L)/h+(n-1)*(h-c)*D**(-n-1)
    T,TH=np.meshgrid(t,th,indexing='ij'); m1=2*np.sin(TH/2)**2
    b=BB(T,m1)@(wt*np.sin(th)**(n-2))*sph
    tau=np.linspace(0,30,301); F=np.array([2*np.sum(wtt*b*np.cos(s*t)) for s in tau])
    print(f'   n={n}: int b = {F[0]:.2e}   int|b| = {2*np.sum(wtt*np.abs(b)):.3f}   min over tau>=0.1: {F[1:].min():.3e}')
