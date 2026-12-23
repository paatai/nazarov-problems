# Numerical sanity checks for the proof of Theorem 1 (evidence only; nothing here is used in the proof).
import numpy as np, itertools
from numpy.polynomial.legendre import leggauss
from scipy.special import sici
x,w=leggauss(800); ph=(x+1)*np.pi/4; S=np.cos(ph); W=w*np.pi/4*np.sin(ph); V=1-S**2      # s in (0,1), graded at 1
def chat(A): return (np.cos(A)+1j*S*np.sin(A))*np.exp(-1j*S*A)
def Sfun(A):
    p=np.ones_like(S,complex)
    for a in A: p*=chat(a)
    return 2*(W/V*(1-p.real)).sum()
def Cin(z): return np.euler_gamma+np.log(z)-sici(z)[1] if z>0 else 0.
N=4000; k=np.arange(-N,N+1)
def law(A): return np.sin(A)**2/(np.pi*k-A)**2
# (1) Fourier series of chat_A with weights sin^2A/(pi k-A)^2
for A in (.4,1.3,2.5,-3.9,7.7):
    s=np.array([0.,.3,-.8,.95]); lhs=(np.cos(A)+1j*s*np.sin(A))*np.exp(-1j*s*A)
    rhs=(law(A)[None,:]*np.exp(1j*np.pi*k[None,:]*(1-s[:,None]))).sum(1); print('series',A,np.abs(lhs-rhs).max(),'sum of weights',law(A).sum())
# (2) S(A) = E Cin(2 pi |X|), one and two entries
L=np.array([Cin(2*np.pi*abs(j)) for j in range(0,2*N+1)])
print('S one entry',Sfun([1.1]),(law(1.1)*L[np.abs(k)]).sum(),Cin(2.2))
from scipy.signal import fftconvolve
for A in ([.9,1.7],[.9,-1.7]):
    q=fftconvolve(law(A[0]),law(A[1])); kk=np.arange(-2*N,2*N+1); print('S two entries',A,Sfun(A),(q*L[np.abs(kk)]).sum())
# (3) P(X=k) >= P(X=-k) for sums, and S decreases when signs are flipped
rng=np.random.default_rng(0); worst=9; wS=9
for it in range(300):
    A=rng.exponential(rng.choice([.3,1,3]),rng.integers(1,6)); q=np.ones(1)
    for a in A:
        q=fftconvolve(q,np.sin(a)**2/(np.pi*np.arange(-400,401)-a)**2)
    c=len(q)//2; worst=min(worst,(q[c+1:c+300]-q[c-1:c-300:-1]).min())
    e=rng.choice([-1,1],len(A)); wS=min(wS,Sfun(A)-Sfun(A*e))
print('min P(X=k)-P(X=-k):',worst,'  min S(|A|)-S(A):',wS)
# (4) same signs: average over theta of prod phi_theta(l a_j) = prod (1+l a_j)e^{-l a_j}
t=(np.arange(200000)+.5)*np.pi/200000; u=np.tan(t/2); c2=np.cos(t/2)**2
for a in ([.7],[.5,1.4,.2]):
    p=np.ones_like(t,complex)
    for v in a: p*=c2*np.exp(1j*v*u)+(1-c2)*np.exp(-1j*v/u)
    print('mean value',p.mean(),np.prod([(1+v)*np.exp(-v) for v in a]))
# (5) the kernel norm M(a) for all sign patterns, small n
def M(a):
    a=np.array(a,float); y=np.array(list(itertools.product([1,-1],repeat=len(a))),float); nm=(y<0).sum(1); n=len(a)
    Pm=((1+S)[None,:]/2)**(n-nm)[:,None]*((1-S)[None,:]/2)**nm[:,None]
    return (np.abs((y@a)[:,None]-S[None,:]*a.sum())*Pm*W/V).sum()
b=max(M(v/np.linalg.norm(v)) for v in rng.standard_normal((400,6))); print('max M(a)/|a| over random a, n=6:',b,' sqrt(pi/2)=',np.sqrt(np.pi/2))
