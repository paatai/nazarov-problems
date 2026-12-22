# Curated by Paata Ivanisvili
# Paper audit 1, evidence for Lemma 2.2 and Proposition 3.2(b) of "Lower bounds for large nodal components". Own program, written from the statements.
# (1) mu_k(R) = share of the L^2 mass of the order-k harmonics of degree n in the disc of radius R: claim mu_k(R) <= 3R, and mu_k(R) >= R/16 if 20(k+1)/N <= R <= 1.
# (2) tail of the addition theorem: claim 2 sum_{k>m} (n-k)!/(n+k)! P_n^k(cos th)^2 <= exp(-2m) if th <= 2 rho, 15 n rho <= m.
# (3) norm of sum_x Pi_{x,m} for separated points x in a disc of radius S, divided by S/rho: claim bounded.
import numpy as np
from scipy.special import gammaln
np.random.seed(1)
def Pbar(n,th):
    """normalized associated Legendre functions u_k(th), k=0..n, int_0^pi u_k^2 sin = 1; stable recurrence in the degree for each order"""
    c,s=np.cos(th),np.sin(th); U=np.zeros((n+1,len(th))); ls=np.log(np.maximum(s,1e-300))
    for k in range(n+1):
        logk=0.5*(np.log(2*k+1)-np.log(2)+gammaln(2*k+1))-k*np.log(2)-gammaln(k+1)+k*ls     # log of u_k for degree k
        a=np.zeros_like(th); b=np.ones_like(th); e=logk.copy()                                # scaled recurrence
        for l in range(k+1,n+1):
            A=np.sqrt((4*l*l-1)/((l-k)*(l+k))); B=np.sqrt(((l-1)**2-k*k)/(4*(l-1)**2-1)) if l>k+1 else 0.
            a,b=b,A*(c*b-B*a); m=np.maximum(np.abs(a),np.abs(b)); big=m>1e100; a[big]/=m[big]; b[big]/=m[big]; e[big]+=np.log(m[big])
        U[k]=b*np.exp(np.clip(e,-700,700))
    return U
print("(1) n, max mu_k(R)/R over all k and R in (0,pi]; min mu_k(R)/R over 20(k+1)/N<=R<=1")
for n in (1,2,3,5,10,20,40,80,160,320):
    M=8000; th=(np.arange(M)+.5)*np.pi/M; U=Pbar(n,th); mu=np.cumsum(U**2*np.sin(th),axis=1)*np.pi/M; R=(np.arange(M)+1)*np.pi/M; N=n+.5
    assert abs(mu[:,-1]-1).max()<2e-3
    lo=[(mu[k]/R)[(R>=20*(k+1)/N)&(R<=1)].min() for k in range(n+1) if 20*(k+1)/N<=1]
    print("%4d  %.3f  %s"%(n,(mu/R)[:,20:].max(),"%.3f"%min(lo) if lo else "(range empty)"))
print("(2) n, rho, m, log(tail)/m (claim: at most -2)")
for n in (50,200,800):
    for rho in (1/n,2/n,.02,.05):
        m=int(np.ceil(15*n*rho))
        if rho<1/n or m>=n: continue
        k=np.arange(m+1,n+1); t=2*rho
        lt=2*k*np.log(t)+gammaln(n+k+1)-gammaln(n-k+1)-2*k*np.log(2)-2*gammaln(k+1); print("%4d %.4f %4d  %.2f"%(n,rho,m,(np.log(2)+lt.max()+np.log(np.exp(lt-lt.max()).sum()))/m))
print("(3) n, rho, S, |X|, norm/(S/rho)")
def sphere_basis(n,X):
    th=np.arccos(np.clip(X[:,2],-1,1)); ph=np.arctan2(X[:,1],X[:,0]); U=Pbar(n,th); out=[U[0]/np.sqrt(2*np.pi)]
    for k in range(1,n+1): out+= [U[k]*np.cos(k*ph)/np.sqrt(np.pi),U[k]*np.sin(k*ph)/np.sqrt(np.pi)]
    return np.array(out)
def rot(x):
    z=np.array([0,0,1.]); v=np.cross(z,x); c=x[2]
    if np.linalg.norm(v)<1e-12: return np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
for n,rho in ((60,.02),(100,.02),(100,.03)):
    m=int(np.ceil(15*n*rho)); Q=np.random.normal(size=(6*(2*n+1),3)); Q/=np.linalg.norm(Q,axis=1)[:,None]; B=sphere_basis(n,Q)
    G=np.linalg.pinv(B.T)                                                                      # coefficients from values at the points Q
    for S in (.1,.3,1.0,np.pi):
        X=[]                                                                                    # separated points in the disc of radius S about the pole (greedy)
        for _ in range(4000):
            c=1-np.random.rand()*(1-np.cos(S)); f=2*np.pi*np.random.rand(); s=np.sqrt(1-c*c); x=np.array([s*np.cos(f),s*np.sin(f),c])
            if all(np.dot(x,y)<np.cos(max(rho/3,S/14)) for y in X): X.append(x)
        T=np.zeros((2*n+1,2*n+1))
        for x in X:
            A=rot(x); C=sphere_basis(n,Q@A)[:2*m+1]                                             # the functions of order <= m about x at the points Q
            E=G.T@C.T if G.shape[0]==len(Q) else G@C.T
            T+=E@E.T
        print("%4d %.3f %.2f %4d  %.3f"%(n,rho,S,len(X),np.linalg.eigvalsh(T)[-1]/(S/rho)))
