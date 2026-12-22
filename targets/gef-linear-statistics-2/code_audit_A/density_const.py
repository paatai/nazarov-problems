# Curated by Paata Ivanisvili
# Hostile audit A of N078: test of the joint density of the zeros (Section 3.2 of the report)
# constant in the joint density of the zeros of p_N(z)=sum zeta_k (sqrt N z)^k/sqrt(k!) (uniform random order):
#   f(z)=A_N prod_{i!=j}|z_i-z_j| S(z)^{-(N+1)}, S=(N/pi) int prod|w-z_j|^2 e^{-N|w|^2} = sum |b_k|^2 k!/N^k,  A_N = prod_{k<=N} k! /(pi^N N^{N(N+1)/2})
# test: E[ g ] for the test function g = exp(-sum|z_j|^2) by (i) direct simulation, (ii) importance sampling from i.i.d. points
import numpy as np, math
rng=np.random.default_rng(3)
def logA(N): return sum(math.lgamma(k+1) for k in range(1,N+1))-N*math.log(math.pi)-N*(N+1)/2*math.log(N)
def S(z,N):
    b=np.poly(z)            # b[0]=1 is the coefficient of w^N
    return sum(abs(b[N-k])**2*math.exp(math.lgamma(k+1)-k*math.log(N)) for k in range(N+1))
for N in (1,2,3,4):
    M=60000 if N<4 else 80000
    # (i)
    acc=[]
    for _ in range(M):
        c=(rng.normal(size=N+1)+1j*rng.normal(size=N+1))/np.sqrt(2)
        c=c*np.array([N**(k/2)/math.sqrt(math.factorial(k)) for k in range(N+1)])
        r=np.roots(c[::-1]); acc.append(math.exp(-np.sum(np.abs(r)**2)))
    a=np.array(acc)
    # (ii) proposal density (1/pi) q/(1+q|z|^2)^2
    q=1.0; U=rng.uniform(size=(M,N)); R=np.sqrt(U/(1-U)/q); Z=R*np.exp(2j*np.pi*rng.uniform(size=(M,N)))
    lw=[]
    for z in Z:
        d=np.abs(z[:,None]-z[None,:]); np.fill_diagonal(d,1.0)
        lf=logA(N)+np.sum(np.log(d))-(N+1)*math.log(S(z,N))
        lp=np.sum(np.log(q/np.pi)-2*np.log(1+q*np.abs(z)**2))
        lw.append((lf-lp,-np.sum(np.abs(z)**2)))
    lw=np.array(lw); w=np.exp(lw[:,0]); g=np.exp(lw[:,1])
    print(f"N={N}: total mass of f = {w.mean():.3f} +- {w.std()/np.sqrt(M):.3f};  E g: direct {a.mean():.4f} +- {a.std()/np.sqrt(M):.4f}, from f {np.mean(w*g):.4f} +- {np.std(w*g)/np.sqrt(M):.4f};  (log A_N)/N^2+3/4 = {logA(N)/N**2+0.75:.3f}",flush=True)
for N in (10,100,1000,10000): print(N, "(log A_N)/N^2 + 3/4 =",round(logA(N)/N**2+0.75,5))
