# Curated by Paata Ivanisvili
# Test of formula (6.4) of blind_reconstruction_A3.md: the part of degree 2 of alpha -> grad H_A(G(alpha)) for random real alpha and random even or
# general polynomials A (no zeros needed: the formula is an identity for every A).  grad H_A(x)_{2n+1} = Phi_A'(J)_{nn}, grad H_A(x)_{2n} = Phi_A'(J)_{n,n-1}-a_0/(2 p_n).
import numpy as np, math
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(3)
def sc(k): return 0. if k%2 else math.comb(k,k//2)/(k//2+1)          # (1/2pi) int t^k sqrt(4-t^2) dt
def dphi(A):
    d=P.polymul([0,1],A); r=np.zeros(max(len(A)-1,1))
    for k in range(1,len(A)):
        for i in range(k): r[i]+=A[k]*2*sc(k-1-i)
    return P.polysub(d,r),sum(A[k]*2*sc(k) for k in range(len(A)))
def G(a):                                                              # a on Z/N-window (zero near the ends), x_j on the same window
    A=lambda s:np.roll(a,s); j=np.arange(len(a)); x=np.where(j%2==0,2*(np.sqrt((1-A(3))*(1-A(2)**2)*(1+A(1)))-1),(1-A(2))*A(1)-(1+A(2))*A(3)); return x
def grad(x,A):
    N=len(x)//2; p=1+x[0::2]/2; q=x[1::2]; J=np.diag(q)+np.diag(p[1:],-1)+np.diag(p[1:],1); d,a0=dphi(A); M=np.zeros((N,N))
    for c in d[::-1]: M=M@J+c*np.eye(N)
    g=np.zeros(2*N); g[1::2]=np.diag(M); g[2::2]=np.diag(M,-1); g[0::2]-=a0/(2*p); return g
def conv(a,A):                                                         # A(J_0) as a convolution on sequences: 2cos(phi) -> S+S^{-1}
    y=np.zeros_like(a)
    for c in A[::-1]: y=np.roll(y,1)+np.roll(y,-1)+c*a
    return y
for trial in range(4):
    A=rng.normal(size=rng.integers(3,7)); n=120; a=np.zeros(n); a[40:80]=rng.normal(size=40)
    f=lambda e:(grad(G(e*a),A)+grad(G(-e*a),A))/2/e**2
    g0=grad(np.zeros(n),A); e=2e-3; num=((4*f(e)-f(2*e))/3-(4/e**2-1/(4*e**2))/3*g0)[20:100]
    La=np.roll(a,1)-np.roll(a,3); Sp=np.roll(a,2)+.5*(np.roll(a,1)+np.roll(a,3)); Sm=np.roll(a,2)-.5*(np.roll(a,1)+np.roll(a,3)); T=conv(La,A); j=np.arange(n)
    B=lambda b:np.concatenate([[0],np.cumsum(b)[:-1]])                  # B_{j+1}-B_j=b_j, B=0 at -infinity
    bp,bm=T*Sp,T*Sm; Bp,Bm=B(bp),B(bm); form=(-.5*(np.roll(Bp,-1)+Bp)+.5*(-1.)**j*(np.roll(Bm,-1)+Bm))[20:100]
    g1=((grad(G(e*a),A)-grad(G(-e*a),A))/2/e)[20:100]
    print('deg A = %d: sum of b^+ %.1e, of b^- %.1e (must vanish); g_1 against A(J_0)L alpha: %.1e; g_2 against (6.4): max error %.1e, max |g_2| %.2f'%(len(A)-1,bp.sum(),bm.sum(),abs(g1-T[20:100]).max(),abs(num-form).max(),abs(form).max()))
