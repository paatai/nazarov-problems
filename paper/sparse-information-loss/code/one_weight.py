# Curated by Paata Ivanisvili
# Numerical check of the weight in Theorem 4(b) (n=1, truncated number of levels): sup of <sigma><w>, averages, norm of H. Evidence only.
import numpy as np

import os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'construction.py')).read().split('print(" N  r Kp')[0]
exec(src)
def A2(N,r,Kp):
    eps,P,fam=build(N,r,Kp); P.sort()
    a=np.array([x[0] for x in P]); b=np.array([x[1] for x in P]); lev=np.array([x[2] for x in P]); ty=np.array([x[3] for x in P]); L=b-a; x=4.0**lev
    s=np.where(ty=='F',eps**2*x,np.where(ty=='C',x,np.where(ty=='L',x,eps*x))); w=eps**2/s
    X=np.concatenate([a,[1.0]]); S=np.concatenate([[0],np.cumsum(s*L)]); W=np.concatenate([[0],np.cumsum(w*L)])
    m=0
    for i in range(len(P)):
        D=X[i+1:]-X[i]; m=max(m,np.max((S[i+1:]-S[i])*(W[i+1:]-W[i])/D**2))
    # half pieces as well: endpoints at midpoints
    # sparse operator
    A=np.zeros(len(P))
    for (p,l,j) in fam:
        i0=np.argmin(abs(X-p)); i1=np.argmin(abs(X-(p+l))); A[i0:i1]+=(S[i1]-S[i0])/l
    sp=np.sqrt(np.sum(A**2*w*L)/S[-1])
    lowF=min(A[(ty=='F')&(lev==j)].min()/4.0**j for j in range(Kp))
    # norm of H on [0,1)
    nH=float('nan')
    if len(P)<8000:
        mid=(a+b)/2; e=mid[:,None]-mid[None]; H=L[:,None]; J=L[None]; sc=np.maximum(H,J)
        F=lambda z: np.where(np.abs(z)>0,z*np.log(np.maximum(np.abs(z),1e-300)),0.0)
        u,v,q=H/2/sc,J/2/sc,e/sc
        ex=sc*(F(q+u+v)-F(q-u+v)-F(q+u-v)+F(q-u-v)); far=np.abs(q)>50
        with np.errstate(divide='ignore',invalid='ignore'): fr=H*J/e
        G=np.where(far,fr,ex)*np.sqrt(w/L)[:,None]*np.sqrt(s/L)[None]
        z=np.random.default_rng(0).standard_normal(len(P))
        for _ in range(60):
            y=G@(z/np.linalg.norm(z)); nH=np.linalg.norm(y); z=G.T@y
    return S[-1],m,lowF,sp,nH,len(P)
print(" N  r Kp | X_0 | sup <s><w> | sparse on F /x_j (>= N/2) | |A_S| (test 1) (trunc. levels, exact would be ~N) | |H| on [0,1) | pieces")
for N,r,Kp in ((4,4,1),(5,5,1),(6,6,1),(8,8,1),(4,4,2)):
    z=A2(N,r,Kp); print("%2d %2d %d | %.4f | %.4f | %.3f | %.3f | %.3f | %d"%(N,r,Kp,*z))
