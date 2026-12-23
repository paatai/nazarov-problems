# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for constructor_A_part3.md, random polytopes in R^d, d = 2, 3, 4, 5.
c = centroid of the boundary, p in K, rho = dist(p, boundary), u a unit vector, h = support function of K-p, V = volume, S = surface area.
(1) identity: int_{bd K} [(d-1)h(u) - d<x-p,u> + <x-p,nu><u,nu>] dS = sum over ridges G of tan(theta_G/2) int_G (h(u)-<x-p,u>) <x-p,nu_1+nu_2>
(2) inequality (*): d<c-p,u> <= (d-1)h(u) + dV/S - rho
(3) |<c-i,u>| / w_K(u) < (d-1)/d for the incentre i (linear program), with a local ascent."""
import sys, time, numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from math import factorial
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def simplex_vol(A):          # k-dimensional volume of the simplex with the rows of A as vertices
    E=A[1:]-A[0]; return np.sqrt(max(0.,np.linalg.det(E@E.T)))/factorial(len(E))
def data(P):
    H=ConvexHull(P); T=H.simplices; N=H.equations[:,:-1]; b=-H.equations[:,-1]
    a=np.array([simplex_vol(P[t]) for t in T]); m=P[T].mean(1); return H,T,N,b,a,m
def incentre(N,b):
    d=N.shape[1]; r=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[N,np.ones(len(N))],b_ub=b,bounds=[(None,None)]*d+[(0,None)],method='highs'); return r.x[:d],r.x[d]
def check(P,u,p):
    d=P.shape[1]; H,T,N,b,a,m=data(P); S=a.sum(); hp=b-N@p; top=(P@u).max()-p@u; y=(m-p)@u
    left=(a*((d-1)*top-d*y+hp*(N@u))).sum(); right=0.
    for i,t in enumerate(T):
        for k in range(d):
            j=H.neighbors[i,k]
            if j<i: continue
            G=P[np.delete(t,k)]; c=np.clip(N[i]@N[j],-1,1); 
            if c>1-1e-13: continue
            vol=simplex_vol(G) if d>2 else 1.; mg=G.mean(0)          # the integrand is affine on G: value at the centroid of G
            right+=np.sqrt((1-c)/(1+c))*vol*(top-(mg-p)@u)*(hp[i]+hp[j])
    V=H.volume; c=(a[:,None]*m).sum(0)/S; rho=hp.min(); return left,right,(d-1)*top+d*V/S-rho-d*(c-p)@u,S
def ratio(P,u):
    H,T,N,b,a,m=data(P); c=(a[:,None]*m).sum(0)/a.sum(); i,r=incentre(N,b); q=P@u; return (c-i)@u/(q.max()-q.min())
if __name__=="__main__":
    print('Curated by Paata Ivanisvili')
    for d in (2,3,4,5):
        e1=0.; e2=9.; n=0; t0=time.time()
        while time.time()-t0<8:
            P=rng.normal(size=(int(rng.integers(d+1,3*d+4)),d))*np.exp(rng.normal(size=d)*rng.choice([0,1,2])); u=rng.normal(size=d); u/=np.linalg.norm(u); w=rng.dirichlet(np.ones(len(P))*rng.choice([.1,1])); p=w@P
            try: L,R,s,S=check(P,u,p)
            except Exception: continue
            n+=1; W=(P@u).max()-(P@u).min(); e1=max(e1,abs(L-R)/(S*W)); e2=min(e2,s/W)
        best=-9.; t0=time.time(); k=0
        while time.time()-t0<25:
            P=rng.normal(size=(int(rng.integers(d+1,3*d+2)),d))*np.exp(rng.normal(size=d)*rng.choice([0,1,2])); u=np.eye(d)[0]
            try: cur=ratio(P,u)
            except Exception: continue
            st=.3
            for it in range(250):
                Q=P+st*rng.normal(size=P.shape)*P.std(0)*(rng.random((len(P),1))<.4)
                try: z=ratio(Q,u)
                except Exception: continue
                k+=1
                if z>cur: P,cur=Q,z
                else: st*=.98
            best=max(best,cur)
        print('d=%d: %d tests, identity error %.1e, smallest slack of (*) / width %.2e (must be >= 0); %d evaluations of <c-i,u>/w: largest %.4f, bound (d-1)/d = %.4f'%(d,n,e1,e2,k,best,(d-1)/d),flush=True)
