# Curated by Paata Ivanisvili
# Floating point checks for Section 9 of constructor_A.md: the pinching inequality (9.2) and the bound D(f) <= 8 N g_0.
import numpy as np, sys
from scipy.linalg import toeplitz, eigh
def g(beta,N):
    f=np.zeros(max(N,2)); f[0]=1; f[1]=2*beta
    for n in range(1,len(f)-1): f[n+1]=(2*beta*f[n]+(n-1)*f[n-1])/(n+1)
    c=f/2; c[0]=1; return c[:N]
# (9.2): pinching, with g0=1 normalisation (G -> G/g0, G^{-1} -> g0 G^{-1})
worst=0
for beta in (.2,.5,.8):
    rho=np.sin(np.pi*beta/2)
    for N in (3,6,12):
        G=toeplitz(g(beta,N)); Gi=np.linalg.inv(G)
        for M in (G,Gi):
            for j in range(N):
                for q in np.linspace(-1,1,9):
                    S0=np.eye(N); S0[:j,:j]=1; S0[:j,j]=q; S0[j,:j]=q
                    P=np.zeros((N,N)); P[:j,:j]=M[:j,:j]
                    for k in range(j,N): P[k,k]=M[k,k]
                    worst=max(worst,eigh(M*S0,P,eigvals_only=True)[-1]/(1+rho))
print('pinching ratio (<=1):',worst)
# imbedding part of Section 9
for beta,N,L in ((.5,2,5),(.5,3,4),(.8,3,4)):
    G=toeplitz(g(beta,N)); R=2**L; T=L*N+4; M=2**T; t=(np.arange(M)+.5)/M
    mu=np.array([(-1)**k*2*np.pi*R**(k+1) for k in range(N)],float)
    f=np.exp(1j*np.outer(t,mu)); D=0; tot=0
    diff=mu[:,None]-mu[None]
    for m in range(T):
        s=2**(T-m); F=f.reshape(2**m,s,N); a=(F[:,s//2:].sum(1)-F[:,:s//2].sum(1))/M*2**(m/2)
        ell=2.0**(-m-1); c=(np.arange(2**m)+.5)/2**m; Sinc=np.sinc(diff*ell/np.pi)
        ph=np.exp(1j*np.outer(c,mu)); b=np.conj(ph)*a      # D(c)^* f_I
        D+=np.real(np.einsum('ik,kl,il->',np.conj(b),G*Sinc,b)); tot+=(np.abs(a)**2).sum()
    one=np.ones(N); print(f'beta={beta} N={N} R={R}: D(f)/(N g0)={D/N:.4f} (<=8), (G1,1)/(N g0)={one@G@one/N:.4f}, ratio K>={one@G@one/D:.4f}, Parseval {tot:.4f}')
