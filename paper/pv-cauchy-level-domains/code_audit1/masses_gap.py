# Curated by Paata Ivanisvili
# Theorem 1.6: maximal energy of n ordered charges on [-1,1]; forces, and the bound 4 m_a m_b/m^2 for the gaps.
import numpy as np
rng=np.random.default_rng(3)
def solve(m):
    n=len(m); od=[j for j in range(n-1,-1,-1) if j%2==0]+[j for j in range(n) if j%2==1]     # ...,5,3,1,2,4,6,... (index j+1)
    M=m[od]; x=np.linspace(-1,1,n)
    for it in range(4000):                                        # damped Newton for the inner points (concave problem)
        D=x[:,None]-x[None]+np.eye(n); A=1/D; np.fill_diagonal(A,0)
        g=(M*(A @ M))[1:-1]; H=(M[:,None]*M[None]*A**2); H=H-np.diag(H.sum(1)); H=H[1:-1,1:-1]
        p=np.linalg.solve(-H,g); s=1.0
        E=lambda x: np.sum((np.triu(M[:,None]*M[None],1)*np.log(np.abs(x[None]-x[:,None])+np.eye(n))))
        while True:
            y=x.copy(); y[1:-1]+=s*p
            if (np.diff(y)>0).all() and E(y)>=E(x)-1e-15: break
            s/=2
            if s<1e-14: break
        x=y
        if np.abs(s*p).max()<1e-15: break
    D=x[:,None]-x[None]+np.eye(n); A=1/D; np.fill_diagonal(A,0); C=A @ M
    return M,x,C
for name,m in [('2^-j',2.0**-np.arange(1,15)),('1/j^2',1/np.arange(1.,31)**2),('random',rng.uniform(0,1,20)**3+1e-3)]:
    M,x,C=solve(m); T=M.sum(); gap=np.diff(x); q=gap/(4*M[1:]*M[:-1]/T**2)
    f=M[-1]*C[-1]; print('%7s n=%d  max|C_j| inside %.1e  2f - sum m_j m_k = %.1e  min gap/bound = %.3f'%(name,len(m),abs(C[1:-1]).max(),2*f-(T**2-(M**2).sum())/2,q.min()))
