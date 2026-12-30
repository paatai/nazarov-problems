# Curated by Paata Ivanisvili
# Paper audit 2 (centres-two-distances): attempts to break Proposition 2.4, Lemma 2.5 and the divergence inequality by random examples (evidence only).
import numpy as np, itertools
rng=np.random.default_rng(11)
# (1) Lemma 2.5: random contact normals u_j with sum lambda_j u_j = 0; best v among the v_I
def S2T2(d): return (4*d,d+1) if d%2 else (4*(d+1)**2/(d+2),d+3)
worst=0; worstT=0
for trial in range(4000):
    d=int(rng.integers(2,8)); n=int(rng.integers(2,d+2))
    A=rng.normal(size=(n,d))
    if n<=d: # make them dependent with positive weights
        lam=rng.random(n)+.05; A[-1]=-(lam[:-1,None]*A[:-1]).sum(0)/lam[-1]; 
        w=lam*np.linalg.norm(A,axis=1); U=A/np.linalg.norm(A,axis=1)[:,None]; lam=w/w.sum()
    else:
        lam=rng.random(n)+.05; A[-1]=-(lam[:-1,None]*A[:-1]).sum(0)/lam[-1]
        w=lam*np.linalg.norm(A,axis=1); U=A/np.linalg.norm(A,axis=1)[:,None]; lam=w/w.sum()
    assert np.linalg.norm(lam @ U)<1e-9
    S2,T2=S2T2(d); best=9e9
    for k in range(1,n):
        for I in itertools.combinations(range(n),k):
            v=lam[list(I)] @ U[list(I)]; L=lam[list(I)].sum(); nv=v @ v
            if nv<1e-14: continue
            best=min(best,max(1/nv/S2,max(L,1-L)**2/nv/T2))
    worst=max(worst,best)
print('(1) Lemma 2.5: largest value of min_I max(width^2/S_d^2, distance^2/T_d^2) =',round(worst,4),'(must be <= 1)')
# (2) Lemma 3.1 for random polytopes in R^3 and random weights c_j(x) = (a+<w,x>)_+ or quadratic, exact on facets by quadrature
from scipy.spatial import ConvexHull
mn=9e9
B=[(1/3,1/3,1/3,-27/48),(.6,.2,.2,25/48),(.2,.6,.2,25/48),(.2,.2,.6,25/48)]
for trial in range(400):
    P=rng.normal(size=(int(rng.integers(5,25)),3))*np.array([1,1,rng.random()+.05]); H=ConvexHull(P); m=int(rng.integers(1,5))
    p=rng.dirichlet(np.ones(len(P)),m) @ P if rng.random()<.5 else P[rng.integers(0,len(P),m)]
    w=rng.normal(size=(m,3)); a=rng.normal(size=m); tot=0; ar=0
    for s,eq in zip(H.simplices,H.equations):
        T=P[s]; nu=eq[:3]; area=.5*np.linalg.norm(np.cross(T[1]-T[0],T[2]-T[0])); ar+=area
        for b0,b1,b2,q in B:   # exact for degree 3
            x=b0*T[0]+b1*T[1]+b2*T[2]
            c=(a+w @ x)**2; g=2*(a+w @ x)[:,None]*w; gT=g-(g @ nu)[:,None]*nu
            tot+=q*area*np.sum(2*c+np.sum(gT*(x-p),1))
    mn=min(mn,tot/ar)
print('(2) Lemma 3.1, squares of affine functions, 400 random polytopes: smallest mean of div_T Y =',mn)
