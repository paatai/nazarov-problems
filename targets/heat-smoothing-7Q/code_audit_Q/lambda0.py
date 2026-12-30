# Curated by Paata Ivanisvili
# rigorous-type lower bound for Prop. 3: diagonal part minus absolute values of all coupling terms, worst case e_il in [0,1]
import numpy as np
def minform(r,m,lam):
    a=r-1; rho=np.array([lam**j for j in range(m+1)],float); q=[r**(m+1-j) for j in range(m+2)]
    s=np.cumsum(rho); omh=np.zeros(m+2); om=np.zeros(m+1)
    for j in range(m+1): om[j]=(1-a)*rho[j]+omh[j]; omh[j+1]=om[j]/r-a*s[j]
    out=[]
    for k in (1,2):
        C=np.zeros((m+1,m+1))   # exact coefficient matrix of <D^k w_i, D^k w_l> (e_il factors <=1 left out)
        X=np.zeros((m+1,m+1))   # nonnegative bound for the covariance terms
        for j in range(m+1):
            v=lambda cw,cp:np.array([0]*j+[cw]+[a*cp]*(m-j),float)
            sm=s[j-1] if j else 0.0
            A=rho[j]**2*v(1-a,-1)+2*rho[j]*v(omh[j],-sm); B=v(2*a,1); Ph=v(omh[j],-sm)
            C+=q[j+1]*(np.outer(A,B)+np.outer(B,A))/2+q[j+1]*a*np.outer(Ph,Ph)
        if k==2:
            for i in range(m+1):
                for l in range(i+1,m+1):
                    co=q[i+1]*a*(om[i]/r)**2
                    X[l,i+1]+=co/2*(l!=i+1); X[i+1,l]+=co/2*(l!=i+1)      # term Lambda_l:Lambda_{i+1}; for l=i+1 it is >=0 and dropped
                    X[l,i]+=co*r/2; X[i,l]+=co*r/2
        Dg=np.diag(np.diag(C)); N=np.abs(C-Dg)+X
        Mx=(Dg-N)/np.outer(rho,rho); out.append(np.linalg.eigvalsh(Mx).min())
    return min(out)
for r,m in ((3**.5,1),(1.9,1),(4**(1/3),2),(5**(1/3),2),(1.5,3),(1.5,5),(1.05,1)):
    L=[lam for lam in np.concatenate([np.arange(1,20,.25),np.arange(20,2000,5.)]) if minform(r,m,lam)>0]
    ok=min(L) if L else None
    allok=all(minform(r,m,x)>0 for x in np.logspace(np.log10(ok),6,200)) if ok else None
    print(f"r={r:.4f} m={m} total exponent q={r**(m+1):.3f}: positive from lambda={ok}; positive for all larger tested lambda: {allok}; limit value {minform(r,m,1e7):.4f} vs 2a(1-a)={2*(r-1)*(2-r):.4f}")
