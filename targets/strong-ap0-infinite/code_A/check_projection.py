# Curated by Paata Ivanisvili
# Floating point check of inequality (7.1) of constructor_A.md on random dyadic matrix weights (C and C_3 estimated by optimization over y).
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def rand_weight(d,N,amp):
    # multiplicative random dyadic matrix weight, cells 2^N
    M=2**N; L=np.array([np.eye(d)]*M)
    for k in range(N):
        for i in range(2**k):
            a=rng.normal(size=(d,d))*amp; b=rng.normal(size=(d,d))*amp; s=2**(N-k)
            from scipy.linalg import expm
            L[i*s:i*s+s//2]=expm(a)@L[i*s:i*s+s//2]; L[i*s+s//2:(i+1)*s]=expm(-a+0.3*b)@L[i*s+s//2:(i+1)*s]
    return np.einsum('tki,tkj->tij',L,L)
def haar(N):
    M=2**N;H=[];I=[]
    for k in range(N):
        s=2**(N-k)
        for i in range(2**k):
            h=np.zeros(M);h[i*s:i*s+s//2]=-1;h[i*s+s//2:(i+1)*s]=1;H.append(h*2**(k/2));I.append((k,i))
    return np.array(H),I
def run(d,N,amp):
    W=rand_weight(d,N,amp);Wi=np.linalg.inv(W);M=2**N;H,I=haar(N)
    C=1
    for k in range(N+1):
        s=2**(N-k)
        for i in range(2**k):
            A=np.linalg.inv(W[i*s:(i+1)*s].mean(0)); V=Wi[i*s:(i+1)*s]
            f=lambda y:-(0.5*np.mean(np.log(np.einsum('i,tij,j->t',y,V,y)))-0.5*np.log(y@A@y))
            best=min(minimize(f,rng.normal(size=d)).fun for _ in range(3)); C=max(C,np.exp(-best))
    # C3 = sup over y of best constant for u=1/(W^{-1}y,y)
    C3=1
    for _ in range(200):
        y=rng.normal(size=d); u=1/np.einsum('i,tij,j->t',y,Wi,y)
        Mu=(H*u)@H.T/M; Du=np.array([u[i*2**(N-k):(i+1)*2**(N-k)].mean() for k,i in I])
        C3=max(C3,eigh(Mu,np.diag(Du),eigvals_only=True)[-1])
    WI=[W[i*2**(N-k):(i+1)*2**(N-k)].mean(0) for k,i in I]; n=len(I)
    MW=np.einsum('at,bt,tij->aibj',H,H,W,optimize=True).reshape(n*d,n*d)/M
    DW=np.zeros_like(MW)
    for a in range(n): DW[a*d:(a+1)*d,a*d:(a+1)*d]=WI[a]
    worst=0
    for m in range(1,N):
        idx=np.array([k<m for k,i in I]).repeat(d); P=np.diag(idx.astype(float)); R=np.eye(n*d)-P
        for lam in np.exp(np.linspace(-6,6,25)):
            # sup ||P f||^2 / ((1+lam)C^2||f||^2+(1+1/lam)C^2 C3 D(f-Pf)) <= 1 for all lam  <=> (7.1)
            B=(1+lam)*C**2*MW+(1+1/lam)*C**2*C3*R@DW@R
            worst=max(worst,eigh(P@MW@P,B,eigvals_only=True)[-1])
    KN=eigh(MW,DW,eigvals_only=True)[-1]
    A2=max(np.max(np.real(np.linalg.eigvals(W[i*2**(N-k):(i+1)*2**(N-k)].mean(0)@Wi[i*2**(N-k):(i+1)*2**(N-k)].mean(0)))) for k in range(N) for i in range(2**k))
    return C,C3,A2,worst,KN
print(' d N amp |   C     C_3     A_2 |  sup of (7.1) ratio (<=1) | K_N')
for d,N,amp in ((1,5,.5),(2,4,.3),(2,5,.6),(3,4,.5),(3,5,.4),(4,4,.7)):
    print(d,N,amp,'| %.3f %.3f %.2f | %.4f | %.3f'%run(d,N,amp))
