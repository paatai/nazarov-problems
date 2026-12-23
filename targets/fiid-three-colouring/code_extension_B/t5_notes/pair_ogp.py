# Curated by Paata Ivanisvili
# Notes on T_5: first moment exponent of pairs of proper 3-colourings with a given overlap (S_3-symmetric line).
import numpy as np
# Pair first-moment function for two proper q-colourings of T_d with vertex overlap matrix R (q x q, sum 1):
# Psi(R) = (d/2) max_{edge law mu with marginals R, both coordinates proper} H(mu) - (d-1) H(R)
def H(p):
    p=p[p>1e-300]; return float(-(p*np.log(p)).sum())
def maxH(R,iters=20000,tol=1e-13):
    q=R.shape[0]; n=q*q; r=R.reshape(n)
    A=np.zeros((n,n))
    for i in range(q):
        for j in range(q):
            for k in range(q):
                for l in range(q):
                    if i!=k and j!=l: A[i*q+j,k*q+l]=1
    supp=r>0
    a=np.where(supp,1.0,0.0)
    for it in range(iters):
        s=A@a; new=np.where(supp,r/np.where(s>0,s,1),0)
        a2=np.sqrt(a*new)
        if np.abs(a2-a).max()<tol*max(1,a2.max()): a=a2; break
        a=a2
    mu=(a[:,None]*A)*a[None,:]
    err=np.abs(mu.sum(1)-r).max()
    return H(mu.reshape(-1)),err,mu
def Psi(R,d):
    h,err,mu=maxH(R); return d/2*h-(d-1)*H(R.reshape(-1)),err
if __name__=="__main__":
    q=3
    for d in (4,5,6):
        print("d=%d"%d)
        for al in np.concatenate([np.linspace(1/3,0.95,14),[0.97,0.99,0.999,1.0]]):
            R=np.full((q,q),(1-al)/(q*(q-1))); np.fill_diagonal(R,al/q)
            v,e=Psi(R,d); print("  alpha=%.4f  Psi=%.5f  (err %.1e)"%(al,v,e))
