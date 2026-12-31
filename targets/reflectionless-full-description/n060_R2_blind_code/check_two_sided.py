# Curated by Paata Ivanisvili
# Numerical illustration (not part of the proofs).
# (1) two-sided weights that are not light: equilibria of the particles -n..m in a harmonic confinement, gaps near 0 relative to the first gap,
#     for different truncations (n,m).  (2) the constants of Proposition 1 and 2 on random equilibria.
import numpy as np
def equilibrium(w,beta,it=200):
    n=len(w); g=np.full(n-1,(w.sum())**(1/(1+beta))/n)          # unknown: log gaps, Newton with damping on the gap equations
    L=np.log(g)
    def F(L):
        x=np.concatenate([[0],np.cumsum(np.exp(L))]); D=x[:,None]-x[None,:]; np.fill_diagonal(D,1); K=np.sign(D)*np.abs(D)**(-beta); np.fill_diagonal(K,0)
        f=K.dot(w); return (np.diff(f)-np.exp(L))/( (w[1:]+w[:-1])*np.exp(-beta*L)),x
    def J(L,f0,h=1e-6):
        M=np.zeros((n-1,n-1))
        for i in range(n-1): L2=L.copy(); L2[i]+=h; M[:,i]=(F(L2)[0]-f0)/h
        return M
    for _ in range(it):
        f,x=F(L); 
        if np.abs(f).max()<1e-12: break
        d=np.linalg.solve(J(L,f),-f); d*=min(1,1.0/np.abs(d).max()); L=L+d
    return np.exp(L),x,np.abs(F(L)[0]).max()
beta=0.5
for base in [1.0,2.0,6.0]:
    print("weights",base,"^|j| :  gaps g_-2/g_0, g_-1/g_0, g_1/g_0, g_2/g_0")
    for (n,m) in [(6,6),(6,12),(12,6),(12,12),(12,14),(16,12)]:
        j=np.arange(-n,m+1); w=base**np.abs(j).astype(float); g,x,r=equilibrium(w,beta); c=n
        print("  n=%2d m=%2d"%(n,m),np.round([g[c-2]/g[c],g[c-1]/g[c],g[c+1]/g[c],g[c+2]/g[c]],6),"residual %.0e"%r)
rng=np.random.default_rng(0); up=0; lo=9
for _ in range(60):
    n=25; w=np.exp(rng.normal(size=n)*rng.choice([0.5,2,4])); beta=rng.choice([0.2,0.5,0.8]); g,x,r=equilibrium(w,beta)
    if r>1e-8: continue
    for i0 in range(5,20):
        y=x-x[i0]
        for i in range(i0+1,n):
            Y=y[i]; Np=w[i0:i+1].sum(); th=1/beta; a=(w[np.abs(y)>Y]*np.abs(y[np.abs(y)>Y])**(-1-beta)).sum()+th; up=max(up,a*Y**(1+beta)/Np, w[(y<0)&(y>=-Y)].sum()/Np); lo=min(lo,a*Y**(1+beta)/w[np.abs(y)<=Y].sum())
print("support points: max of (a+theta/beta) y^(1+beta)/N+ and N-/N+ :",round(up,3),"; min of (a+theta/beta) y^(1+beta)/N :",round(lo,3))
