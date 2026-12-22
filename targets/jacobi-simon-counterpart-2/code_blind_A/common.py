# Common tools: polynomial Phi and constant a of [NPVY], local densities, spectral side of the sum rule.
import numpy as np
from numpy.polynomial import polynomial as Pn
from math import comb, pi

def moments(m):
    # (1/pi) int_{-2}^{2} x^k sqrt(4-x^2) dx = 2*Catalan(k/2) for even k
    return [0.0 if k%2 else 2.0*comb(k,k//2)/(k//2+1) for k in range(m+1)]

def phi_a(A):
    """A: coefficients, lowest degree first.  Returns (coefficients of Phi with Phi(0)=0, a)."""
    A=np.array(A,float); m=len(A)-1; mom=moments(m+1)
    a=sum(A[k]*mom[k] for k in range(m+1))
    d=np.zeros(m+2); d[1:]+=A
    # (x^k - z^k)/(x-z) = sum_{i=0}^{k-1} x^i z^{k-1-i}
    for k in range(1,m+1):
        for i in range(k):
            d[k-1-i]-=A[k]*mom[i]
    Phi=np.zeros(m+3); Phi[1:]=d/np.arange(1,m+3)
    return Phi,a

def free_diag(Phi):
    # <Phi(J_0) d_n, d_n> on Z: central binomials
    return sum(Phi[k]*comb(k,k//2) for k in range(0,len(Phi),2))

def diag_poly(Phi,p,q):
    """diagonal of Phi(J) for the finite Jacobi matrix with q[0..n-1], p[1..n-1] (p[0] unused), by banded Horner"""
    n=len(q); L=len(Phi)-1
    # store M as bands M[d][i] = M_{i,i+d}, d=-L..L ; build powers by recursion M <- M J
    B={0:np.full(n,Phi[L],float)}
    def mulJ(B):
        R={}
        for d,v in B.items():
            # M_{i,i+d} J_{i+d,i+d+e}
            idx=np.arange(n)+d; ok=(idx>=0)&(idx<n)
            w=np.zeros(n); w[ok]=v[ok]*q[idx[ok]]; R[d]=R.get(d,0)+w
            ok2=(idx>=0)&(idx+1<n); w=np.zeros(n); w[ok2]=v[ok2]*p[idx[ok2]+1]; R[d+1]=R.get(d+1,0)+w
            ok3=(idx>=1)&(idx<n); w=np.zeros(n); w[ok3]=v[ok3]*p[idx[ok3]]; R[d-1]=R.get(d-1,0)+w
        return R
    for k in range(L-1,-1,-1):
        B=mulJ(B); B[0]=B[0]+Phi[k]
    return B[0]

def H_partial(A,p,q,K=None,pad=None):
    """partial sums of H_A for the half-line matrix (p[1..],q[0..]), cut to sites where the diagonal is exact.
       returns array of cumulative sums of  <(Phi(J)-Phi(J_0))e_k,e_k> - (a/2)(log p_k + log p_{k+1})  (p_0:=1)"""
    Phi,a=phi_a(A); n=len(q); L=len(Phi)
    D=diag_poly(Phi,p,q); pf=np.ones(n); D0=diag_poly(Phi,pf,np.zeros(n))
    lp=np.log(np.where(np.arange(n)>0,p,1.0))
    e=D[:n-L]-D0[:n-L]-(a/2)*(lp[:n-L]+lp[1:n-L+1])
    return np.cumsum(e)

def Lambda_spec(A,p,q,npts=20001):
    """spectral side for a finite perturbation: p[1..n-1], q[0..n-1]; p_j=1,q_j=0 afterwards. Returns Lambda_A(J)."""
    A=np.array(A,float); n=len(q)
    pp=np.concatenate([p,[1.0,1.0]]); qq=np.concatenate([q,[0.0]])
    N=n+1   # J = J(N): p_k=1 for k>=N, q_k=0 for k>=N ; Delta = (p_N P_N - zeta P_{N-1}) zeta^N
    def u(x,zeta):
        P0=np.ones_like(x); P1=(x-qq[0])/pp[1]
        a_,b_=P0,P1
        for k in range(1,N):
            a_,b_=b_,((x-qq[k])*b_-pp[k]*a_)/pp[k+1]
        return b_-zeta*a_   # p_N=1
    # interior: theta in (0,pi), x=2cos th, zeta=e^{+-i th}
    th=(np.arange(npts)+0.5)*pi/npts
    x=2*np.cos(th); zeta=np.exp(-1j*th)
    val=np.log(np.abs(u(x.astype(complex),zeta))**2)
    Av=Pn.polyval(x,A)
    I=np.sum(val*Av*(2*np.sin(th))**2)*(pi/npts)/(2*pi)
    # eigenvalues outside: zeros of u on zeta in (-1,1): use a long truncated matrix instead
    M=n+4000
    P=np.ones(M); P[:len(p)]=p; Q=np.zeros(M); Q[:n]=q
    from scipy.linalg import eigh_tridiagonal
    lo=eigh_tridiagonal(Q,P[1:M],select='v',select_range=(2+1e-7,100),eigvals_only=True) if True else []
    hi=eigh_tridiagonal(Q,P[1:M],select='v',select_range=(-100,-2-1e-7),eigvals_only=True)
    from scipy.integrate import quad
    F=0.0
    for ev in lo: F+=quad(lambda s:Pn.polyval(2+s*s,A)*np.sqrt((2+s*s)**2-4)*2*s,0,np.sqrt(ev-2),epsabs=1e-13)[0]
    for ev in hi: F+=quad(lambda s:Pn.polyval(-2-s*s,A)*np.sqrt((2+s*s)**2-4)*2*s,0,np.sqrt(-ev-2),epsabs=1e-13)[0]
    return F+I,len(lo),len(hi)

def pmul(*fs):
    r=np.array([1.0])
    for f in fs: r=Pn.polymul(r,f)
    return r
