# Curated by Paata Ivanisvili
"""Monte Carlo test (evidence only) of the inequalities in NOTE.md for origin-symmetric polytopes in R^n.
E = mean over the sphere, h support function, a = section function / kappa_{n-1} = mean of rho^{n-1} over S cap u^perp, b = a^{n+1}/E a^{n+1}, vr = (|K|/kappa_n)^{1/n}.
(V) E[b h] / vr > 1 for K isotropic, and in the position of minimal mean width (h has no part of degree 2)
(U) in the position of minimal mean width: (E h/vr - 1) >= (3(n+3)/n) Var h/(E h)^2
(J) e^{-J/n}, J/n = log E a^{n+1} - ((n+1)/n) log E a^n: the factor that is lost if (V) is replaced by the inequality of Theorem B in volume-product-intersection-body/constructor_A.md
(S) sd(b)/(sd(h)/E h), the statistical error of a included (it makes the number too large)
Errors: b is computed from 4000 points of each great subsphere, E over 1200 directions; the statistical error of E_b h/vr is about 0.01."""
import sys, time, numpy as np
from scipy.spatial import ConvexHull
from math import lgamma, exp, pi
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
kap=lambda n: exp(n/2*np.log(pi)-lgamma(n/2+1))
def facets(P): H=ConvexHull(P); return H.equations[:,:-1]/(-H.equations[:,-1:]),H.volume      # K = {<x,N_i> <= 1}
def unit(n,m): X=rng.normal(size=(m,n)); return X/np.linalg.norm(X,axis=1)[:,None]
def body(n,kind):
    if kind=='cube': return np.array(np.meshgrid(*[[-1,1]]*n)).reshape(n,-1).T.astype(float)
    if kind=='cross': return np.r_[np.eye(n),-np.eye(n)]
    if kind=='cylinder': X=unit(n-1,{3:40,4:60,5:60}.get(n,60)); X=np.r_[X,-X]; return np.r_[np.c_[X,np.ones(len(X))],np.c_[X,-np.ones(len(X))]]
    if kind=='double cone': X=unit(n-1,{3:40,4:60,5:60}.get(n,60)); X=np.r_[X,-X]; return np.r_[np.c_[X,np.zeros(len(X))],np.eye(n)[-1:],-np.eye(n)[-1:]]
    m=int(kind); X=unit(n,m); return np.r_[X,-X]
def stats(P,U,W,Vs):
    n=P.shape[1]; N,vol=facets(P); h=np.concatenate([(P@u.T).max(0) for u in np.array_split(U,20)]); g=np.concatenate([(N@w.T).max(0) for w in np.array_split(W,20)]); z=g**(1-n)
    # a(u): mean of rho^{n-1} over random points of S cap u^perp (common random numbers Vs)
    a=np.empty(len(U))
    for i,u in enumerate(U): Y=Vs-np.outer(Vs@u,u); Y/=np.linalg.norm(Y,axis=1)[:,None]; a[i]=((N@Y.T).max(0)**(1-n)).mean()
    return h,a,vol,z
def iso(P):         # isotropic position by the second moment matrix (sampling from the polytope through rho)
    n=P.shape[1]
    for _ in range(3): N,_v=facets(P); W=unit(n,60000); W=np.r_[W]; r=1/(N@W.T).max(0); M=(W.T*r**(n+2))@W; w,Q=np.linalg.eigh(M/np.trace(M)*n); P=P@(Q/np.sqrt(w))@Q.T
    return P
def mmw(P):         # minimal mean width: E h(u) u(x)u is a multiple of the identity
    n=P.shape[1]
    for _ in range(40): U=unit(n,40000); h=(P@U.T).max(0); M=(U.T*h)@U/h.sum()*n; w,Q=np.linalg.eigh(M); P=P@(Q*w**-1.)@Q.T
    return P
if __name__=="__main__":
    print('Curated by Paata Ivanisvili')
    for n in map(int,sys.argv[1].split(',')):
        for kind in ['cube','cross','double cone','cylinder',str(2*n),str(5*n)]:
            P0=body(n,kind); out=[]
            for name,pos in (('isotropic',iso),('min mean width',mmw)):
                P=pos(P0); U=unit(n,1200); W=unit(n,20000); Vs=rng.normal(size=(4000,n)); h,a,vol,z=stats(P,U,W,Vs); vr=(vol/kap(n))**(1/n); b=a**(n+1); b/=b.mean(); U2=unit(n,200000); hh=(P@U2.T).max(0); Eh=hh.mean(); vh=hh.var()/Eh**2
                cov=((b-1)*(h-h.mean())).mean(); val=(Eh+cov)/vr; J=np.log((a**(n+1)).mean())-(n+1)/n*np.log((a**n).mean()); s='%s: E_b h/vr %.4f (E h/vr %.4f, cov/E h %+.4f, e^{-J/n} %.4f)'%(name,val,Eh/vr,cov/Eh,np.exp(-J))
                if name[0]=='m': s+=' ; (U) quotient %.2f ; sd b/sd h^ %.2f (3(n+3)/n = %.2f)'%((Eh/vr-1)/(3*(n+3)/n*vh),b.std()/np.sqrt(vh),3*(n+3)/n)
                out.append(s)
            print('n=%d %-11s '%(n,kind)+' | '.join(out),flush=True)
