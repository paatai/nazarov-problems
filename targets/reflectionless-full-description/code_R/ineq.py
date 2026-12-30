# Curated by Paata Ivanisvili
# test of (A1), (A2) and of N^- <= C N^+ at right support points for trap equilibria with random weights
import numpy as np
def solve(w,b,it=400):
    """gaps of the equilibrium sum_j w_j k(x_i-x_j) = x_i + c, Newton in log gaps with damping"""
    n=len(w); W=np.cumsum(w)
    g=((w[:-1]+w[1:]))**(1/(1+b))*0.3
    def pos(g): return np.concatenate([[0],np.cumsum(g)])
    def G(g):
        x=pos(g); d=x[:,None]-x[None,:]; np.fill_diagonal(d,1); k=np.sign(d)*np.abs(d)**-b; np.fill_diagonal(k,0)
        F=k @ w; return (F[1:]-F[:-1])-g, x
    r,x=G(g)
    sc=lambda g:(w[:-1]+w[1:])*g**-b
    for t in range(it):
        x=pos(g); d=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(d,1); a=b*d**(-1-b)*w[None,:]; np.fill_diagonal(a,0)
        # dF_i/dx_j = a_ij (j!=i), -sum
        J=a-np.diag(a.sum(1)); dF=J[1:]-J[:-1]
        S=np.tril(np.ones((n,n-1)),-1)  # x = S g
        A=(dF @ S-np.eye(n-1))*g[None,:]
        s=np.linalg.solve(A/sc(g)[:,None],-r/sc(g)); al=min(1,1.0/np.abs(s).max())
        while True:
            g2=g*np.exp(al*s); r2,_=G(g2)
            if np.abs(r2/sc(g2)).max()<np.abs(r/sc(g)).max()*(1-0.1*al) or al<1e-6: break
            al/=2
        g,r=g2,r2
        if np.abs(r/sc(g)).max()<1e-12: break
    return pos(g),np.abs(r/sc(g)).max()
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for b in (0.2,0.5,0.8):
        for sig in (0.5,2,5):
            mn=1e9; mx=0; bal=0; err=0; dist=0
            for rep in range(60):
                n=int(rng.integers(8,60)); w=np.exp(sig*rng.normal(size=n)); 
                if rep%3==0: w*=np.exp(0.5*sig*np.abs(np.arange(n)-n//2)/3)
                x,e=solve(w,b); err=max(err,e)
                if e>1e-8: continue
                o=int(rng.integers(1,n-1)); z=x-x[o]
                for i in range(n):
                    if i==o: continue
                    y=abs(z[i])*(1+1e-12); a=(w[np.abs(z)>y]*np.abs(z[np.abs(z)>y])**(-1-b)).sum()+1/b
                    Nt=w[np.abs(z)<=y].sum(); Np=w[(z>=0)&(z<=y)].sum(); Nm=w[(z<=0)&(z>=-y)].sum()
                    mn=min(mn,a*y**(1+b)/Nt); side,other=(Np,Nm) if z[i]>0 else (Nm,Np)
                    mx=max(mx,a*y**(1+b)/side); bal=max(bal,other/side)
            print("beta",b,"sigma",sig,"(A2) min a y^(1+b)/N = %.3f"%mn,"(A1) max a y^(1+b)/N^side = %.3f"%mx,"max N^other/N^side = %.3f"%bal,"err %.1e"%err,flush=True)
